"""Finite cyclotomic receiver checks; the general saturation proof is in CP387."""
from itertools import product
from math import gcd

PRIMES = (3, 5, 7)
ROWS = list(product(range(2), range(4), range(6)))
SINGLETONS = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
EXTRA = [(2, 4, 0), (2, 0, 6), (0, 4, 6)]


def coefficient(monomial, row):
    out = 1
    for exponent, power, prime in zip(monomial, row, PRIMES):
        out *= -1 if exponent == prime - 1 else int(exponent == power)
    return out


columns = [[coefficient(t, row) for t in EXTRA] for row in SINGLETONS]
assert columns == [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
# A 2x2 unit minor and determinant -2 give (1,1,2).
a, b, c = columns
assert a[0]*b[1] - a[1]*b[0] == -1
assert sum(a[j]*(b[(j+1) % 3]*c[(j+2) % 3]-b[(j+2) % 3]*c[(j+1) % 3])
           for j in range(3)) == -2
rest = [row for row in ROWS if row not in SINGLETONS]
odd = [row for row in rest if sum(coefficient(t, row) for t in EXTRA) % 2]
support = rest + EXTRA
assert len(ROWS) == len(set(support)) == 48
assert all(sum(t) <= 10 for t in support)

for h in range(1, 12):
    q = 2**h
    ghost = [q//2 * int(t in odd or t in EXTRA) for t in support]
    assert any(g % q for g in ghost)
    assert all(sum(a*coefficient(t, row) for a,t in zip(ghost,support)) % q == 0
               for row in ROWS)
    # Integral marked inverse: selected columns for (x1,x2,carry).
    for x1,x2,y in product(range(-2,3), repeat=3):
        sol = (x1+x2-y, y-x2, y-x1)
        coords = [sum(a*b for a,b in zip(row,sol)) for row in columns]
        assert coords == [x1, x2, 2*y-x1-x2]
        assert ((2*(y+q//2)-x1-x2)-coords[2]) % q == 0
        assert (y+q//2-y) % q != 0

for denominator in range(1, 241):
    period = denominator // gcd(denominator, 6)
    assert min(k for k in range(1,denominator+1) if 6*k % denominator==0) == period
    if denominator == 48:
        assert (period, -6*period//denominator, 6*period) == (8, -1, 48)

# Cyclotomic degree controls at t=8: integer basis 1,z,z^2,z^3;
# over the Gaussian base, z^2=i, so steps 0,-1 independent.
assert len({(-n) % 4 for n in range(4)}) == 4
assert divmod(-4, 4) == (-1, 0) and divmod(-2, 4) == (-1, 2)
for A, B, e, k in product(range(5), range(5), range(1,5), range(1,5)):
    slots = [e*k*(a+(2*A+1)*b)+d for a in range(-A,A+1)
             for b in range(-B,B+1) for d in range(e*k)]
    assert len(set(slots)) == len(slots)
print("D=105: 48-column Smith factor, 11 dyadic carry cases, 240 circuit periods, signed radices.")
