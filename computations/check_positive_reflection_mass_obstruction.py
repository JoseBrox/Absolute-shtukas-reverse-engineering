"""Exact sign margins and representative positive-D far reflection involutions."""
from fractions import Fraction as F
from itertools import product
from check_asymmetric_hidden_phase import p, A, c
from check_tail_visible_phase import eps

assert p[1]<F(5,12)<F(3,7)
assert (3-7*p[1])/10>F(1,120)
assert 1-p[1]-F(2,5)*A[1]>2*eps[1]
assert p[0]>eps[1]
assert A[0]>2*eps[1]*F(71,100) # b=2 eps lambda and lambda<.71
assert F(11,60)*(F(1,3)-F(1,5))==F(11,450)
assert 1/F(7,10)+1<4 # W saddle with |w|≤1 fits unit-left band

S=(-3000,-1800,-1001,-1000,-9,-8,0,8,9,1000,1001,1800,3000)
def act(h,z,d):
    if abs(h)==abs(z): return h,z
    M=max(abs(h),abs(z))
    window=(M>1000 and min(abs(h),abs(z))<=8 and d!=0
            and F(1,4)*M<=abs(d)<=F(2,5)*M)
    if window:
        if d>0 and ((abs(h)<=8 and z>1000) or (h<-1000 and abs(z)<=8)):
            return -z,-h
        if d<0 and ((abs(h)<=8 and z<-1000) or (h>1000 and abs(z)<=8)):
            return -z,-h
        return h,z
    dom=h if abs(h)>abs(z) else z
    return (z,h) if M>1000 and dom*d>0 else (h,z)
for d,h,z in product(range(-1200,1201,25),S,S):
    t=act(h,z,d)
    assert act(*t,d)==(h,z)
    assert max(map(abs,t))==max(abs(h),abs(z))
assert act(0,1800,600)==(-1800,0)
assert act(-1800,0,600)==(0,1800)
print("Positive-reflection literal orbit, extreme margins, and residual exponent gap checked.")
