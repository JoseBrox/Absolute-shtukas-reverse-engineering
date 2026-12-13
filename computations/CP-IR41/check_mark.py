"""Independent finite index and scalar checks for IR41, no field comparison."""
from collections import Counter
from fractions import Fraction
from math import comb

P, C = 5, 13
b4, r4 = Fraction(-4, 189), Fraction(-31, 32)
plane, line = 1 / (b4 * (1-r4)), 1 / (b4 * (1+2*r4))
assert (plane, line) == (-24, Fraction(252, 5))
smooth = C**2 - pow(C, -4, P)
assert smooth % P == 3 and pow(23, 4, 25) != 1
assert 96 + 119 - 215 == 0
assert (1 - (-1)**5) // (1 - (-1)) == 1

for j in (1, 3, 4):
    coefficient = comb(4, j) * 2**(4-j) * 4**j
    factor = Fraction(plane * 2 * coefficient, -4 * 24)
    assert factor == {1: 64, 3: 256, 4: 128}[j]
    assert factor.denominator == 1 and (96 - 119) * factor.numerator % P
    print("bottom", j, "factor", factor, "signed mod 5",
          (96 - 119) * factor.numerator % P)


def weight(a, b, j):
    return comb(4, j) * (2*a)**(4-j) * (4*b)**j % P


def check_level(m):
    # Test the two progressions through three periods and both b changes.
    for parity in (0, 1):
        a_set = range(parity, 2*m, 2)
        assert sorted((C*a) % (2*m) for a in a_set) == list(a_set)
        values = Counter()
        for a in a_set:
            for k in range(4):
                if 0 < (e := 2*m*k+a) <= 6*m:
                    values[e] += 1
                if k and 0 < (e := 2*m*k-a) <= 6*m:
                    values[e] += 1
            # b occurs only through its residue in all weights.
            for b in range(P):
                for j in (1, 3, 4):
                    w = weight(a, b, j)
                    assert w == weight(2*m-a, (-b) % m, j)
                    assert (C**4*w) % P == weight((C*a) % (2*m), (C*b) % m, j)
        assert values == Counter({e: 2 for e in range(2-parity, 6*m+1, 2)})
    assert sorted((C*b) % m for b in range(m)) == list(range(m))
    # Exponent indexing in the cyclotomic fiber norm.
    for r in range(P):
        fiber = [b for b in range(m) if b % P == r]
        assert [b-r for b in fiber] == list(range(0, m, P))
        assert (r * len(fiber)) % m == r * (m//P)
    print("level", m, "both parities and smoothing verified")


for n in range(1, 5):
    check_level(P**n)
