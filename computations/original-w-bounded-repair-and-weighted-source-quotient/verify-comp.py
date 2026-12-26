#!/usr/bin/env python3
"""Exact original F weighted-degree quotient and retraction audit."""
import hashlib,json,sys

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

def inside(a,lo,hi): return pt(lo).h<a.l and a.h<pt(hi).l
def det(a):
    x,y,z=a
    return x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0])
def solve(a,b):
    v=det(a);return [det([[b[i] if j==k else a[i][j] for j in range(3)] for i in range(3)])/v for k in range(3)]
def rhs(v):
    a,b,c=v
    return [(-2*(a-b))/3,(8*(a-c))/3,(-2*(b-c))/3]
def wder(ap,bp,cp):return [[ap,-bp,pt(0)],[-ap,pt(0),cp],[pt(0),bp,-cp]]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
ctr=[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]
ac,uc,tc=list(map(quant,ctr)); r=pt(Q(1,192000000));t0=tc-Q(1,96000)
abr=ac+hull(-3*r,3*r); ubr=uc+hull(-3*r,3*r); tbr=t0+hull(-r/128,r/128)
M=list(map(mass,(abr,ubr,tbr))); aa,bb,cc=M
W=[[aa,1-bb,pt(0)],[1-aa,pt(0),cc],[pt(0),bb,1-cc]]
h=solve(W,rhs([x-y for x,y in zip(M,ctr)]));v=[ctr[0]+x for x in h]
assert all(inside(a,Q(665,1000),Q(668,1000)) for a in v)
pv=phi(hull(pt(Q(41,100)),pt(Q(45,100))))
assert mass(pt(Q(41,100))).h<min(x.l for x in v)
assert mass(pt(Q(45,100))).l>max(x.h for x in v)
A=(2*aa-1)/3;U0=(2*bb-1)/3-1;T0=(2*cc-1)/3
P=list(map(phi,(abr,ubr,tbr)))

V=list(map(quant,v)); PV=list(map(phi,V))
boxes=0
for j in range(8):
    xi=hull(pt(Q(j,32000)),pt(Q(j+1,32000)))
    for dt in (Q(1,16),Q(-1,16)):
        du=-(A+(T0+xi)*dt)/(U0+2*xi)
        mp=[P[0],P[1]*du,P[2]*dt]
        vp=solve(W,[a-b for a,b in zip(rhs(mp),[dot(row,h) for row in wder(*mp)])])
        zpr=[a/b for a,b in zip(vp,PV)]
        assert zpr[1].h<0 and zpr[2].l>0
        beta=dot([(2*p-1)/6 for p in v],zpr)/(-zpr[1])
        rho=zpr[2]/(-zpr[1])
        assert beta.l>pt(Q(63,500)).h,(j,dt,beta.l/D,beta.h/D)
        assert rho.h<pt(Q(407,100)).l,(j,dt,rho.l/D,rho.h/D)

        boxes+=1
assert boxes==16

src=json.load(sys.stdin)
assert set(src)==set('wnxqgcs')
for k,hv in [
    ('q','9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe'),
    ('g','bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731'),
    ('s','99c085716776aa06dc308d3ad3cf7b1f7dd1537e1ce135623b6f051c45dfebca')]:
    assert hashlib.sha256(src[k].encode()).hexdigest()==hv
for k,hv in [
    ('w','4ec4ba21b29038f0eb9bf2f54962922378587d44'),
    ('n','350950db286462504f5e585bf4d2b2e1741fd4e7'),
    ('x','4f78b9b697587add1dd64d147ed4f3983f0226dd'),
    ('c','85485c35b9fcebbc14a2b1fa8abb6ea36a9411e6')]:
    b=src[k].encode()
    assert hashlib.sha1(f'blob {len(b)}'.encode()+b'\0'+b).hexdigest()==hv

from itertools import product
V=((1,0),(0,1),(1,1),(1,7))
B2=((1,0),(-1,1),(0,1),(-6,7))
B3=((-7,1),(1,0),(-6,1),(0,1))
U2=((1,0),(1,1))
U3=((0,1),(1,7))
for B,U in ((B2,U2),(B3,U3)):
    assert abs(U[0][0]*U[1][1]-U[0][1]*U[1][0])==1
    assert tuple(tuple(sum(b[i]*U[i][j] for i in range(2)) for j in range(2)) for b in B)==V
def support_polynomial(word,B):
    p=[1]
    for label in word:
        f,g=B[label]; q=[0]*(len(p)+1)
        for i,k in enumerate(p):
            q[i]+=f*k; q[i+1]+=g*k
        p=q
    return [i for i,k in enumerate(p) if k]
nw=0
for word in product(range(4),repeat=5):
    for w in product(range(4),repeat=2):
        i=word.count(2); j=w.count(3)
        assert i==min(support_polynomial(word,B2))
        assert j==min(support_polynomial(w,B3))
        nw+=1
assert nw==16384
assert 2035*2 < 63*4000 and Q(63,500)<Q(1,2)

# Exact form fixture only: one omitted component has no low-degree output.
def gram(rows):
    return [[sum(a*b for a,b in zip(u,v)) for v in rows] for u in rows]
def inv(m):
    n=len(m)
    a=[[Q(z) for z in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(m)]
    for j in range(n):
        k=next(k for k in range(j,n) if a[k][j])
        a[j],a[k]=a[k],a[j]; q=a[j][j]; a[j]=[z/q for z in a[j]]
        for k in range(n):
            if k!=j:
                q=a[k][j]; a[k]=[u-q*v for u,v in zip(a[k],a[j])]
    return [row[n:] for row in a]
F=[[1,0,0,1],[0,1,0,1],[0,0,2,1]]
P=[row+[int(i==2)] for i,row in enumerate(F)]
GF=gram(F)
RJ=gram(F[:2])
assert RJ==gram(P[:2])
QF,QP,QJ=(inv(m)[0][0] for m in (GF,gram(P),RJ))
assert 0<QJ<QP<QF
b=[sum(F[i][j]*inv(GF)[i][0] for i in range(3)) for j in range(4)]
bj=[sum(F[i][j]*inv(RJ)[i][0] for i in range(2)) for j in range(4)]
assert dot(b,b)==QF and dot(bj,bj)==QJ and dot(b,bj)==QJ
c=dot([u-v for u,v in zip(b,bj)],[u-v for u,v in zip(b,bj)])/QF
assert QF/QP<1/(1-c)==QF/QJ

# Original same-target kernel relation and physical admission arithmetic.
assert tuple(7*a-b+d for a,b,d in zip(V[1],V[3],V[0]))==(0,0)
assert Q(29,10)-Q(6,5)==Q(17,10)>Q(307,250)
assert Q(31,10)+Q(6,5)+Q(9,100)==Q(439,100)
assert (Q(39,50)+Q(23,6))/(Q(439,100)+Q(23,6))==Q(1384,2467)>Q(14,25)
assert Q(17,10)-Q(307,250)==Q(59,125)
print("7 exact source pins; 16 full directed original F derivative boxes")
print("2 unimodular coefficient bases; 16384 exact weighted support checks")
print("Exact unrestricted least-form Schur control; original same-target kernel and edit bounds")
print("No fixed-count high-degree angle or strict whole-target least gap inferred")
