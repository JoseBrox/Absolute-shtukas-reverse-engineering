"""CP069: exact polynomial and lattice sanity checks (not a prismatic proof)."""
from fractions import Fraction as F
from itertools import product
import sympy as sp

l,v,z=sp.symbols('lambda v z')
a,b,c,d=-4*(1+l)/3,2*l,0,-l*l/3
res=z**3-b*z**2+(a*c-4*d)*z+4*b*d-a*a*d-c*c
assert sp.expand(res.subs(z,v+2*l/3)-v**3-16*l*l*(1-l)**2/27)==0
# Exact inverse for the evaluated ramified Cech algebra of Z_2[sqrt(2)].
p=sp.sqrt(2)
for n in range(1,6):
    inds=list(product(range(2),repeat=n))
    mat=sp.Matrix([[sp.prod(((-1)**g[i]*p)**j[i] for i in range(n)) for j in inds] for g in inds])
    inv=mat.inv()
    diff=2*p
    # Basis of the normalization: each coordinate multiplied by the different^n.
    # Coefficients in Z[sqrt(2)], and one lower uniformizer power fails.
    for i in range(len(inds)):
        for exp, expected in [(n,True)]:
            col=[sp.expand(x*diff**exp) for x in inv[:,i]]
            assert all(x.coeff(p).is_Integer and (x-x.coeff(p)*p).is_Integer for x in col)
        col=[sp.expand(x*diff**n/p) for x in inv[:,i]]
        assert any(not (x.coeff(p).is_Integer and (x-x.coeff(p)*p).is_Integer) for x in col)
print('cubic resolvent identity; exact different conductor in tensor degrees 1..5 for Q_2(sqrt(2))')
# Budget for the second family of multipliers, using integer arithmetic.
for A in (1,10,100,1000,10000):
    for s in (0,1,7,31,100,1000):
        assert sum(A//(i+1)**2 for i in range(s+1)) <= 2*A
        # When excluded up to the floor, remaining t gives strict unrounded cutoff.
        for i in range(s+1):
            assert (A//(i+1)**2+1)*(i+1)**2>A
print('30 exact allocation budget checks, with unrounded cutoffs')
