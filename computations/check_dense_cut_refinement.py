"""Exact rational checks for the translated-tail bounds; not a sampled proof."""
from fractions import Fraction as F
from check_asymmetric_hidden_phase import p, A, c
from check_tail_visible_phase import eps, sigp
assert A[0] > F(2,5) and c[0] > F(1,4)
assert F(7,10)**2 < F(1,2)
assert F(7,10)*F(99,100)/F(5,2)-F(1,200)>F(27,100)
assert F(3,20) < 2*(F(99,1000)-F(1,50))
assert 2*(F(101,1000)+F(1,50)) < F(1,4)
assert F(2,5)*F(27,100)>2*F(1,5)*F(1,4)+F(2,1000)
assert F(1,4)*(F(27,100)-F(3,1000))> F(2,1000)
assert 2*sigp[1]**2 < 1
assert F(1,50)**2/(2*F(1,4)) == F(1,1250)
assert F(1,200)**2/2 == F(1,80000)
assert F(1,100)**2/2 == F(1,20000)
assert F(1,200)*F(99,100)/F(5,2)>F(1,10**6)
assert 2+2+2+64+1<72
assert F(1,4)-F(1,4)**2/F(5,2)==F(9,40)
assert F(5,2)-F(1,4)==F(9,4)
assert F(1,2)-p[1]>0
assert F(1,25)-F(1,2560)>F(1,30)
assert c[1]-A[0]+F(1,2560)<-F(1,30)
# elementary Gaussian upper bound exp(-9/2) < 1/64, using e>8/3
assert F(8,3)**9 > 64**2
print("Exact rational translated-tail, covariance, and variance bounds passed.")
