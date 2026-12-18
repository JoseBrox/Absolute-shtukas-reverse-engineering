#!/usr/bin/env python3
"""Exact-M resonant retiming: interval admissibility and algebraic preservation."""
from fractions import Fraction as Q
import math
import sympy as S
p,s,t,a,b,s1,t1,ar,b1,h2,q,D,G,U,V=S.symbols("p s t a b s1 t1 ar b1 h2 q D G U V")
c=2*p-8*q
rich_mean=(2*ar+b1)/2
rich_second=2*ar**2+(b1*b1+h2)/2
sub1={h2:2*((D-s1*ar*ar)/t1-2*ar*ar)-b1*b1,b1:2*(q-s1*ar)/t1-2*ar}
assert S.simplify((s1*ar+t1*rich_mean-q).subs(h2,sub1[h2]).subs(b1,sub1[b1]))==0
assert S.simplify((s1*ar*ar+t1*rich_second-D).subs(h2,sub1[h2]).subs(b1,sub1[b1]))==0
A1,A0=S.symbols("A1 A0")
# Total squared gap depends only on common mean and second moment.
assert S.expand(s1*(c+3*ar)**2+t1*(c*c+6*c*rich_mean+9*rich_second)-
    ((s1+t1)*c*c+6*c*(s1*ar+t1*rich_mean)+9*(s1*ar**2+t1*rich_second)))==0
for n,m1,m2 in [(240000,Q(191,10000),Q(43,10000))]:
    assert m1+m2==Q(234,10000)
    assert (n*m1/24).denominator==1 and (n*m2/12).denominator==1
    assert n%16==0

# Standalone rational CP267 root certificate, independent of retuned half-rich variant.
ss,tt=Q(192,10000),Q(42,10000);mu=ss+tt
pp,aa,bb=S.symbols("pp aa bb")
q0=S.Rational(ss)*aa+S.Rational(tt)*bb
D0=S.Rational(ss)*aa*aa+S.Rational(tt)*bb*bb
G0=6*D0-16*q0*q0
d0=pp*(5*pp-2)
Fo=S.Matrix([S.Rational(ss)*(2*pp+3*aa-8*q0)**2-d0-5*G0,
             S.Rational(tt)*(2*pp+3*bb-8*q0)**2-d0+G0])
def logbox(k,n=32):
    x=Q(k-1,k+1);l=2*sum(x**(2*j+1)/Q(2*j+1) for j in range(n))
    return l,l+2*x**(2*n+1)/((2*n+1)*(1-x*x))
lo,h=logbox(2);l,hi=logbox(3)
pL=1-Q(3,8)*hi/lo;pH=1-Q(3,8)*l/h
r=Q(1,10**7);ca=Q(11070236,10**8);cb=Q(22344843,10**8)
P0=(pL+pH)/2
vs=(pp,aa,bb)
point=dict(zip(vs,map(S.Rational,(P0,ca,cb))))
rr=((pH-pL)/2,r,r)
N=Fo.jacobian((aa,bb)).subs(point).inv()
f=[S.expand(t) for t in N*Fo]
con=max(sum(sum(abs(Q(S.diff(v,j,k)))*rad for k,rad in zip(vs,rr)) for j in (aa,bb)) for v in f)
move=max(abs(Q(v.subs(point)))+abs(Q(S.diff(v,pp).subs(point)))*rr[0]+abs(Q(S.diff(v,pp,pp)))*rr[0]**2/2 for v in f)
assert con*r+move<r

# Interval arithmetic incl. exact sqrt bounds by integer squares.
def I(a,b=None):return Q(a),Q(a if b is None else b)
def Add(a,b):return a[0]+b[0],a[1]+b[1]
def Neg(a):return I(-a[1],-a[0])
def Sub(a,b):return Add(a,Neg(b))
def Mul(a,b):
    v=[x*y for x in a for y in b];return min(v),max(v)
def Sc(k,b):return Mul(I(k),b)
def Sq(a):
    if a[0]<=0<=a[1]:return I(0,max(a[0]**2,a[1]**2))
    return I(min(a[0]**2,a[1]**2),max(a[0]**2,a[1]**2))
def Sqrt(a):
    assert a[0]>0
    den=10**14
    def down(q):return math.isqrt(q.numerator*den*den//q.denominator)
    out=I(Q(down(a[0]),den),Q(down(a[1])+1,den))
    assert out[0]**2<=a[0] and out[1]**2>a[1]
    return out
Ao,Bo=I(ca-r,ca+r),I(cb-r,cb+r);P=I(pL,pH)
qO=Add(Sc(ss,Ao),Sc(tt,Bo)); DO=Add(Sc(ss,Sq(Ao)),Sc(tt,Sq(Bo)))
GO=Sub(Sc(6,DO),Sc(16,Sq(qO)))
Delta=Mul(P,Sub(Sc(5,P),I(2)))
UO=Add(Delta,Sc(5,GO))
s1=Q(191,10000);t1=Q(43,10000)
a1=Sc(Q(1,3),Add(Sub(Sqrt(Sc(1/s1,UO)),Sc(2,P)),Sc(8,qO)))
b1=Sub(Sc(2/t1,Sub(qO,Sc(s1,a1))),Sc(2,a1))
h2=Sub(Sc(2,Sub(Sc(1/t1,Sub(DO,Sc(s1,Sq(a1)))),Sc(2,Sq(a1)))),Sq(b1))
h=Sqrt(h2)
bminus,bplus=Sub(b1,h),Add(b1,h)
arms=(a1,bminus,Sc(2,a1),bplus)
for i,(l,r) in enumerate(arms):
    assert 0<l<r
    if i:assert arms[i-1][1]<l
    grad=Add(Sub(Sc(2,P),Sc(8,qO)),Sc(3,(l,r)))
    assert grad[0]>2*pH and grad[1]<6*pL  # both source-side gaps exceed 2p
for i in range(len(arms)):
    for j in range(len(arms)):
        if (i,j)==(0,2):continue
        L,R=Sc(2,arms[i]),arms[j]
        assert L[1]<R[0] or R[1]<L[0]
print("all old p,q,D,G and actual M retained")
print("retuned intervals a,b-,2a,b+:",[tuple(float(x) for x in a) for a in arms])
print("exact sole doubling and source-middle gaps certify")

