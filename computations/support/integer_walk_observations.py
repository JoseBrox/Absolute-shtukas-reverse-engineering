"""Finite checks for AP-007.34x8j4, Exact observations on almost all integer walks.

Run with Python 3.11 or later, assertions enabled. All word counts, cumulants
and residue moment checks use integers or fractions. Only the displayed
logarithms and their comparisons use rounded arithmetic.
"""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from math import comb, prod


def steps3(n):
    """rows[k][k+j] counts words summing to j on the three symbols -1,0,1."""
    rows = [[1]]
    for _ in range(n):
        old = [0, 0] + rows[-1] + [0, 0]
        rows.append([a + b + c for a, b, c in zip(old, old[1:], old[2:])])
    assert sum(rows[-1]) == 3**n
    return rows


def cube_count(rows, x, y, z):
    """Count words with sums x for a, y for b, and z for a*b."""
    n = len(rows) - 1
    answer = 0
    for p in range(max(x, 0), (n + x) // 2 + 1):
        m = p - x
        h = n - p - m
        # The b-sums on the three groups a=1,-1,0 are t+z,t,y-2t-z.
        total = 0
        for t in range(-m, m + 1):
            u, v = t + z, y - 2 * t - z
            if abs(u) <= p and abs(v) <= h:
                total += rows[p][u + p] * rows[m][t + m] * rows[h][v + h]
        answer += comb(n, p) * comb(n - p, m) * total
    return answer


def check_counter():
    letters = [(a, b, a * b) for a, b in product((-1, 0, 1), repeat=2)]
    for n in range(1, 5):
        rows = steps3(n)
        direct = Counter(tuple(map(sum, zip(*w))) for w in product(letters, repeat=n))
        for point in product(range(-n, n + 1), repeat=3):
            assert direct[point] == cube_count(rows, *point)
    cov = [[Fraction(sum(z[i] * z[j] for z in letters), 9) for j in range(3)]
           for i in range(3)]
    assert cov == [[Fraction(2, 3), 0, 0], [0, Fraction(2, 3), 0],
                   [0, 0, Fraction(4, 9)]]
    trilinear = Fraction(sum(prod(z) for z in letters), 9)
    assert trilinear / prod(cov[i][i] for i in range(3)) == Fraction(9, 4)


def read_cube(T):
    rows = steps3(T * T)
    values = {}
    for sign in (-1, 1):
        counts = {p: cube_count(rows, p[0], p[1], sign * p[2])
                  for p in product((0, 1), repeat=3)}
        # A third forward difference of log counts is a log of one ratio.
        top = prod(x for p, x in counts.items() if sum(p) % 2)
        bottom = prod(x for p, x in counts.items() if not sum(p) % 2)
        assert top > 0 and bottom > 0
        values[sign] = Fraction(top, bottom)
    # These are finite sign checks at the listed lengths only.
    assert values[-1] < values[1]
    assert (values[1] > 1) == (T >= 8)
    assert values[-1] < 1
    with localcontext() as ctx:
        ctx.prec = 48
        a, b = [T**4 * (Decimal(f.numerator) / f.denominator).ln()
                for f in (values[1], values[-1])]
        print(f"{T:2}  {a: .8f}  {b: .8f}  {(a-b)/2: .8f}")
        return a, b


def check_letters():
    letters = (-1, 0, 0, 0, 0, 1)
    triples = [sum(w) for w in product(letters, repeat=3)]
    m2, m4, m6 = [Fraction(sum(x**j for x in triples), len(triples))
                  for j in (2, 4, 6)]
    assert (m2, m4) == (1, 3)
    assert m6 - 15 * m4 * m2 + 30 * m2**3 == Fraction(-2, 3)
    assert (15 - m6) / (15 - m4**2 / m2) == Fraction(1, 9)
    for n in range(1, 8):
        sums = Counter(map(sum, product((-1, 0, 0, 1), repeat=n)))
        moments = [[sum(c * x**j for x, c in sums.items() if x % 2 == b)
                    for j in range(3)] for b in (0, 1)]
        assert all(m[0] == 4**n // 2 for m in moments)
        assert (moments[0] == moments[1]) == (n >= 2)
        if n >= 2:
            assert moments[0][1:] == [0, n * 4**n // 4]


if __name__ == "__main__":
    check_counter()
    check_letters()
    print(" T   product     negative product   centered")
    for t in (2, 4, 8, 12, 16, 24):
        positive, negative = read_cube(t)
    assert abs(positive - Decimal("2.25")) < Decimal("0.03")
    assert abs(negative + Decimal("2.25")) < Decimal("0.03")
    print("Exact short-word, moment and residue checks passed.")
