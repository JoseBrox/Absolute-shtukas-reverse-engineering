#!/usr/bin/env python3
"""AW exact original projected labels and analytic margins."""
from fractions import Fraction as F
from itertools import product

b=F(1,48000)
right=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
assert [v[0] for v in right]==[1,1,1,0,1,0]
q=(2,3,7,2,3,7)
assert all([v[0] for v in [(1,0),(0,1),(1,1),(1,z)]]==[1,0,1,1] for z in q)
assert (F(1,4)-b)*F(404,480)/6>F(1,30)
print("literal unit/killed right and left names; full-profile killed-name lower bound > 1/30")

def Phi_up(x):
    return F(1,2)+F(2,5)*(x-x**3/6+x**5/40)
def Phi_lo(x):
    return F(1,2)+F(199,500)*(x-x**3/6+x**5/40-x**7/336)

assert F(223,71)>F(25,8)
assert Phi_up(F(95,100))<F(5,6)
assert Phi_up(F(42,100))<F(2,3)
assert Phi_lo(F(98,100))>F(5,6)
assert (F(5,2)*(F(1,12)+F(1,6)))/18==F(5,144)
assert (F(95,100)-F(1,2))/4==F(9,80)
assert F(4,5)+F(6,5)+F(1,4)==F(9,4)
for N in range(1,1201):
    m,r=divmod(N,3)
    counts=[m+(j<r) for j in range(3)]
    rd=sum(abs(c-F(N,3)) for c in counts)
    assert sum(counts)==N and rd<=F(4,3)
    if N>=360:
        assert F(5,144)-3/F(N)-F(1,60)>=F(1,120)
        assert F(9,80)-3/F(N)-F(1,20)>=F(1,20)
assert F(5,144)-3/F(360)-F(1,60)>=F(1,120)
assert F(9,80)-3/F(360)-F(1,20)>=F(1,20)
assert 2*120**2==28800 and 2*20**2==800
assert 12*b<F(1,60) and F(1161,2)*b<F(1,20)
assert (F(98,100)-F(42,100))/2+F(1,20)+6*b<F(34,100)
assert F(199,250)-F(1,100)>F(34,100)
print("1200 exact balanced-rounding checks; Gaussian margins, concentration exponents and omitted band")

# Independent exact finite score controls of selector inequalities.
# Marks in this loop are rational controls, not the proof's Gaussian quantiles.
A=[F(104,100),F(101,100),F(96,100)]
c=[x-A[-1] for x in A]
V0=[F(43,100)]*3
T0=[F(43,100),F(67,100),F(97,100)]
dx=range(-2,3)
xs=[F(x,10) for x in range(-19,20)]
ys=[F(y,10) for y in range(-11,12)]
checks=0
for j,x,y in product(range(3),xs,ys):
    rr=j if x+T0[j]>=-x-T0[0] else 0
    plus=(x+T0[j]>=-x-T0[0])
    label1=(y+A[j]>=-y-V0[j])
    baseR=max(x+T0[j],-x-T0[0])
    baseL=c[j]+max(y+A[j],-y-V0[j])
    assert baseR>=abs(x+T0[j])
    for eps in dx:
        T=[t+eps*3*b for t in T0]
        V=[v+eps*F(387,2)*b*((-1)**i) for i,v in enumerate(V0)]
        actualR=(x+T[j]) if plus else (-x-T[0])
        actualL=(y+A[rr]+c[rr]) if label1 else (-y-V[rr]+c[rr])
        assert actualR>=baseR-6*b
        assert actualL>=baseL-387*b
        checks+=1
print(checks,"exact same-original-word score transport checks (finite rational controls)")
