"""Exact arithmetic and finite representative tag/buffer involution checks."""
from fractions import Fraction as F
from itertools import product
from check_asymmetric_hidden_phase import p
from check_tail_visible_phase import eps,sigp
assert 3*eps[1]/(1-p[1])<F(97,100)
assert F(7,10)/F(97,100)>F(72,100)
assert F(72,100)**2>F(51,100)>F(1,2)>F(7,10)**2
assert F(72,100)<F(3,4)<F(9,10)
assert (p[0]*F(7,10))*F(7,10)>eps[1]
assert p[0]>2*eps[1]
assert 3*sigp[0]**2/(p[1]-2*eps[0])>F(1,100)
assert eps[1]<F(1,5)
assert (F(3,10)+2*F(71,100)*F(1,100))**2/3+(eps[1]+F(1,100))**2<F(1,10)
for P in p:
    E=1-2*P
    D=((1-P)**2-P**2)/2
    assert D==E/2
    assert (P-2*E)**2/6+D==(1-P)**2/6+E**2
    # Mean coefficient scaled by lambda²/(3/4): low vs. high.
    assert -(1-P)*F(2,3)==-(P-2*E)*F(2,3)-2*E
    assert (1-5*E)**2>0

def g(h,z,D,stat):
    m=max(abs(h),abs(z))
    if m>12 and stat>=m*F(1,100):
        if min(abs(h),abs(z))>=F(97,100)*m:
            refl=abs(D)<=F(3,4)*m
        else:
            sgn=lambda x:(x>0)-(x<0)
            tag=sgn(z) if abs(z)>abs(h) else -sgn(h)
            refl=-F(7,10)*m<=tag*D<=F(3,4)*m
        if refl:return -z,-h
    if m>12 and abs(h)!=abs(z):
        dom=h if abs(h)>abs(z) else z
        if D*dom>0 and abs(D)>=F(9,10)*m:return z,h
    return h,z
S=(-1000,-980,-970,-969,-950,-20,-1,0,1,20,950,969,970,980,1000)
for h,z,D,stat in product(S,S,range(-1000,1001,20),(0,1,99)):
    out=g(h,z,D,stat)
    assert g(*out,D,stat)==(h,z)
    assert g(-h,-z,-D,stat)==tuple(-x for x in out)
print("Both-tail orbit tag/buffer involution, sign covariance, and Gaussian mean/scale identities checked.")
u=F(7,10); buf=F(97,100); long=F(3,4)
assert 2*u*u>buf*buf and 2*u*u<1<2*long*long
assert 3*eps[1]/(1-p[1])<buf
assert 3*eps[1]/(1-p[1]) < F(7,5)*u
print("Open buffer margin for both-tail prefactor preservation checked.")
