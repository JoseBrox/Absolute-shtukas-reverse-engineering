"""Exact gate inequalities and representative native involutions."""
from fractions import Fraction as F
from itertools import product
from check_asymmetric_hidden_phase import p,A,c
from check_tail_visible_phase import eps
theta=F(9,10)
assert theta**2>F(1,2)
assert theta*A[1]<p[0]
assert theta*A[0]>eps[1] and theta*c[0]>eps[1]
assert F(11,60)/3==F(11,180)
assert p[0]>F(2,5)
for P in p:
    E=1-2*P
    assert P/2>E and (1-P)/2>E
    A2=(1-P)**2/2
    c2=P**2/2
    Delta=A2-c2
    assert Delta==E/2
    vL=A2/3+E**2
    vH=c2/3+E**2+Delta
    assert vH-vL==E/3
# Gate exact involution with equal-magnitude ties fixed.
def gated(h,z,d):
    if h==z or h==-z: return h,z
    dom=h if abs(h)>abs(z) else z
    return (z,h) if dom*d>0 and abs(d)>=theta*abs(dom) else (h,z)
S=[-3000,-2000,-1801,-1800,-1799,-1000,-900,-1,0,1,900,1000,1799,1800,1801,2000,3000]
for h,z,d in product(S,repeat=3):
    out=gated(h,z,d)
    assert gated(*out,d)==(h,z)
    assert max(map(abs,out))==max(abs(h),abs(z))
print("Gate involution, exact window inequalities, and sharp residual variance gap checked.")
# Exact quadratic tilt and variance identities for gate-free sign matching.
S2=F(1,2)
assert 3+4*S2==5
for E in (F(11,60),F(1,5)):
    # S=lambda, ell=eps*lambda; squares below scaled by S².
    A2=S2*(1+E)**2/4
    c2=S2*(1-E)**2/4
    Ab2=S2*(1+5*E)**2/4
    cb2=S2*(1+3*E)**2/4
    Delta=A2-c2
    assert Ab2/5-(A2/3+E**2)==-S2*(1-5*E)**2/30
    assert Delta+cb2/5-(A2/3+E**2)==E/3-(1-7*E)**2/60
assert F(11,180)-F(2,5)**2/60>F(7,120)
print("Gate-free rare-sector Gaussian tilt and sharper positive gap checked.")
