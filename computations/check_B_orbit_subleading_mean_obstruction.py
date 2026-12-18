"""Exact rational checks for the rare B-trigger mean diagnostic."""
from fractions import Fraction as F
from check_asymmetric_hidden_phase import p,A,c
from check_tail_visible_phase import eps,sigp
lam=F(7071,10000)
rho=F(69,50)
delta=4*lam/3-2*rho/(1+2*lam*rho)
assert lam**2<F(1,2)
assert delta>F(74,10000)
assert F(3,2)*delta**2>F(1,12500)
assert (F(2,3)-F(64,100))**2/(F(4,3))>F(1,2000)
assert (F(64,100)/40)**2/2>F(1,12500)
assert (F(64,100)/20)**2/(2*sigp[1]**2)>F(12,10000)
assert F(68,100)*c[0]>eps[1]*(1+F(1,40))
assert rho*c[0]>eps[1]*(1+F(1,40))+F(1,10)
assert 2*eps[0]-F(70,100)*A[1]>F(7,100)
assert F(74,100)**2/2<1
assert F(1,100)**2*F(2,3)**2/(2*sigp[0]**2)<F(3,50000)
assert F(19,20)*F(1,12500)==F(19,250000)>F(3,50000)
assert F(19,20)*F(1,2000)==F(19,40000)
for P in p:
    # scaled lambda²/(3/4) = 2/3; eps z slope =2 eps/3.
    E=1-2*P
    assert -(1-P)*F(2,3)+2*E/3==-P*F(2,3)
print("Rare activated low bias and faster high failure rate checked exactly.")
assert F(48,100)*A[0]>eps[1]*(1+F(1,40))
assert rho*A[0]>eps[1]*(1+F(1,40))+F(1,10)
alpha=F(1,100); vz=F(2,3)
v0=sigp[0]**2
dmax=(alpha*vz)**2/(2*(v0+alpha**2*vz))
assert dmax<F(3,50000)<F(19,250000)
kappa=vz*v0/(v0+alpha**2*vz)
assert kappa>F(6665,10000)
assert (2/kappa-1)/(2*lam)<F(143,100)
assert F(2,3)**2*alpha**2/(2*v0)<F(3,50000)
print("Exact subleading logarithmic rate, tilted visible band and faster exceptions checked.")
