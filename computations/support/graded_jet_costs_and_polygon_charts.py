#!/usr/bin/env python3
"""Exact finite checks for AP-007.34x8j38. Run with ordinary Python 3.

The linear algebra and polynomial routines are adapted from the j33 checker.
The test flags can have arbitrary lower block triangular changes of dual
basis, hence their steps need not split over the original coordinate blocks.
These arithmetic examples do not test any passage to a metric limit.
"""

from fractions import Fraction
from itertools import permutations, product
from math import comb, gcd, lcm, prod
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



def steps(y, t):
    return kernel([row for row, u in y if u < t], len(y))


def joint_flags(rng, blocks):
    """Build x, y, x+y, gr y, and verify the two chains in the adapted basis."""
    d = sum(map(len, blocks))
    x, y, changed, gy = [], [], [], []
    for b, block in enumerate(blocks):
        j = b - 1
        for i, row in zip(block, random_basis(rng, d, block)):
            v = tuple(rng.randint(-3, 3) if k < min(block) else row[k]
                      for k in range(d))
            u = rng.randint(-2, 2)
            x.append((basis(d, i), j))
            y.append((v, u))
            changed.append((v, j+u))
            gy.append((row, u))
    old_dual = [(v, j) for (_, j), (v, _) in zip(x, y)]
    assert len(span([v for v, _ in old_dual])) == d
    for _, j in x:
        assert intersection(steps(x, j), old_dual, j) == len(steps(old_dual, j))
    unsplit = False
    for _, t in y:
        sub = steps(y, t)
        # Descending U_b are coordinate tails. Kill the lower indices first.
        graded_sub = graded(sub, blocks[::-1])
        assert intersection(graded_sub, gy, t) == len(steps(gy, t)) == len(sub)
        unsplit |= intersection(sub, gy, t) < len(sub)
    return x, y, changed, gy, unsplit


def quotient_tests():
    rng = Random(380128)
    total = strict = nonsplit = orders = 0
    for blocks in [((0,), (1,)), ((0, 1), (2,)), ((0,), (1,), (2,)),
                   ((0, 1), (2, 3)), ((0,), (1, 2), (3,))]:
        d = sum(map(len, blocks))
        for _ in range(20):
            x, y, changed, gy, differs = joint_flags(rng, blocks)
            nonsplit += differs
            flags = {0: x}
            for p in (1, -1, None):
                flags[p] = [(row, rng.randint(-1, 1))
                            for row in random_basis(rng, d, range(d))]
            R = sum(map(bound, flags.values()))
            M = R + bound(y) + 1
            jets = {k: symbol(flags, k) for k in range(-R-1, R+1)}
            new = {t: sections({**flags, 0: changed}, t)
                   for t in range(-M, M+1)}
            for order in permutations(blocks):
                S = {k: graded(jets[k], order) for k in jets}
                assert len(S[-R-1]) == d and not S[R]
                for k, s in S.items():
                    assert len(s) == sections(flags, k)-sections(flags, k+1)
                    if k > -R-1:
                        assert len(span(s+S[k-1])) == len(S[k-1])
                for t in new:
                    upper = sum(intersection(S[max(k, -R-1)], gy, t-k)
                                for k in range(t-bound(y), R))
                    assert new[t] <= upper
                    strict += new[t] < upper
                    total += 1
                orders += 1
    assert min(strict, nonsplit) > 0
    one = [((1, 0), 0), ((0, 1), 1)]
    flags = {0: one, None: [((1, 0), 1), ((0, 1), 0)],
             1: [((1, -1), 0), ((1, 0), 1)]}
    ((u, v),) = symbol(flags, 1)
    assert u == v != 0
    print(f"{nonsplit} nonsplit flags, {orders} orders, {total} comparisons, "
          f"{strict} strict inequalities and the diagonal example")


def power_series(d, power, n):
    """Coefficients of ((1+z)/(1-z))^(power/d) by its differential equation."""
    a = [Fraction(1)]
    for k in range(n-1):
        a.append((Fraction(2*power, d)*a[k]+max(k-1, 0)*a[k-1])/(k+1))
    return a


def polygons():
    # c^l times this rational factor is integral. First check the
    # exponents separately, including the first four odd prime factors.
    factors = 0
    for d in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 21, 30]:
        primes = [p for p in (3, 5, 7, 11) if d % p == 0]
        for j in range(2*d):
            for k, u in enumerate(power_series(d, j, 100)):
                budget = d**k*prod(p**(k//(p-1)) for p in primes)
                assert budget % u.denominator == 0
                assert abs(u) <= 4*(k+1)
                factors += 1
    print(f"{factors} coefficient checks on regular polygons")
    units = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    count = indices = 0
    for m in range(1, 7):
        n = 4*m
        f = [power_series(2, j, n) for j in range(4)]
        low = []
        for eta, k in product(range(4), range(n)):
            first, second = [], []
            for eps, j in product(range(4), range(m)):
                # (P/ell_eps)(eta,tau) = eta^-1 sum((eps/eta)*tau)^s.
                t = k-m+1+j
                z = t-(2*j if (eps-eta) % 2 else 0)
                a, b = 0, 0
                if z >= 0:
                    for s in range(4):
                        x, y = units[((eps-eta)*s-eta) % 4]
                        a += x*f[s][z]*2**t
                        b += y*f[s][z]*2**t
                    assert abs(a)+abs(b) <= 16*n*2**t
                assert a == int(a) and b == int(b)
                a, b = int(a), int(b)
                if t == 0:
                    assert (a, b) == tuple(4*x if eps == eta else 0
                                           for x in units[-eta])
                first.extend([a, -b])
                second.extend([b, a])
                count += 4
            if k < m:
                low.extend((tuple(first), tuple(second)))
        assert len(span(low)) == 2*n
    # The leading map at vertex eta multiplies by 4/eta after restriction
    # of scalars. At the ambient cap count the actual images of both rows.
    for eta, p, depth in product(range(4), [2, 3, 5, 7], range(1, 4)):
        h = p**depth
        a, b = (4*v for v in units[-eta])
        image = {((a*x-b*y) % h, (a*y+b*x) % h)
                 for x, y in product(range(h), repeat=2)}
        assert len(image)*p**(2*min(depth, 2 if p == 2 else 0)) == h*h
        indices += 1
    print(f"{count} harmonic matrix entries, {indices} ambient image indices")


def prefix_tests():
    checked = 0
    for sizes in [(1, 2), (1, 1, 2), (1, 3, 2), (2, 4), (3, 6), (1, 4, 1)]:
        base = lcm(*sizes)
        for size in sizes:
            # Work conditionally on the observation.
            for k in range(1, 5):
                power = base**k
                freq = [0]*power
                for t in range(size*power):
                    word = t//size
                    freq[word] += 1
                    assert word//base == (t//base)//size
                    assert (size*word)//base == t//base
                    checked += 1
                assert freq == [size]*power
    print(f"{checked} words for the uniform prefixes and exact recovery")


if __name__ == "__main__":
    assert __debug__
    quotient_tests()
    polygons()
    prefix_tests()
