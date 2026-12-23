#!/usr/bin/env python3
"""Exact coefficient replay for the pairwise AP27B crossed-aperture square.

Requires Python 3 and SymPy. This verifier checks rational score-rank and
coefficient-price identities, and the crossed-clock probability ledger. It
does not replace the analytical proofs about the physical cuts, joint
Fréchet derivatives, raw graph maps, or the actual supporting windows.
"""

from fractions import Fraction as F
from itertools import combinations, product

from sympy import Matrix


PRIMES = (2, 3, 7)
RIGHT_NAMES = ("1+", "1-", "2+", "2-", "3+", "3-")
Q = (2, 7, 7, 2, 2, 7)
B = (
    (1, 2, 0), (1, 0, 0),
    (1, 1, 1), (0, 1, 0),
    (1, 0, 3), (0, 0, 1),
)
RIGHT_TRIPLES = ((0, 2, 4), (1, 2, 4), (1, 3, 4), (1, 3, 5))
RIGHT_APERTURE_MASSES = (F(2, 3), F(3, 4), F(5, 6))
RIGHT_NAME_RANKS = tuple(
    t for a in RIGHT_APERTURE_MASSES for t in (a, 1 - a)
)
ra, rb, rc = RIGHT_APERTURE_MASSES
THETA_R = (ra, rb - ra, rc - rb, 1 - rc)
LAMBDA_R = (1 - (rc - ra), rb - ra, rc - rb, 1 - (rc - ra))

A_LOW = (F(408, 480), F(404, 480), F(400, 480))
A_HIGH = (F(408, 480), F(406, 480), F(400, 480))
V_BASE = (F(3200, 4800),) * 3
V_MOVED = tuple(F(3200 + d, 4800) for d in (7, -2, -5))
CORNER = {
    ("A_low", "V_base"): (A_LOW, V_BASE),
    ("A_low", "V_moved"): (A_LOW, V_MOVED),
    ("A_high", "V_base"): (A_HIGH, V_BASE),
    ("A_high", "V_moved"): (A_HIGH, V_MOVED),
}
CROSSED_DIAGONAL = (("A_high", "V_base"), ("A_low", "V_moved"))

GRID = sorted(set(A_LOW + A_HIGH + V_BASE + V_MOVED))
THETA_L = [GRID[0]] + [y - x for x, y in zip(GRID, GRID[1:])] + [
    1 - GRID[-1]
]
LAMBDA_L = THETA_L[:]
LAMBDA_L[0] = LAMBDA_L[-1] = GRID[0] + 1 - GRID[-1]
BOOST = F(1, 60)
CORNER_BASE = LAMBDA_R[0] * LAMBDA_L[0]
CORNER_BOOSTED = CORNER_BASE + BOOST

assert len(THETA_L) == 9
assert sum(THETA_L) == 1
assert LAMBDA_L[0] == F(261, 320)
assert CORNER_BASE == F(1305, 1920)
assert CORNER_BOOSTED == F(1337, 1920)
assert CORNER_BOOSTED / CORNER_BASE == F(1337, 1305)
assert THETA_R[0] * THETA_L[0] == F(71, 160)

# Rational comparisons used for the analytic inverse-normal derivative bounds
# (the common factor sigma*sqrt(2*pi) cancels from the gap comparisons).
assert F(1, 2) + F(23, 48) / F(13, 5) > max(V_MOVED + V_BASE)
assert F(1, 2) + F(114, 125) / F(13, 5) > max(A_LOW + A_HIGH)
min_upper_pair_gap = min(a[i] - a[i + 1] for a in (A_LOW, A_HIGH) for i in (0, 1))
max_central_pair_gap = max(
    abs(v[i] - v[j]) for v in (V_BASE, V_MOVED) for i, j in combinations(range(3), 2)
)
assert max_central_pair_gap * F(8, 7) == F(1, 350) < min_upper_pair_gap
assert (
    2 * (max(A_HIGH) - min(A_HIGH)) * F(17, 8)
    == F(17, 240)
    < F(9, 10) * min(THETA_R[1:3])
)

ORIGINAL = tuple(product(range(6), range(4)))


def left_vectors(r):
    return ((1, 0), (0, 1), (1, 1), (1, Q[r]))


COLUMN = {
    (r, i): Matrix([v * w for v in B[r] for w in left_vectors(r)[i]])
    for r, i in ORIGINAL
}
PRICE = {(r, i): F(2 + r * r + i * r + i, 1 + (r + i) % 3) for r, i in ORIGINAL}
assert PRICE[0, 0] * PRICE[1, 1] != PRICE[0, 1] * PRICE[1, 0]


def gram(ids):
    out = Matrix.zeros(6)
    for k in ids:
        out += PRICE[k] * COLUMN[k] * COLUMN[k].T
    return out


GINHERITED = gram(ORIGINAL)
RIGHT_DETERMINANTS = tuple(
    int(Matrix.hstack(*(Matrix(B[r]) for r in band)).det()) for band in RIGHT_TRIPLES
)
assert RIGHT_DETERMINANTS == (-1, 3, 3, 1)


def left_pair(r, band, upper, central):
    if band == 0:
        return (0, 3)
    if band == len(THETA_L) - 1:
        return (1, 2)
    if GRID[band] <= central[r // 2]:
        return (0, 3)
    if GRID[band] <= upper[r // 2]:
        return (0, 2)
    return (1, 2)


def vp(n, p):
    n = abs(n)
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def verify_corner(upper, central):
    cap = {k: F(0) for k in ORIGINAL}
    marg = cap.copy()
    dominated = Matrix.zeros(6)
    rates = [F(0) for _ in PRIMES]
    sectors = 0
    for rb, lb in product(range(4), range(len(THETA_L))):
        names = RIGHT_TRIPLES[rb]
        ids = tuple((r, i) for r in names for i in left_pair(r, lb, upper, central))
        rank = THETA_R[rb] * THETA_L[lb]
        capacity = LAMBDA_R[rb] * LAMBDA_L[lb]
        if (rb, lb) == (0, 0):
            capacity += BOOST
        det = int(Matrix.hstack(*(COLUMN[k] for k in ids)).det())
        expected = RIGHT_DETERMINANTS[rb] ** 2
        for r in names:
            i, j = left_pair(r, lb, upper, central)
            u, v = left_vectors(r)[i], left_vectors(r)[j]
            expected *= u[0] * v[1] - u[1] * v[0]
        assert det == expected != 0
        for k in ids:
            cap[k] += capacity
            marg[k] += rank
        for i, p in enumerate(PRIMES):
            rates[i] += rank * vp(det, p)
        dominated += capacity * gram(ids)
        sectors += 1

    assert all(v <= 1 for v in cap.values())
    assert cap[4, 0] == 1  # original (3+, left label 1), tight
    for r, i in ORIGINAL:
        A, V = upper[r // 2], central[r // 2]
        assert marg[r, i] == RIGHT_NAME_RANKS[r] * (A, 1 - A, 1 - V, V)[i]
    diff = GINHERITED - dominated
    identity = Matrix.zeros(6)
    for k in ORIGINAL:
        identity += (1 - cap[k]) * PRICE[k] * COLUMN[k] * COLUMN[k].T
    assert diff == identity
    checks = 0
    for n in range(1, 7):
        for ids in combinations(range(6), n):
            assert diff.extract(ids, ids).det() >= 0
            checks += 1
    assert tuple(rates) == (F(7, 6), F(1, 3), F(5, 6))
    return sectors, len(cap), len(marg), checks, rates


def crossed_sign_masses(p):
    # Strict tensor clocks use the diagonal in the stated orientation.
    # The upper switch exchanges the same rank between two axes.
    # The central switch adds (+/-) a paid strip of its signed mass.
    (a_s, v_s), (a_t, v_t) = (CORNER[key] for key in CROSSED_DIAGONAL)
    plus = minus = F(0)
    for r, weight in enumerate(RIGHT_NAME_RANKS):
        if Q[r] != p:
            continue
        j = r // 2
        assert Q[r] in (2, 7)
        exchange = weight * abs(a_s[j] - a_t[j]) / 6
        central = weight * (v_s[j] - v_t[j]) / 6
        plus += exchange + max(F(0), central)
        minus += exchange + max(F(0), -central)
    return plus, minus


if __name__ == "__main__":
    print("Signed right determinants:", RIGHT_DETERMINANTS)
    nsector = ncap = nmarg = nminor = 0
    for (a, v), (upper, central) in CORNER.items():
        sectors, caps, marginals, minors, rates = verify_corner(upper, central)
        nsector += sectors
        ncap += caps
        nmarg += marginals
        nminor += minors
        print(f"{a}, {v}: rates at 2,3,7 = " + ", ".join(map(str, rates)))
    assert (nsector, ncap, nmarg, nminor) == (144, 96, 96, 252)
    print(
        f"Exact checks: {nsector} signed sectors, {ncap} capacities, "
        f"{nmarg} marginals, {nminor} priced Gram principal minors"
    )
    print(f"Common upper-corner capacity: {CORNER_BOOSTED} (ratio {CORNER_BOOSTED / CORNER_BASE})")
    print("Named diagonal: (A_high,V_base) minus (A_low,V_moved)")
    for p, expected in ((2, F(29, 86400)), (3, F(0)), (7, F(13, 21600))):
        plus, minus = crossed_sign_masses(p)
        assert plus == minus == expected
        print(f"p={p}: signed clock masses +1={plus}, -1={minus}")
