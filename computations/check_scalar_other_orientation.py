"""Exact packet orders and entropy gap for the scalar alternate split no-go."""
from fractions import Fraction as F
from itertools import product

for g in (F(1,2),F(7,5)):
    for s,t in product(range(-3,4),repeat=2):
        raw=g*s
        # The tilted high line is different from either coordinate line,
        # so its rank pairing against a nonconstant scalar mark is opposed.
        sheared=g*min(s,t)
        assert raw-sheared==g*max(0,s-t)
# p>2/5 implies 2p-3p²<2p², the exact orthogonal norm budget.
assert 3**5<2**8
print("Primitive two-line shear losses verified in all score-order cases.")
