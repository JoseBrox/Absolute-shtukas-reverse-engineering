"""Exact Gaussian tilt, signed-mode orbit, and distinct-mark margin checks."""
from fractions import Fraction as F
from itertools import product
from check_asymmetric_hidden_phase import p,A,c
from check_tail_visible_phase import eps,sigp

alpha=beta=F(1,100); mu=vz=F(2,3)
sig2=sigp[0]**2
V0=sig2+alpha**2*vz
V=V0+beta**2
assert V>V0
assert beta*alpha/(sig2+beta**2)<F(1,40)
assert (2/(mu*(sig2+beta**2)/V)-1)/(2*F(7071,10000))<F(143,100)
assert A[0]*(F(138,100)-F(90,100))>eps[1]*(1+F(1,40))
assert c[0]*(F(138,100)-F(110,100))>2*eps[1]/40
assert c[0]*F(68,100)>eps[1]*(1+F(1,40))
assert F(115,100)>F(110,100)>F(9,10)
assert 3*eps[1]*alpha/sig2<F(2,100)
# sqrt 5 between 223/100 and 224/100
assert F(223,100)**2 < 5 < F(224,100)**2
assert eps[0]*F(223,100)/sigp[1]>F(6,10)
assert eps[1]*F(224,100)/sigp[0]<F(7,10)
assert (F(3,2)*alpha)**2/(F(9,4)*V0)==alpha**2/V0
assert p[0]>2*(eps[1]+alpha)
assert 63**2>1

def flip(h,z,d,Lam):
    if (abs(z)>100 and 10*abs(h)<=abs(z) and d*z<0
        and abs(d)>=F(11,10)*abs(z) and Lam>=alpha*abs(z)-beta*abs(h)):
        return -h,z
    return h,z
for h,z,d,Lam in product((-20,-10,-1,0,1,10,20),(-200,-100,0,100,200),
                         (-500,-220,-100,0,100,220,500),(0,1,2,3,99)):
    out=flip(h,z,d,Lam)
    assert flip(*out,d,Lam)==(h,z)
    if out!=(h,z):
        assert abs(z)>abs(h) and d*z<0 and abs(d)>F(9,10)*abs(z)

# For marks a1:a2=3:2 and cosmological lattice normalized to step 1,
# the ideal low support has exactly two pairs at distance of each mark.
low={-3,-2,0,2,3}
for a in (2,3):
    assert {(u,u+a) for u in low if u+a in low}=={(-a,0),(0,a)}
    other=5-a
    high={-a,0,a}
    assert not any(u+other in high for u in high)

print("Equal Gaussian rates, hidden-sign involution, distinct lattice cosets and endpoint rigidity checked.")
# Central-atom rigidity is independent of exact resonances in the steps.
p0=F(63,64); p1=F(1,64)
assert p0>p1
for q in [F(i,32) for i in range(32)]:
    assert p0*q+p1*(1-q)<p0
# With a resonant pair a and 2a, the small mark cannot supply the larger
# ideal coset even though the large mark could supply the smaller one.
for a in range(1,8):
    hi={-2*a,0,2*a}
    assert not any(x+a in hi for x in hi)
    lo={-a,0,a}
    assert -a+2*a in lo
print("Central-atom maxima and largest-amplitude induction also handle resonances.")
