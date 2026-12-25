#!/usr/bin/env python3
"""Exact AP28I ledgers and GC-template controls. Requires SymPy."""
import hashlib,json,random,sys
from sympy import Matrix, Rational as R, eye, zeros, diag

from fractions import Fraction as Q
D=10**22
def ceil(a,b): return -((-a)//b)
class I:
    def __init__(self,l,h): assert l<=h; self.l=l; self.h=h
    def __neg__(a): return I(-a.h,-a.l)
    def __add__(a,b):
        b=pt(b); return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b): return a+(-pt(b))
    def __rsub__(a,b): return pt(b)+(-a)
    def __mul__(a,b):
        b=pt(b); L=[x*y for x in (a.l,a.h) for y in (b.l,b.h)]
        return I(min(L)//D,ceil(max(L),D))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=pt(b); assert not b.l<=0<=b.h
        if b.h<0: return (-a)/(-b)
        return a*I(D*D//b.h,ceil(D*D,b.l))
    def __rtruediv__(a,b): return pt(b)/a
def pt(x):
    if isinstance(x,I): return x
    x=Q(x); return I(x.numerator*D//x.denominator,ceil(x.numerator*D,x.denominator))
def hull(a,b): return I(min(a.l,b.l),max(a.h,b.h))
# Machin identity for pi and two consecutive exact alternating partial sums.
def atan(x):
    v=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(32))
    return hull(pt(v),pt(v+x**65/65))
pi=16*atan(Q(1,5))-4*atan(Q(1,239))
C=I(39894228040143267793*100,39894228040143267795*100)
assert (2*pi*pt(Q(C.l,D))*pt(Q(C.l,D))).h < D
assert (2*pi*pt(Q(C.h,D))*pt(Q(C.h,D))).l > D
def gaussian(x,integrate):
    # Monotone tails bounded by consecutive alternating sums (0 <= x <= 1.2).
    x=Q(x,D); assert 0<=x<=Q(6,5)
    z=-x*x/2
    v=Q(0); p=Q(1)
    for j in range(20):
        v+=p*(x/(2*j+1) if integrate else 1);p*=z/(j+1)
    nv=v+p*(x/41 if integrate else 1)
    y=hull(pt(v),pt(nv))*C
    return y+Q(1,2) if integrate else y
def phi(x): return hull(gaussian(x.h,False),gaussian(x.l,False))
def mass(x): return hull(gaussian(x.l,True),gaussian(x.h,True))
def quant_bound(k):
    lo=0; hi=6*D//5
    assert gaussian(lo,True).h < k < gaussian(hi,True).l
    # General rational endpoints may lie between fixed-point ulps. A safely
    # bracketed result to 2e-14 is sufficient; strict comparisons only.
    while hi-lo>2*10**8:
        m=(lo+hi)//2; F=gaussian(m,True)
        if F.h < k:lo=m
        elif F.l > k:hi=m
        else:
            e=10**7
            assert gaussian(m-e,True).h<k<gaussian(m+e,True).l
            return I(m-e,m+e)
    return I(lo,hi)
def quant(x): return hull(quant_bound(x.l),quant_bound(x.h))
def pins(items):
    assert set(items)=={'w','b','h','o','g'}
    for key, sha in (
        ('b','616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49'),
        ('h','2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92'),
        ('o','1cd606bebc1a2b1da795d1c3ed8c468416e550e17a6e70f9a991ed9a7260314c')):
        assert hashlib.sha256(items[key].encode()).hexdigest()==sha
    for key, sha in (
        ('w','4ec4ba21b29038f0eb9bf2f54962922378587d44'),
        ('g','8bfba0a55128c5005aa668121edff18e87274af9')):
        v=items[key].encode()
        assert hashlib.sha1(f'blob {len(v)}'.encode()+b'\0'+v).hexdigest()==sha
    assert 'W h=' in items['w'] and 'old subspace is reduced' in items['g']
    assert 'z+w' in items['h'] and '4\\xi+Ew' in items['o']

def gram(x): return x.T*x
def off(x,y): return x-y*gram(y).inv()*y.T*x if y.cols else x
def frame(a,b): return Matrix.hstack(a,b)
def d(x): return gram(x).det()
def ratio(a,b): return d(a)*d(b)/d(frame(a,b))
rng=random.Random(281)
for case in range(24):
    n=7
    g=eye(n)
    for i in range(n):
        for j in range(i+1,n):
            g[i,j]=rng.randrange(-3,4)
        g[i,i]=rng.randrange(1,4)
    for _ in range(4):
        i,j=rng.sample(range(n),2)
        g.row_op(i,lambda a,k:a+g[j,k])
    u=1+case%2; v=1+(case//2)%2
    z0=g[:,:u]; w0=g[:,u:u+v]; o=frame(z0,w0)
    z1=g[:,u+v:u+v+1+(case%3==0)]
    w1=g[:,u+v+z1.cols:u+v+z1.cols+1]
    zu,wv=off(z1,z0),off(w1,w0)
    qz,qw=off(zu,o),off(wv,o)
    left=ratio(frame(z0,z1),frame(w0,w1))/ratio(z0,w0)
    assert left==d(zu)/d(qz)*d(wv)/d(qw)*ratio(qz,qw)
    assert min(d(zu)/d(qz),d(wv)/d(qw),ratio(qz,qw))>=1
    # Compare directly with the singular product of the actual integral
    # terminal projection in the inherited metric of its combined basis.
    z,w=frame(z0,z1),frame(w0,w1); src=frame(z,w)
    cov=(gram(src).inv())[:z.cols,:z.cols]
    assert (cov*gram(z)).det()==ratio(z,w)

for case in range(24):
    a=1+case%3; b=1+case%2; c=1+(case//2)%3
    t=Matrix(a,a+2,lambda i,j:(3+i) if i==j else rng.randrange(-2,3))
    # Force full rank exactly (first a columns triangular).
    for i in range(a):
        for j in range(i): t[i,j]=0
    beta=diag(*[rng.randrange(1,5) for _ in range(b)])
    B=frame(beta,zeros(b,c))
    L1=Matrix(a,b,lambda i,j:rng.randrange(-12,13))
    U=Matrix(a,c,lambda i,j:rng.randrange(-4,5))
    g=t*t.T
    for multiplier in [1,17]:
        big=Matrix.vstack(frame(t,frame(multiplier*L1,U)),frame(zeros(b,a+2),B))
        assert gram(big.T).det()==g.det()*(B*B.T).det()*(eye(a)+g.inv()*U*U.T).det()
        assert g.det()*(eye(a)+g.inv()*U*U.T).det()==(g+U*U.T).det()
# Actual original score levels only place the two indices within GC's
# ordinal template; this does not build the Gaussian projected read.
r=pt(Q(1,192000000)); D0=48000*10**10
a=quant(pt(Q(2,3))); t=quant(pt(Q(5,6)))-Q(1,96000)
il=mass(t-13*r/16); ih=mass(t-11*r/16)
i=((il.h+ih.l)*D0)//(2*D)
j=7*D0//8
assert il.h*D0 < i*D < (i+1)*D < ih.l*D0
assert mass(pt(Q(11,10))).h*D0 < j*D < (j+1)*D < mass(pt(Q(6,5))).l*D0
assert (D0-1-i)*D < mass(a-2*r).l*D0
assert (D0-1-j)*D < mass(a-2*r).l*D0
assert 5*(D0-1-i)<D0 and 5*(D0-1-j)<D0
assert i*D > mass(a+2*r).h*D0 and j*D > mass(a+2*r).h*D0

C6=Matrix([[1,1,1,0,1,0],[2,0,1,1,0,0],[0,0,1,0,3,1]])
z=Matrix([1,0,-1,0,0]); w=Matrix([0,1,0,-1,0])
u=Matrix([0,0,-1,0,0]); v=z-u
s=Matrix.hstack(-3*u,v,6*u,zeros(5,1),-z-2*u,4*z+w)
assert C6*s.T==Matrix.vstack(zeros(1,5),zeros(1,5),(z+w).T)
for k in range(2,10):
    e=R(1,2**k)
    m=Matrix([[1-e*e,1-2*e*e],[1-2*e*e,1-e*e]])
    assert m.det()==e**2*(2-3*e**2)
    H=diag(e*e,e*e,m,1/(e**4*m.det()))
    assert H.det()==1
    G=frame(z,w).T*H*frame(z,w)
    assert G==Matrix([[1,1-2*e*e],[1-2*e*e,1]])
    assert G.det()==4*e**2*(1-e**2)
    assert (z-w).T*H*(z-w)==Matrix([[4*e**2]])
    # Terminal cut T(z-w)=z on this actual marked template, E(z)=0.
    assert 1/G.det() > 2**(2*k-2)
    assert z.T*H*z==Matrix([[1]]) and w.T*H*w==Matrix([[1]])
if len(sys.argv)>1:
    assert sys.argv[1:] == ['--stdin']
    pins(json.load(sys.stdin))
else:
    raise SystemExit('Pass --stdin with pinned original w,b,h,o,g text.')
print('original W, AP28B, AP28H x2, GC: exact source pins')
print('24 nested lattices: three-factor grade-volume increments')
print('48 observer blocks: only new invisible-to-quotient leak charged')
print('GC ordinal template: two actual cutoff bins and early guards')
print('8 determinant-one forms: unit rays, growing same-tag spill')
