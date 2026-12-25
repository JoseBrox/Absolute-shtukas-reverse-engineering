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
def check(j,n,step):
    ctr=[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]
    a0,u0,tm=QTA
    r=pt(Q(1,192000000));t0=tm-pt(Q(1,96000))
    S=hull(pt(0),r/8); small=hull(-3*r,3*r)
    xi=hull(pt(Q(j,20*n)),pt(Q(j+1,20*n)))
    tp=pt(Q(step,16))
    a=a0-step*Q(5,2)*r+S; t=t0+tp*S; u=u0+small
    m=list(map(mass,[a,u,t])); A,B,C3=m
    def Wder(ap,bp,cp):return [[ap,-bp,pt(0)],[-ap,pt(0),cp],[pt(0),bp,-cp]]
    W=[[A,1-B,pt(0)],[1-A,pt(0),C3],[pt(0),B,1-C3]]
    Du=(2*B-1)/3-1+2*xi
    up=-((2*A-1)/3+tp*((2*C3-1)/3+xi))/Du
    upp=-(phi(a)+phi(u)*up*up+phi(t)*tp*tp)*Q(2,3)/Du
    p=[phi(a),phi(u)*up,phi(t)*tp]
    pp=[-a*phi(a),phi(u)*(upp-u*up*up),-t*phi(t)*tp*tp]
    Wp=Wder(*p); Wpp=Wder(*pp)
    h=solve(W,rhs([x-y for x,y in zip(m,ctr)]))
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    hp=solve(W,[y-dot(row,h) for y,row in zip(rhs(p),Wp)])
    hpp=solve(W,[y-dot(row,h)-2*dot(rowp,hp) for y,row,rowp in zip(rhs(pp),Wpp,Wp)])
    v=[pt(Q(2,3))+x for x in h]
    assert all(VL<x.l<x.h<VH for x in v)
    Z=[x/PV for x in hp]
    ZZ=[x/PV+VR*z*z for x,z in zip(hpp,Z)]
    q=pt(Q(31,100) if step==1 else Q(1,2))
    dev=[q1-q*q0 for q1,q0 in zip(ZZ,Z)]
    term=dot([x/3 for x in hp],Z)+dot([(2*x-1)/6 for x in v],dev)
    M=max(max(-x.l,x.h) for x in dev)
    return term.l-M

QTA=list(map(quant,[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]))
VR=hull(pt(Q(429,1000)),pt(Q(432,1000)))
VL=gaussian(VR.l,True).h
VH=gaussian(VR.h,True).l
PV=phi(VR)
n=64
for c,d in (('L',1),('R',-1)):
    lo=min(check(k,n,d) for k in range(n))
    assert lo>3*D//10,(c,lo)
    print(f'{c}: {n} exact closed inverse-length boxes; normalized stationary second derivative > {(lo*1000-1)//D}/1000.')

# Separate exact integer-length guard for the sole exceptional right occupancy.
a0,u0,tm=QTA
r=pt(Q(1,192000000));t0=tm-pt(Q(1,96000))
S=hull(pt(0),r/8); small=hull(-3*r,3*r)
A,B,C=map(mass,[a0+Q(5,2)*r+S,u0+small,t0-S/16])
def sign_uprime_minus_eighth(xi):
    return (2*A-1)/3-(2*C-1)/48+(2*B-1)/24-Q(1,8)+Q(3,16)*xi
g27=sign_uprime_minus_eighth(Q(1,27))
g28=sign_uprime_minus_eighth(Q(1,28))
assert g27.l>0 and g28.h<0,(g27.l,g28.h)
print("Exceptional right occupancy: u'_R > 1/8 for integers 20..27, < 1/8 for N>=28.")
