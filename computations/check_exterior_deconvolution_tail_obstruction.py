"""Exact polynomial instances and rational variance-gap bounds."""
from fractions import Fraction as F
from check_asymmetric_hidden_phase import p
from check_tail_visible_phase import eps

assert F(2,5)<p[0]<=p[1]<F(5,12)
assert F(11,60)<eps[0]<=eps[1]<F(1,5)
assert F(4,3)*F(2,5)*F(11,60)==F(22,225)
assert F(1,3)*F(11,60)*F(3,5)==F(11,300)
assert 1-F(1,2)/F(3,4)==F(1,3)
# Symbolic identities in S=A+c and ell=A−c, with eps²=2 ell².
# Coefficient tuples use ordered monomials (S²,S*ell,ell²).
A2=(F(1,4),F(1,2),F(1,4))
c2=(F(1,4),-F(1,2),F(1,4))
cb2=(F(1,4),F(3,2),F(9,4))
Ab2=(F(1,4),F(5,2),F(25,4))
Delta=tuple(a-c for a,c in zip(A2,c2))
vH=tuple(c/3+d for c,d in zip(cb2,Delta))
assert tuple(u-a/3-e for u,a,e in zip(vH,A2,(0,0,2)))==(0,F(4,3),-F(4,3))
assert tuple(u-a/3 for u,a in zip(vH,Ab2))==(0,F(2,3),-F(4,3))
print("Exterior residual conditional variance and both exact exponent gaps checked.")
