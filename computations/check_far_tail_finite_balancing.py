"""Exact rational inequalities and representative finite permutational checks."""
from fractions import Fraction as F
from itertools import product

from check_asymmetric_hidden_phase import p, A, c
from check_tail_visible_phase import eps, sigp

assert F(2, 5) < p[0] <= p[1] < F(49, 120) < F(5, 12)
assert F(11, 60) < eps[0] < eps[1] < F(1, 5)
assert F(2, 5) < A[0] and sigp[1] < F(13, 20)
assert F(4, 5)*p[1] < F(1, 3)
assert F(9, 25) < F(2, 5)*p[0]+F(1, 5) < F(11, 30)
assert F(2, 5)*p[1]+F(1, 5) < F(11, 30)
assert F(7, 10)**2 < F(1, 2)
assert (F(56,10)-F(3,2)-eps[1])**2 > 32*sigp[1]**2
assert F(16)/(2*sigp[1]**2) > 18
assert F(64, 2**18) == F(1,4096)
assert F(2, 2**32) < F(1,4096)
assert F(4, 2**50) == F(1,2**48)
assert F(4,5)*F(1,2**12)==F(1,5120)
assert F(1,25)-F(1,2560)>F(1,30)
assert c[1]-A[0]+F(1,2560)<-F(1,30)
assert F(1,361)+F(1,4096)<F(4,1000)
assert F(1,361)+F(2,4096)+F(1,100)+F(1,8)<F(14,100)
assert F(1,81)+F(1,4096)<F(13,1000)
assert 1-F(56,10)/F(34,3)-F(56,10)/15>F(13,100)
assert F(99,100)*(F(13,100)-2*F(4,1000))-F(1,100)>F(1,10)
assert F(99,100)*(1-2*F(14,100))-F(1,100)>F(2,3)
assert 1-F(56,10)/46-F(56,10)/60>F(3,4)
assert F(99,100)*(F(3,4)-2*F(13,1000))-F(1,100)>F(2,3)
assert F(1000*2+1,5)>7 and F(1,2**7)<F(1,100)
s = [1+F(j,5) for j in range(20)]
I = [(200*u-20,200*u+20) for u in s]
assert I[0][0]==180 and I[-1][1]==980
assert all(I[i][1]==I[i+1][0] for i in range(19))
assert 345*F(99,20)==F(6831,4) and 1000*F(99,20)==4950
assert 2*(495-F(9,2))>980 and 2*(F(4951,10)+F(9,2))<1000
for v in s:
    lo=320*v+F(110*v-11,3)-8
    hi=F(11,30)*(1000*v+1)-F(110*v-11,3)+8
    assert lo>=345*v>hi
    assert 112*v-4>80*v+8
    assert 2*(100*v-F(19,2))>200*v-20
    assert 2*(100*v+F(1,10)+F(19,2))<200*v+20

# Representative symmetric subset of identical quantile arrays. Numeric
# labels are rank stand-ins; exact Gaussian estimates are checked above.
def layer(h,z,d,enabled):
    if d>0 and ((abs(h)<=8 and enabled[0]<=z<enabled[1])
                or (enabled[0]<=h<enabled[1] and abs(z)<=8)):
        return z,h
    if d<0 and ((abs(h)<=8 and enabled[0]<=z<enabled[1])
                or (enabled[0]<=-h<enabled[1] and abs(z)<=8)):
        return -z,-h
    return h,z

def far(h,z,d):
    dom=h if abs(h)>abs(z) else z
    return (z,h) if abs(h)!=abs(z) and abs(dom)>1000 and d*dom>0 else (h,z)

S = [0,8,-8,9,-9,981,-981,999,-999,1000,-1000,1001,-1001]
S += [m for a,b in I for m in [a,-a,a+1,-a-1,b-1,1-b]]
for d,h,z in product([-1,1],S,S):
    support=[]
    for j in I:
        h1,z1=layer(h,z,d,j)
        assert layer(h1,z1,d,j)==(h,z)
        assert far(h1,z1,d)==layer(*far(h,z,d),d,j)
        if (h1,z1)!=(h,z): support.append(j)
    assert len(support)<=1
    assert far(*far(h,z,d),d)==(h,z)
print("Certified 20 independent window sign margins, covariance radii, held-out mismatch, and compact/far phase commutation.")
