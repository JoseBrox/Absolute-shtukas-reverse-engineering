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
def det(a):
    x,y,z=a
    return x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0])
def solve(a,b):
    v=det(a);return [det([[b[i] if j==k else a[i][j] for j in range(3)] for i in range(3)])/v for k in range(3)]
def rhs(v):
    a,b,c=v
    return [(-2*(a-b))/3,(8*(a-c))/3,(-2*(b-c))/3]

# All points of the original W/DC connector rectangle, not new readings.
QTA=list(map(quant,[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]))
VBOX=hull(pt(Q(429,1000)),pt(Q(432,1000)))
VL=gaussian(VBOX.l,True).h
VH=gaussian(VBOX.h,True).l
PV=phi(VBOX)
a0,u0,tm=QTA
r=pt(Q(1,192000000));t0=tm-pt(Q(1,96000))
a=hull(a0-Q(5,2)*r,a0+Q(21,8)*r)
u=hull(u0-3*r,u0+3*r)
t=hull(t0-r,t0+r)
A,B,C3=map(mass,[a,u,t])
phA,phU,phT=map(phi,[a,u,t])
ctr=[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]
W=[[A,1-B,pt(0)],[1-A,pt(0),C3],[pt(0),B,1-C3]]
h=solve(W,rhs([x-y for x,y in zip((A,B,C3),ctr)]))
v=[pt(Q(2,3))+x for x in h]
assert all(VL<x.l<x.h<VH for x in v)
def Wder(ap,bp,cp):return [[ap,-bp,pt(0)],[-ap,pt(0),cp],[pt(0),bp,-cp]]
def check(xi,s):
    Du=(2*B-1)/3-1+2*xi
    up=-((2*A-1)/3+s*((2*C3-1)/3+xi))/Du
    upp=-(phA+phU*up*up+phT*s*s)*Q(2,3)/Du
    p=[phA,phU*up,phT*s]
    pp=[-a*phA,phU*(upp-u*up*up),-t*phT*s*s]
    Wp=Wder(*p); Wpp=Wder(*pp)
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    hp=solve(W,[y-dot(row,h) for y,row in zip(rhs(p),Wp)])
    hpp=solve(W,[y-dot(row,h)-2*dot(rowp,hp) for y,row,rowp in zip(rhs(pp),Wpp,Wp)])
    Z=[x/PV for x in hp]
    ZZ=[x/PV+VBOX*z*z for x,z in zip(hpp,Z)]
    q=pt(Q(2,5))-Q(3,2)*s
    dev=[q1-q*q0 for q1,q0 in zip(ZZ,Z)]
    term=dot([x/3 for x in hp],Z)+dot([(2*x-1)/6 for x in v],dev)
    M=max(max(-x.l,x.h) for x in dev)
    return term.l-M
def cert(m,n):
    lows=[]
    for j in range(m):
        xi=hull(pt(Q(j,20*m)),pt(Q(j+1,20*m)))
        for k in range(n):
            l=Q(-1,4)+Q(5*k,16*n)
            rs=Q(-1,4)+Q(5*(k+1),16*n)
            lows.append((check(xi,hull(pt(l),pt(rs))),j,k))
    return min(lows)

lo,j,k=cert(16,32)
assert lo>167*D//1000
print("512 exact closed inverse-length/slope boxes: stationary curvature > 167/1000.")

from itertools import product
kap=Q(1,16)
assert Q(255,1312)-kap>kap
assert Q(129,640)<Q(1,4) and Q(16,79)<Q(1,4)
def geometry():
    cases=0
    for n,omega,lam in product((9,12,17,28),(Q(1,100),Q(1,16),Q(1,9)),
                               (Q(1,129),Q(1,1000),Q(1,5000))):
        for t in range(1,(n+1)//2):
            s=t*omega/n
            A0=(Q(0),Q(0)); B0=(s,1-lam/2)
            C0=(5+omega,-kap*omega); Ln=(omega,kap*omega); R0=(Q(5),Q(0))
            slope=(C0[1]-B0[1])/(C0[0]-B0[0])
            assert -Q(1,4)<slope<0
            low=lambda x:C0[1]*x/C0[0]
            high=lambda x:B0[1]+slope*(x-B0[0])
            for v,w in (Ln,R0):
                assert s<v<C0[0] and low(v)<w<high(v)
            meet=(B0[1]-slope*s)/(kap-slope)
            assert Ln[0]<meet<C0[0] and high(meet)==kap*meet
            assert -Q(1,4)<(B0[1]-R0[1])/(B0[0]-R0[0])<0
            assert (C0[1]-R0[1])/(C0[0]-R0[0])==-kap
            cases+=1
    return cases
print("Exact native triangle, ray and slope controls:",geometry())

# Conservative physical excerpt of the same original true score bands.
a0,u0,tm=QTA
assert (a0-3*r).l>2*D//5 and (a0+3*r).h<D//2
assert gaussian(D//2,False).l>35*D//100
alpha=Q(35,100)/3; beta=Q(4,5)/100
assert alpha>beta
delta=Q(1,192)*Q(1,192000000)
assert Q(1,16384)*Q(1,192000000)<delta/3
qrows=0
for mod in (3,7,9,27):
    for x,p,w in product(range(7),repeat=3):
        for a,b,c,d,e,f in ((3*x,0,-6*x,p,2*x,w),(0,-x,0,p,0,w)):
            assert tuple(v%mod for v in (a+b+c+e,2*a+c+d,c+3*e+f))==((-x)%mod,p%mod,w%mod)
            qrows+=1
assert all(((3*a-3*b)%9==0)==(a==b) for a,b in product(range(3),repeat=2))
print("Primitive score-capacity, paid-layer injection and literal original row checks:",qrows)
print("Native image failure is from the true primitive band capacities, not a synthetic rank fixture.")
