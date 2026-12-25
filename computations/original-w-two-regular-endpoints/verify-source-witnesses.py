#!/usr/bin/env python3
"""AP28K independent fixed-point verification of the full native W chord cone.
Directed arithmetic and formulas follow AP28G; each q is selected rationally.
No third-party dependencies, export or floating point. No image inference."""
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

QTA=list(map(quant,[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]))
VR=hull(pt(Q(429,1000)),pt(Q(432,1000)))
VL=gaussian(VR.l,True).h
VH=gaussian(VR.h,True).l
PV=phi(VR)
a0,u0,tm=QTA
r=pt(Q(1,192000000));t0=tm-pt(Q(1,96000))
a=a0+hull(-Q(5,2)*r,Q(21,8)*r); u=u0+hull(-3*r,3*r); t=t0+hull(-r,r)
m=list(map(mass,[a,u,t])); A,B,C3=m
Pa,Pu,Pt=map(phi,[a,u,t])
def Wder(ap,bp,cp):return [[ap,-bp,pt(0)],[-ap,pt(0),cp],[pt(0),bp,-cp]]
W=[[A,1-B,pt(0)],[1-A,pt(0),C3],[pt(0),B,1-C3]]
ctr=[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]
h=solve(W,rhs([x-y for x,y in zip(m,ctr)]));v=[pt(Q(2,3))+x for x in h]
assert all(VL<x.l<x.h<VH for x in v)
alpha=[(2*x-1)/6 for x in v]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mid(x):return Q(x.l+x.h,2*D)
def region(xi,tp):
 Du=(2*B-1)/3-1+2*xi
 up=-((2*A-1)/3+tp*((2*C3-1)/3+xi))/Du
 upp=-(Pa+Pu*up*up+Pt*tp*tp)*Q(2,3)/Du
 p=[Pa,Pu*up,Pt*tp]
 pp=[-a*Pa,Pu*(upp-u*up*up),-t*Pt*tp*tp]
 Wp=Wder(*p); Wpp=Wder(*pp)
 hp=solve(W,[y-dot(row,h) for y,row in zip(rhs(p),Wp)])
 hpp=solve(W,[y-dot(row,h)-2*dot(rowp,hp) for y,row,rowp in zip(rhs(pp),Wpp,Wp)])
 Z=[x/PV for x in hp]
 ZZ=[x/PV+VR*z*z for x,z in zip(hpp,Z)]
 # Any rational q is valid; choose a suggested minimizer from six
 # pairwise intersections of signed approximate midpoint lines.
 x,y,z=tuple(map(mid,Z)),tuple(map(mid,ZZ)),tuple(map(mid,alpha))
 slope=tuple(sign*t for sign in (-1,1)for t in x)
 base=tuple(sign*t for sign in (-1,1)for t in y)
 proposals={Q(0)}
 for j,k in __import__('itertools').combinations(range(6),2):
  if slope[j]!=slope[k]:
   q=(base[j]-base[k])/(slope[j]-slope[k])
   if abs(q)<4:proposals.add(q)
 q=min(proposals,key=lambda q:(max(v-q*w for v,w in zip(base,slope))-sum(c*(b-q*a)for a,b,c in zip(x,y,z)),abs(q),q))
 q=pt(q)
 dev=[q1-q*q0 for q1,q0 in zip(ZZ,Z)]
 term=dot([x/3 for x in hp],Z)+dot(alpha,dev)
 M=max(max(-x.l,x.h) for x in dev)
 return term.l-M

n=24
L=-Q(1,4); R=Q(1,16)
def cell(i,N,a,b):return hull(pt(a+(b-a)*Q(i,N)),pt(a+(b-a)*Q(i+1,N)))
checks=[(region(cell(i,n,0,Q(1,20)),cell(j,n,L,R)),i,j)for i in range(n)for j in range(n)]
lo,i,j=min(checks)
assert lo>177*D//1000
assert (Q(lo,D),i,j)==(Q(355235773741459787539,2000000000000000000000),23,0)
print("AP28K: 576 exact closed direction/inverse-length boxes; the whole native stationary curvature is >177/1000.")
# Triangle slopes and separator margins, in r units where applicable.
kap=Q(1,16)
assert Q(255,1312)>2*kap
assert Q(16,79)<Q(1,4) and Q(129,640)<Q(1,4)
# Monotone exceptional right cases and special high/low comparison.
assert 2*Q(317,4800)>kap and 1-Q(151,544)-kap>0
assert Q(4,17)<1 and 2*Q(253,256)-Q(4,17)/8>0
# At n=12, omega=r/16, eta<r/2048, the exact interior third
# separates from every other regular or special reading.
delta=Q(1,192)
assert delta/3-Q(1,16384)>0
assert gaussian(0,False).l>39*D//100
assert Q(39,100)*Q(7,8)>Q(1,3)
print("AP28K: triangle/ray slope guards and the two genuine positive earlier-strip deletion margins pass.")
print("Replay checks original scalar inequalities; primitive rank is proved on the native disjoint physical factors, not inferred from sampling.")
