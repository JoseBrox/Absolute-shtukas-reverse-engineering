#!/usr/bin/env python3
"""Exact finite checks for AP-007.34x8j33. Standard Python, assertions on.

All subspaces in the section tests are over the rationals. A flag is given
by independent covectors with heights. Its step at t kills the covectors
whose heights are less than t. The pole rows are computed separately.
"""

from fractions import Fraction
from itertools import permutations
from math import comb, gcd, prod
from random import Random


def basis(n, j):
    return tuple(int(k == j) for k in range(n))


def normalize(v):
    g = gcd(*v)
    return tuple(t // g for t in v) if g > 1 else tuple(v)


def eliminate(row, pivot, j):
    if row[j] == 0:
        return row
    a, b = pivot[j], row[j]
    return normalize([a * x - b * y for x, y in zip(row, pivot)])


def reduce_rows(rows):
    pivots = {}
    for row in rows:
        while any(row):
            j = next(i for i, t in enumerate(row) if t)
            if j not in pivots:
                pivots[j] = row
                break
            row = eliminate(row, pivots[j], j)
    for j in sorted(pivots, reverse=True):
        for i in pivots:
            if i < j:
                pivots[i] = eliminate(pivots[i], pivots[j], j)
    return pivots


def span(rows):
    return tuple(reduce_rows(rows).values())


def kernel(rows, width):
    """Integer vectors spanning the rational kernel."""
    pivots = reduce_rows(rows)
    out = []
    for k in range(width):
        if k not in pivots:
            v = basis(width, k)
            for i, row in pivots.items():
                a = sum(x*y for x, y in zip(row, v))
                if a:
                    w = [row[i] * x for x in v]
                    w[i] -= a
                    v = normalize(w)
            out.append(v)
    return tuple(out)


def form(flag, coefs):
    """Combine the dual basis with a column of coefficients."""
    return [sum(x*y for x, y in zip(row, coefs)) for row, _ in flag]


def jet(point, k, size):
    if point is None:  # reciprocal chart at infinity
        return basis(size, size - k - 1)
    return tuple(comb(i, k)*point**(i-k) if i >= k else 0
                 for i in range(size))


def bound(flag):
    return max(abs(t) for _, t in flag)


def sections(flags, l, full=False):
    """After removing forced factors the degree is sum(R_i)-l-1."""
    d = len(flags[0])
    size = sum(map(bound, flags.values())) - l
    if size <= 0:
        return () if full else 0
    rows = []
    for point, flag in flags.items():
        for u, t in flag:
            for k in range(min(size, bound(flag) - t)):
                # Variables in increasing order of degree, then coordinate.
                rows.append(tuple(a*b for a in jet(point, k, size) for b in u))
    if full:
        return kernel(rows, d*size)
    return d*size - len(reduce_rows(rows))


def symbol(flags, l):
    # At zero the old flag is diagonal. Other forced factors multiply
    # every first permitted coefficient by the same nonzero scalar.
    z = flags[0]
    d = len(z)
    cols = [d*(bound(z)-t)+i for i, (_, t) in enumerate(z)]
    return span(tuple(v[k] if k < len(v) else 0 for k in cols)
                for v in sections(flags, l, True))


def graded(P, blocks):
    """Kill one component, retaining its current image before deletion."""
    G = []
    for block in reversed(blocks):
        v = tuple(tuple(a if j in block else 0 for j, a in enumerate(row))
                  for row in P)
        G.extend(span(v))
        ker = kernel(zip(*v), len(P))
        P = tuple(tuple(sum(a*b for a, b in zip(x, col)) for col in zip(*P))
                  for x in ker)
    assert not P
    return tuple(G)


def intersection(P, y, t):
    matrix = [form(y, row) for row in P]
    constraints = [col for col, (_, u) in zip(zip(*matrix), y) if u < t]
    return len(P) - len(reduce_rows(constraints))


def random_basis(rng, dim, subset):
    mat = [basis(dim, i) for i in subset]
    if len(subset) >= 2:
        for _ in range(3*len(subset)):
            i, j = rng.sample(range(len(subset)), 2)
            a = rng.choice((-2, -1, 1, 2))
            mat[i] = tuple(x+a*y for x, y in zip(mat[i], mat[j]))
    return mat


def section_tests():
    rng = Random(330107)
    tests, symbols, tails, strict, lost = 0, 0, 0, 0, 0
    for blocks0 in [((0,), (1,)), ((0, 1), (2,)),
                    ((0,), (1,), (2,)), ((0, 1), (2, 3))]:
        d = sum(map(len, blocks0))
        for trial in range(24):
            jumps = [rng.randint(-1, 1) for _ in blocks0]
            x = [(basis(d, i), jumps[b]) for b, block in enumerate(blocks0)
                 for i in block]
            flags = {0: x}
            for p in (1, -1, None):
                flags[p] = [(row, rng.randint(-1, 1))
                            for row in random_basis(rng, d, range(d))]
            R = sum(map(bound, flags.values()))
            start = -R-1
            P = {l: symbol(flags, l) for l in range(start, R+1)}
            assert len(P[start]) == d and not P[R]
            for l in range(start, R+1):
                assert len(P[l]) == sections(flags, l)-sections(flags, l+1)
                if l > start:
                    assert len(span(P[l]+P[l-1])) == len(P[l-1])
                symbols += 1
            y, new_x = [], []
            for b, block in enumerate(blocks0):
                for row in random_basis(rng, d, block):
                    t = rng.randint(-2, 2)
                    y.append((row, t))
                    new_x.append((row, jumps[b]+t))
            enlarged = {**flags, 0: new_x}
            M = R + bound(y) + 1
            new = {l: sections(enlarged, l) for l in range(-M, M+1)}
            mean = sum(t for f in enlarged.values() for _, t in f)
            assert new[-M] == M*d + mean and new[M] == 0
            for blocks in permutations(blocks0):
                G = {k: graded(P[k], blocks) for k in P}
                for k in P:
                    assert len(G[k]) == len(P[k])
                    if k > start:
                        assert len(span(G[k]+G[k-1])) == len(G[k-1])
                slack = 0
                for l in range(-M, M+1):
                    ran = range(l-bound(y), R)
                    a = sum(intersection(P[max(k, start)], y, l-k) for k in ran)
                    b = sum(intersection(G[max(k, start)], y, l-k) for k in ran)
                    assert new[l] <= a <= b
                    strict += new[l] < a
                    lost += a < b
                    slack += b - new[l]
                    tails += 1
                # Independently compute twice the joint energy by the
                # restriction of the symbol steps to the steps of y.
                second = 0
                for s in range(-R, R+1):
                    for t in range(-bound(y), bound(y)+1):
                        def rank_above(k):
                            return (intersection(G[k], y, t)
                                    - intersection(G[k], y, t+1))
                        joint = rank_above(s-1) - rank_above(s)
                        assert joint >= 0
                        second += joint * (s+t)**2
                actual = 2*sum(new.values()) - M*(M+1)*d - (2*M+1)*mean
                assert second-actual == 2*slack
                tests += 1
    assert min(strict, lost) > 0
    print(f"{symbols} symbols, {tests} orders, {tails} threshold comparisons")
    print(f"strict rank bounds {strict}, strict increases on grading {lost}")


def mul(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def polynomial(factors):
    out = [1]
    for f in factors:
        out = mul(out, f)
    return out


def divide(num, den, n):
    """Truncated power series of num/den."""
    out = []
    for k in range(n):
        prev = sum(den[j]*out[k-j] for j in range(1, min(k+1, len(den))))
        out.append(Fraction((num[k] if k < len(num) else 0) - prev, den[0]))
    return out


def coordinates(i, w):
    X, Y = ((1, 0), (0, 1)) if w is None else ((w, 1), (1, 0))
    return (Y, X) if i is None else (tuple(x-i*y for x, y in zip(X, Y)), Y)


def row_tests():
    checked = 0
    for marks in [(0, None), (0, 2, None), (0, 1, -1, 2, None), (-3, 5, 6)]:
        gamma = {i: prod(abs(coordinates(i, w)[0][0]) for w in marks if w != i)
                 for i in marks}
        gamma[marks[0]] *= 28
        for c in (1, 2, 4, 7):
            n = len(marks)*c
            for w in marks:
                ell = {i: coordinates(i, w)[0] for i in marks}
                comp = {i: coordinates(i, w)[1] for i in marks}
                den = polynomial([ell[k] for k in marks if k != w]*c)
                for i in marks:
                    for j in range(c):
                        parts = ([ell[k] for k in marks if k != i]*c
                                 + [ell[i]]*(c-1-j)
                                 + [tuple(gamma[i]*x for x in comp[i])]*j)
                        series = divide(polynomial(parts), den, n)
                        for k in range(n):
                            if k < c:
                                a = series[k]/gamma[w]**(c-1-k)
                                b = int(w == i and k == c-1-j)
                            else:
                                l = k-c
                                a = series[k]*gamma[w]**(l+1)
                                b = 0
                                if i != w:
                                    A, B = ell[i]
                                    D, E = comp[i]
                                    # Binomial expansion of the integral row.
                                    for r in range(min(l, j)+1):
                                        b += ((gamma[w]//A)*(gamma[i]//A)**j
                                              * comb(j, r)*D**(j-r)
                                              * (E*gamma[w])**r
                                              * comb(j+l-r, l-r)
                                              * (-B*gamma[w]//A)**(l-r))
                            assert a.denominator == 1 and a == b
                            checked += 1
    print(f"{checked} entries of the integral triangular rows")


def index_tests():
    checks = 0
    for s in range(-40, 41):
        for p, a in ((2, 2), (7, 1)):
            for depth in (1, 2, 3, 9, 15, 80, 120):
                loss = 0
                powers = range(1, s+1) if s >= 0 else range(-s)
                for j in powers:
                    # Orders of the actual images of multiplication by 28^j.
                    size = p**depth // gcd(28**j, p**depth)
                    assert size == p**max(0, depth-a*j)
                    loss += min(depth, a*j)
                    checks += 1
                if depth >= 80:
                    assert 2*loss == a*s*(s+1)
    print(f"{checks} raw index comparisons at 2 and 7")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    section_tests()
    row_tests()
    index_tests()
