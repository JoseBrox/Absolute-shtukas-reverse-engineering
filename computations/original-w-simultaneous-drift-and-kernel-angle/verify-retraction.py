#!/usr/bin/env python3
"""Exact controls for AP27FV's unchanged exterior contraction.

Controls verify literal coefficient algebra and a separate unscored calibration.
They do not construct a synchronized physical W realization or measure its angles.
Optional argv[1] is the exact immutable W source, read without modification.
"""
from functools import reduce
from itertools import product
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys

W_SHA = "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1"
if len(sys.argv) > 1:
    s = Path(sys.argv[1]).read_bytes()
    assert sha256(s).hexdigest() == W_SHA
    txt = s.decode("utf-8")
    assert r"q=(2,3,7,2,3,7)" in txt
    assert r"e_1,e_2,e_1+e_2,e_1+q_re_2" in txt
    assert r"(S_1+A_j+c_j,\ S_2-A_3,\ S_3-V_j+c_j,\ S_1+V_j+c_j)." in txt

e1 = (1, 0, 0)
e2 = (0, 1, 0)
e3 = (0, 0, 1)
cs = ((1, 2, 0), e1, (1, 1, 1), e2, (1, 0, 3), e3)
q = (2, 3, 7, 2, 3, 7)
filler = tuple((j, v[1]) for j, v in enumerate(cs) if v[1])
slot2 = tuple((j, v[2]) for j, v in enumerate(cs) if v[2])
left = tuple(tuple((j, v[0]) for j, v in enumerate(
    ((1,0), (0,1), (1,1), (1,qj))) if v[0]) for qj in q)
assert filler == ((0,2),(2,1),(3,1))
assert slot2 == ((2,1),(4,3),(5,1))
assert all(row == ((0,1),(2,1),(3,1)) for row in left)
assert dict(filler)[2] == dict(slot2)[5] == dict(left[0])[0] == 1
print("Literal DC/W readers and the three unit reattachment coefficients passed.")

def times(x):
    return reduce(lambda a,b: a*b, x, 1)

fw = tuple(v for _, v in filler)
sw = tuple(v for _, v in slot2)
lw = tuple(v for _, v in left[0])
def factors(n):
    return [fw]*(n-2) + [sw] + [lw]*n

def norm_sq(n):
    return 11*6**(n-2)*3**n

for n in range(2, 6):
    assert sum(times(w)**2 for w in product(*factors(n))) == norm_sq(n)
for n in range(20, 129):
    assert times(sum(x*x for x in v) for v in factors(n)) == norm_sq(n)
print("Actual coefficient squared row sum: 11*6^(N-2)*3^N; 4 direct products and 109 exact factor controls passed.")

# Algebraic cross-check of the two literal dominant right scores. The strict
# inequalities used here are premises of the exact native support proofs;
# this is not a numerical solver of the actual compensation.
for a,u,t,S,X in product(
        (F(2,5),F(1,2)), (F(33,50),F(7,10)),
        (F(19,20),F(49,50)), (F(1,100),F(3,2)),
        (F(3,2),F(5,2))):
    assert a < u < t < X and S > 0
    assert max(S+a, S+u, -S-u) == S+u
    assert max(-X+u, -X+t, X-t) == X-t
print("32 exact controls of the literal (retained) right dominant-score inequalities passed.")

# Weighted Cauchy equality witness on a small literal coefficient family.
coeffs = [times(w) for w in product(*factors(3))]
weights = [2+i%13 for i in range(len(coeffs))]
cost = sum(F(c*c,d) for c,d in zip(coeffs,weights))
x = [F(c,d) for c,d in zip(coeffs,weights)]
assert sum(c*v for c,v in zip(coeffs,x)) == cost
assert sum(d*v*v for d,v in zip(weights,x)) == cost
assert 5*(sum(c*v for c,v in zip(coeffs,x)))**2 == 5*cost*cost
print("Exact weighted row norm witness on the literal coefficient products passed.")

# Unscored calibration: outer tape weights and the one actual first-active
# coefficient matrix. No physical membership or face identification here.
G = tuple(tuple(sum(w[i]*w[j] for w in cs) for j in range(3)) for i in range(3))
assert G == ((4,3,4),(3,6,1),(4,1,11))
det = (G[0][0]*(G[1][1]*G[2][2]-G[1][2]*G[2][1])
      -G[0][1]*(G[1][0]*G[2][2]-G[1][2]*G[2][0])
      +G[0][2]*(G[1][0]*G[2][1]-G[1][1]*G[2][0]))
assert det == 89
for i in range(3):
    for j in range(3):
        value = sum((c*w[i])*(c*w[j]) for c,w in product(coeffs,cs))
        assert value == norm_sq(3)*G[i][j]
print("Exact nondegenerate unscored DJ first-active calibration passed; not a scored covariance or physical angle measurement.")
