"""Enumerate the actual cyclic subgroup/flag incidence, and its rational residue rows."""
from collections import Counter
from fractions import Fraction
from math import comb, gcd


def prime_power_lines(p):
    n = p * p
    return [(1, p * t) for t in range(p)] + [(s, 1) for s in range(n)]


def toric_order(line, p):
    return gcd(line[1], p * p)


def check(p, k):
    n = p * p
    lines = prime_power_lines(p)
    assert len(set(lines)) == p * (p + 1)
    weights = {m: (-1) ** (k - 1 - m) * comb(k + 1, m + 2)
               for m in range(-2, k)}
    near = [[(1, p * j) for j in range(p)]]
    far = [[(a + p * j, 1) for j in range(p)] for a in range(p)]
    incidence = {m: Counter() for m in weights if m}
    scalars = Counter()
    count = 0
    for fiber in near + far:
        for origin in range(p):
            for scale in range(1, p):
                value = Fraction(weights[0])
                for m, c in weights.items():
                    if not m:
                        continue
                    line = fiber[(origin + scale * pow(2 * m, -1, p)) % p]
                    incidence[m][line] += 1
                    # Work directly with |C intersect mu_{p^2}|. Combining upper
                    # coefficient action and Tate length costs k+2 powers.
                    value += c * Fraction(toric_order(line, p), p) ** (k + 2)
                scalars[value] += 1
                count += 1
    assert count == p * (n - 1)
    assert all(set(counter.values()) == {p - 1} and len(counter) == len(lines)
               for counter in incidence.values())
    mu = -weights[0] * Fraction((p**k - 1) * (p**(k+2) - 1), p**(k+1) * (p+1))
    assert sum(x * multiplicity for x, multiplicity in scalars.items()) == mu * count
    assert 0 in scalars
    integers = [x * p**(k+2) for x in scalars]
    assert all(x.denominator == 1 for x in integers)
    assert gcd(*(int(x) for x in integers)) == p**(k+2) - 1
    # Nonzero transverse harmonic as a vector in Q[zeta], reduce by Phi_p.
    for scale in range(1, p):
        coefficients = [0] * p
        for m, c in weights.items():
            if m:
                coefficients[scale * pow(2*m, -1, p) % p] += c
        assert len(set(coefficients)) > 1
    return count, mu


if __name__ == '__main__':
    for p, k in ((7, 4), (11, 4), (11, 6), (13, 8), (17, 10)):
        count, mu = check(p, k)
        print(f'p={p}, weight {k}: {count} frames, average {mu}, second divisor {p**(k+2)-1}')
