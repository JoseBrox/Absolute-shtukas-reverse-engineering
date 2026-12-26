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

# AP28K exact verified Gaussian enclosure for the literal EX connector rectangle.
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
def deriv(xi,Aa,At):
    Du=(2*B-1)/3-1+2*xi
    up=-((2*A-1)/3*Aa+At*((2*C3-1)/3+xi))/Du
    p=[phA*Aa,phU*up,phT*At]
    Wp=Wder(*p)
    hp=solve(W,[y-sum(t*x for t,x in zip(row,h)) for y,row in zip(rhs(p),Wp)])
    Z=[x/PV for x in hp]
    F=sum((2*x-1)/6*z for x,z in zip(v,Z))
    return Z,F
for part in range(16):
    xi=hull(pt(Q(part,16*128)),pt(Q(part+1,16*128)))
    for aa,at in [(1,0),(0,1),(1,4)]:
        Z,F=deriv(xi,aa,at)
        err=max(max(abs(z.l),abs(z.h)) for z in (Z[0],Z[2]))
        other=I(-err,err)*Q(2,128)
        neg=F-hull(pt(-1),pt(Q(-1,4)))*Z[1]+other
        pos=F-hull(pt(0),pt(1))*Z[1]+other
        mid=F+Z[1]*Q(1,10)
        if at==0:
            assert neg.h<0<pos.l
            assert mid.l>Q(1,50)*D and mid.h<Q(1,25)*D
        if aa==0:
            assert pos.h<0<neg.l
            assert mid.l>Q(1,200)*D and mid.h<Q(1,50)*D
        if aa==1 and at==4:
            assert pos.h<0<neg.l

print("48 exact derivative boxes for the true signed left occupancy")
# The literal left coefficient of the selected word on all L coordinates at matched value x.
As=[quant(pt(Q(n,480))) for n in (408,404,400)]
AVG=sum(y-As[2] for y in As)/3
gg=lambda zz: 2*phi(zz)+zz*(2*mass(zz)-1)
AL=AVG+sum(map(gg,As+[VBOX]*3))/6
ca=As[1]-As[2]
A1A=As[0]+As[0]-As[2]
A3A=As[2]
# Two active positions only: one 3− against fixed 2+ baseline, each left1.
eta=I(0,D//100)
# q=7 literal right slot2 pair3; choose first right3− hence two same corrections.
base1=lambda x:x+As[1]+ca
m3=Q(1525,4000);m4=Q(1125,4000);m1=1-m3-m4
S=lambda x:(1-2*m3)*x+m1*As[1]+ca-Q(1,10)*VBOX+I(0,D//2000)*(A3A-As[1]-ca)
assert S(3).h<(AL-eta).l and S(Q(31,10)).l>(AL-eta).h

assert S(3).h<Q(104146,100000)*D and S(Q(31,10)).l>Q(106487,100000)*D
assert (AL-eta).l>Q(104293,100000)*D and (AL-eta).h<Q(105438,100000)*D
assert m3*(6+2*Q(429,1000))-m4*(Q(31,5)+2*Q(432,1000))>Q(3,5)
assert Q(9,2000)<Q(3,5)
assert (7,7)==(6+1,7) and (1,7)==(-6+7,7)
print("checked original held crossing and positive signed left replacement margins")
print("scope: confined source/covariance support only, not a held least-ratio obstruction")
