"""Rational checks for Gaussian factorization and the guarded negative test."""
from fractions import Fraction as F
from check_asymmetric_hidden_phase import p

assert F(2,5)<p[0]<=p[1]<F(5,12)
assert ((p[1]+1)**2+p[1]**2+1+F(9,4))/2 < F(7,4)**2
assert (2-p[1])/4>F(19,48)
assert F(19,84)>F(1,5)
assert F(13,100) < 1-F(56,10)/F(34,3)-F(56,10)/15
assert F(1,361)+F(1,4096)<F(4,1000)
assert F(99,100)*(F(13,100)-2*F(4,1000))-F(1,100)>F(1,10)
assert -220 < 2*(-F(1001,10)-F(19,2))
assert 2*(-100+F(19,2)) < -180
assert F(1001**2,5)<200401
for P in p:
    C_low=(P+1)/2+3*P/4
    C_high=3*(P+1)/4+P/2
    assert C_high-C_low==F(1,4)
print("Exact Gaussian smoothing and guarded negative-rank bounds checked.")
