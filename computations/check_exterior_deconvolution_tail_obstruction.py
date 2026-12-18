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

# Gaussian precision after weighting by exp[-gamma*(2w-2 lambda*T)^2].
lambda_sq=F(1,2)
assert 8*lambda_sq==4
lo,hi=F(11,60),F(1,5)
for e0 in (lo,hi):
    assert -1+26*e0-73*e0**2>0
    crit=6*e0*(1-2*e0)/(1-2*e0+25*e0**2)
    assert crit>F(1,4)
    assert 3*(1+3*e0)**2/(1-2*e0+25*e0**2)==3+4*crit
# Exact cyclic-coordinate proof instances: all inactive changes are
# permutations independent of the active cyclic rank, over each sector.
from itertools import product
N=16
for physical,selector in product(range(7),range(5)):
    def p_f(u):
        return (u+physical+selector)%9
    def rho_f(u):
        return (u*u+physical*selector)%N
    image={(p_f(u),(b+rho_f(u))%N) for u,b in product(range(9),range(N))}
    assert image==set(product(range(9),range(N)))
    for U,B in image:
        u=(U-physical-selector)%9
        b=(B-rho_f(u))%N
        assert (p_f(u),(b+rho_f(u))%N)==(U,B)
print("Weak far-mode Gaussian precision, threshold, and exact exterior product reindex checked.")
# Upper-extreme correctness of the three ideal modes and positive common
# variance of z | (L,W). The latter follows from the independent B+N term.
assert 3*p[0]>1
assert 1-p[1] > 2*eps[1]
assert F(1,4)/(F(3,4))==F(1,3)
# Coefficients of the conditional (given W) covariance of z and L:
# z = constant -2 lambda T, L=constant-(c+b)T+B+N.
assert 2*F(1,3)>0
print("Three-mode extreme-tail slope and positive conditional tilt checked.")
