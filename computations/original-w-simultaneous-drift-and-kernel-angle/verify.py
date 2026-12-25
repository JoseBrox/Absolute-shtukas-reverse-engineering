#!/usr/bin/env python3
"""Directed fixed-point certificates for the literal EX/W left score chamber.
No third-party packages, network, floating point, or reconstructed frame."""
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
def det(a):
    x,y,z=a
    return x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0])
def solve(a,b):
    v=det(a);return [det([[b[i] if j==k else a[i][j] for j in range(3)] for i in range(3)])/v for k in range(3)]
def rhs(v):
    a,b,c=v
    return [(-2*(a-b))/3,(8*(a-c))/3,(-2*(b-c))/3]
def scal(k,x): return (k*x.l,k*x.h) if k>=0 else (k*x.h,k*x.l)
def check(N):
    ctr=[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]
    a0,u0,tm=map(quant,ctr)
    r=pt(Q(1,192000000));t0=tm-pt(Q(1,96000))
    S=hull(pt(0),r/8); small=hull(-3*r,3*r)
    for label,sign in [('L',1),('R',-1)]:
        tp=pt(Q(sign,16))
        a=a0-sign*Q(5,2)*r+S; t=t0+tp*S; u=u0+small
        # The analytic implicit root is in u0 +- 3 r on the FULL paths (EX).
        m=list(map(mass,[a,u,t])); A,B,C3=m
        W=[[A,1-B,pt(0)],[1-A,pt(0),C3],[pt(0),B,1-C3]]
        up=-((2*A-1)/3+tp*((2*C3-1)/3+pt(Q(1,N))))/((2*B-1)/3-1+pt(Q(2,N)))
        p=[phi(a),phi(u)*up,phi(t)*tp]; ap,bp,cp=p
        Wp=[[ap,-bp,pt(0)],[-ap,pt(0),cp],[pt(0),bp,-cp]]
        h=solve(W,rhs([x-y for x,y in zip(m,ctr)]))
        hp=solve(W,[y-sum(row[j]*h[j] for j in range(3)) for y,row in zip(rhs(p),Wp)])
        v=[pt(Q(2,3))+x for x in h]; V=list(map(quant,v))
        Z=[x/phi(y) for x,y in zip(hp,V)]
        A0=sum((2*x-1)*y for x,y in zip(v,Z))*N/6
        cache=[[scal(d,z) for d in range(-N,N+1)] for z in Z]
        count=pos=neg=0; separation=D*100
        for d in range(-N,N+1):
            l1,h1=cache[0][N+d]
            for e in range(abs(d)-N,N-abs(d)+1):
                l2,h2=cache[1][N+e]; q=N-abs(d)-abs(e)
                for f in range(-q,q+1):
                    l3,h3=cache[2][N+f]
                    a,b=A0.l-h1-h2-h3,A0.h-l1-l2-l3
                    assert a>0 or b<0,(N,label,d,e,f,a,b)
                    pos+=a>0; neg+=b<0; count+=1
                    separation=min(separation,max(a,-b))
        assert count==(4*N**3+6*N**2+8*N+3)//3==pos+neg
        print(f'N={N} {label}: {count} signed occupancies, +{pos}/-{neg}; |Fprime| > {((separation-1)*10**6)//D}/1000000')
for n in (20,32,64):check(n)

# Finite exact safeguards: the actual regular five-edge endpoints, both live
# special vertices, and left-preserving/right-distinguishing signed words.
from itertools import product
for n in range(9,65):
    for t in range(1,(n+1)//2):
        l,k=t-1,n-t+1
        strict={('L',i) for i in [*range(l+1),*range(k,n+1)]}|{('R',i) for i in [*range(l+1),*range(k,n+1)]}
        comp={('L',0),('R',0),('R',l),('L',k),('L',n),('R',n)}
        assert comp<=strict
        for c in ('L','R'):
            assert min(i for cc,i in strict if cc==c)==0
            assert max(i for cc,i in strict if cc==c)==n
            assert (c,0) in comp and (c,n) in comp
        assert t==1 or len(strict)>len(comp)
# The left and right frequency triples need not coincide. Count each separately.
def occ(word):
    b=[0]*3; d=[0]*3
    for j,sg,i in word:
        b[j]+=sg; d[j]+=(i==4)-(i==3)
    return tuple(b),tuple(d)
labels=list(product(range(3),(1,-1),range(1,5)))
w1=occ([(0,1,1)]);w2=occ([(0,-1,2)])
assert w1[1]==w2[1] and w1[0]!=w2[0]
for N in (1,2,3):
    Bs=set(); Ds=set()
    for word in product(labels,repeat=N):
        b,d=occ(word); Bs.add(b); Ds.add(d)
    assert len(Bs)==(2*N**3+6*N**2+7*N+3)//3
    assert len(Ds)==(4*N**3+6*N**2+8*N+3)//3
print('Regular endpoint/pure occupancy controls passed; no joint physical frame simulated.')
