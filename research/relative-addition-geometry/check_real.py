"""Finite exact tests of the mixed Hodge coefficient and signed point formulas."""
from collections import defaultdict
from fractions import Fraction
from math import comb, gcd, isqrt


def product(linears, p):
    out = {(0, 0, 0): 1}
    for linear in linears:
        new = defaultdict(int)
        for exp, coeff in out.items():
            for i, a in enumerate(linear):
                index = list(exp)
                index[i] += 1
                new[tuple(index)] += a * coeff
        out = {e: x % p for e, x in new.items()}
    return out


def rank(columns, p):
    pivots = {}
    for vector in columns:
        vector = {e: x for e, x in vector.items() if x % p}
        while vector:
            h = max(vector)
            if h not in pivots:
                inv = pow(vector[h], -1, p)
                pivots[h] = {e: x * inv % p for e, x in vector.items()}
                break
            x = vector[h]
            for e, y in pivots[h].items():
                vector[e] = (vector.get(e, 0) - x * y) % p
                if not vector[e]:
                    del vector[e]
    return len(pivots)


def hodge_tests():
    checks = 0
    for k in range(1, 8):
        monomials = [(i, j, k - i - j) for i in range(k + 1) for j in range(k - i + 1)]
        assert len(monomials) == comb(k + 2, 2)
        assert sum(e[2] for e in monomials) == comb(k + 2, 3)
        assert sum(e[2] % 2 for e in monomials) == sum(k - j + 1 for j in range(1, k + 1, 2))
        checks += 3
        for threshold in range(k + 1):
            # RA86 normal form: independent plane coordinates, rational r_m=m.
            cols = [product([(1, 0, m)] * i + [(0, 1, m)] * (k - i), 101)
                    for m in range(-2, k) for i in range(threshold, k + 1)]
            assert rank(cols, 101) == len(monomials) - comb(threshold + 1, 2)
            checks += 1
        for p in (7, 11, 13):
            for j in range(k + 1):
                # Explicit test of minimal equal-trace lifts with dual similarities,
                # in squared lengths, avoiding irrational square roots.
                branch_scales = [p ** (k + j)] + [p ** (k - j)] * p
                gamma = p ** (k - j) * (p ** (2 * j) + p)
                assert sum(branch_scales) == gamma
                # Fractional portion of target delivered by each branch.
                portions = [Fraction(scale, gamma) for scale in branch_scales]
                assert sum(portions) == 1
                assert p * sum(x * x / a for x, a in zip(portions, branch_scales)) == Fraction(p, gamma)
                checks += 3
    return checks


def points():
    checks = 0
    for c in range(2, 161):
        for a in range(1, c // 2 + 1):
            b = c - a
            if gcd(a, b) != 1:
                continue
            d = 8 * a * b * c * (8192 if c < 33 else 1)
            assert c * d >= 250000
            checks += 1
            for multiplier in (1, 32):
                A = 1 + multiplier * c * d
                delta = (A ** 2 - (c * d) ** 2) * (A ** 2 - a * c * d ** 2)
                X = Fraction(A ** 2, d ** 2)
                assert Fraction(A ** 2 * delta, d ** 6) == X * (X - c ** 2) * (X - a * c)
                assert (delta - A ** 4) % d ** 2 == 0
                assert gcd(delta, d) == 1 and delta % 8 == 1
                assert X / c ** 2 > multiplier ** 2
                assert (X / c ** 2).numerator == A ** 2
                checks += 5
    return checks


if __name__ == '__main__':
    h, p = hodge_tests(), points()
    print(f'{h} coefficient and metric checks; {p} rational-point and congruence checks; {h+p} total.')
