#!/usr/bin/env python3
"""Finite checks for the tensor product law after relaxation, AP-007.34x8j41.

Python 3.10+ and the standard library. Run with assertions enabled.
All ranks, local log weights, heights and masses below are exact.
These are finite examples. They do not simulate the arithmetic ultraproduct.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random


def add(x, y, factor=1):
    """Sparse rational vector x + factor*y."""
    z = x.copy()
    for i, t in y.items():
        z[i] = z.get(i, 0) + factor*t
        if not z[i]:
            del z[i]
    return z


def scale(x, a):
    return {i: a*v for i, v in x.items()} if a else {}


def reduce_row(x, basis, order):
    """Return remainder and coordinates in the part already reduced."""
    coords = {}
    while x:
        i = min(x, key=order)
        if i not in basis:
            break
        coords[i] = x[i]
        x = add(x, basis[i], -x[i])
    return x, coords


def insert(x, basis, order=lambda i: i):
    x, _ = reduce_row(x, basis, order)
    if not x:
        return False
    i = min(x, key=order)
    basis[i] = scale(x, Q(1, x[i]))
    return True


def rank(rows):
    basis = {}
    for row in rows:
        insert({i: Q(v) for i, v in enumerate(row) if v}, basis)
    return len(basis)


def cross_matrix(a, b, c):
    return [[0, -c, b], [c, 0, -a], [-b, a, 0]]


def check_repetitions():
    # The same three outputs are used at every multiplicity.
    count = 0
    for v in product(range(-4, 5), repeat=3):
        assert rank(cross_matrix(*v)) == (2 if any(v) else 0)
        count += 1
    I = [[1, 0], [0, 1]]
    A = [[0, 1], [0, 0]]
    B = [[0, 0], [1, 0]]
    for C, D, expected in [(A, B, 6), (A, A, 4), (I, B, 4)]:
        matrix = []
        for i in range(3):
            for j in range(2):
                matrix.append([
                    cross_matrix(I[j][l], C[j][l], D[j][l])[i][k]
                    for k in range(3) for l in range(2)
                ])
        assert rank(matrix) == expected
        count += 1
    return count


# Polynomials in two variables, over Q, as exponent pair -> coefficient.
ONE = {(0, 0): Q(1)}


def mul(x, y):
    z = {}
    for (i, j), a in x.items():
        for (k, l), b in y.items():
            pos = i+k, j+l
            z[pos] = z.get(pos, 0) + a*b
    return {e: v for e, v in z.items() if v}


def determinant(rows):
    if not rows:
        return ONE
    result = {}
    for j, p in enumerate(rows[0]):
        if p:
            minors = [row[:j] + row[j+1:] for row in rows[1:]]
            result = add(result, mul(p, determinant(minors)), (-1)**j)
    return result


def weight(e, place):
    return -sum(a*b for a, b in zip(e, place))


def order_at(place):
    # Equal weights allow independent residues, with a tie broken for elimination.
    return lambda e: (-weight(e, place), e)


def next_space(space, C, place):
    """Span of the old basis and its products by the actual entries of C."""
    out = space.copy()
    for row in C:
        for p in row:
            for x in space.values():
                insert(mul(x, p), out, order_at(place))
    return out


def evaluate_minors(C, place):
    """Affine functions of s for the log norms of minors of [I | <s>C]."""
    m = len(C[0])
    rows = [[ONE if i == j else {} for j in range(m)] for i in range(m)] + C
    lines = []
    for subset in combinations(range(len(rows)), m):
        det = determinant([rows[i] for i in subset])
        if det:
            lines.append((sum(i >= m for i in subset),
                          max(weight(e, place) for e in det)))
    return lines


def formal_rows(C, V, W, place):
    """Weighted rows before and after the multiplication in the proof."""
    r = len(C[0])
    base = [(weight(e, place), {(j, e): Q(1)}) for j in range(r) for e in V]
    outputs = []
    for row in C:
        blocks = {e: {} for e in W}
        for j, p in enumerate(row):
            for e, x in V.items():
                target = mul(p, x)
                rem, coords = reduce_row(target, W, order_at(place))
                assert not rem
                rebuilt = {}
                for k, a in coords.items():
                    assert weight(k, place) <= weight(e, place)
                    blocks[k][j, e] = a
                    rebuilt = add(rebuilt, W[k], a)
                assert rebuilt == target
        outputs.extend((weight(k, place), v) for k, v in blocks.items() if v)
    return base, outputs


def weighted_increment(base, outputs, s):
    rows = base + [(score+s, v) for score, v in outputs]
    pivots = {}
    total = 0
    for score, row in sorted(rows, key=lambda a: -a[0]):
        if insert(row, pivots):
            total += score
        if len(pivots) == len(base):
            break
    assert len(pivots) == len(base)
    return total - sum(score for score, _ in base)


def polynomial(rng):
    x = {}
    for _ in range(3):
        e = rng.randrange(3), rng.randrange(3)
        x = add(x, {e: Q(rng.randrange(-2, 3))})
    return x


def restrict(C, d, rng):
    """Restrict to a rank d graph over the first d columns."""
    ans = [row[:d] for row in C]
    for k in range(d, len(C[0])):
        for j in range(d):
            a = rng.randrange(-2, 3)
            for i, row in enumerate(C):
                ans[i][j] = add(ans[i][j], row[k], a)
    return ans


def check_formal():
    rng = Random(410702)
    count = lower = upper = 0
    for place in [(1, 0), (0, 1), (1, 1), (2, 3)]:
        for i in range(12):
            a, b, c = (polynomial(rng) for _ in range(3))
            C = [[a, add(a, b), c],
                 [mul(a, b), add(mul(a, b), b), mul(a, c)]]
            if i % 4 == 0:
                C[1] = [mul(b, x) for x in C[0]]
            if i % 4 == 1:
                C[1] = [add(mul(b, x), {(2, 2): Q(1)}) for x in C[0]]
            restricted = restrict(C, 1+i % 3, rng)
            lines = evaluate_minors(restricted, place)
            V = {(0, 0): ONE}
            for _ in range(3):
                W = next_space(V, C, place)
                base, outputs = formal_rows(restricted, V, W, place)
                for s in (0, 1, 3, 5, 11, 23):
                    actual = max(m*s + t for m, t in lines)
                    QY = weighted_increment(base, outputs, s)
                    assert len(V)*actual <= QY <= len(W)*actual
                    lower += QY < len(W)*actual
                    upper += QY > len(V)*actual
                    count += 1
                V = W
    assert lower and upper
    return count, lower, upper


def rem_poly(x, y):
    """Univariate division remainder, over Q."""
    while x and max(x) >= max(y):
        a = max(x) - max(y)
        c = x[max(x)] / y[max(y)]
        x = add(x, {i+a: v for i, v in y.items()}, -c)
    return x


def list_height(xs):
    """Projective height on Q(t), including infinity."""
    common = {}
    deg = -1
    for p in xs:
        if p:
            deg = max(deg, max(p))
            while p:
                common, p = p, rem_poly(common, p)
    assert common
    return deg - max(common)


def check_projection():
    tests = sharp = 0
    rng = Random(107021)
    for n in range(1, 13):
        one, x = {0: Q(1)}, {n: Q(1)}
        # A,B independent. At q=1 and q=-1 the projected line is constant.
        A, B = [x, one], [one, x]
        for j in range(6):
            R = []
            for _ in range(j):
                z = {i: Q(rng.randrange(-3, 4)) for i in range(n+1)}
                R.append({i: v for i, v in z.items() if v})
            H = list_height(A + B + R)
            losses = []
            for q in range(-9, 10):
                Hq = list_height([add(p, u, Q(q)) for p, u in zip(A, B)] + R)
                assert Hq <= H
                losses.append(H-Hq)
                tests += 1
            assert sum(losses) <= 2*H
            if j == 0:
                assert sum(losses) == 2*H == 2*n
                sharp += 1
    return tests, sharp


def check_binomial():
    tests = 0
    for u in (Q(0), Q(1, 7), Q(2, 5), Q(1, 2), Q(3, 4), Q(1)):
        f = Q(13, 11) if 0 < u < 1 else Q(0)
        costs, masses = {}, {0: Q(1)}
        for n in range(1, 18):
            tail, price = {0: Q(1)}, {}
            for j in range(1, n+1):
                prev = masses.get(j, 0)
                change = masses[j-1] - prev
                tail[j] = (1-u)*prev + u*masses[j-1]
                price[j] = (1-u)*costs.get(j, 0) + u*costs.get(j-1, 0) + change*f
                assert tail[j] == sum(comb(n, k)*u**k*(1-u)**(n-k)
                                      for k in range(j, n+1))
                assert price[j] == n*f*comb(n-1, j-1)*u**(j-1)*(1-u)**(n-j)
                tests += 1
            assert sum(price.values()) == n*f
            assert sum(tail.values()) - 1 == n*u
            costs, masses = price, tail
    return tests


def det_int(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    sign, pivot = 1, 1
    for j in range(n):
        pos = next((i for i in range(j, n) if a[i][j]), None)
        if pos is None:
            return 0
        if pos != j:
            sign = -sign
            a[pos], a[j] = a[j], a[pos]
        for k in range(j+1, n):
            for l in range(j+1, n):
                val = a[k][l]*a[j][j] - a[k][j]*a[j][l]
                assert val % pivot == 0
                a[k][l] = val // pivot
        pivot = a[j][j]
    return sign*pivot


def squared_covolume(rows):
    """Primitive lattice in the usual Euclidean norm. Also return the index."""
    from math import gcd
    if not rows:
        return Q(1), 1
    n, d = len(rows), len(rows[0])
    index = 0
    for cols in combinations(range(d), n):
        value = det_int([[x[j] for j in cols] for x in rows])
        index = gcd(index, value)
        if index == 1:
            break
    assert index
    gram = [[sum(a*b for a, b in zip(x, y)) for x in rows] for y in rows]
    return Q(det_int(gram), index**2), index


def check_grids():
    rng = Random(107141)
    count = nonprimitive = tied = 0
    for _ in range(32):
        frames, heights, costs = [], [], []
        for _ in range(2):
            while True:
                A = [[rng.randrange(-5, 6) for _ in range(3)] for _ in range(3)]
                if det_int(A):
                    break
            frames.append(A)
            heights.append(sorted([rng.randrange(-2, 4) for _ in A], reverse=True))
            costs.append([squared_covolume(A[:k])[0] for k in range(4)])
        X, Y = frames
        a, b = heights
        f, g = costs
        levels = sorted({h+j for h in a for j in b})
        assert f[0] == g[0] == f[-1] == g[-1] == 1
        threshold = {}
        for z in levels:
            rows = [[c*d for c in x for d in y]
                    for i, x in enumerate(X) for j, y in enumerate(Y)
                    if a[i]+b[j] >= z]
            actual, index = squared_covolume(rows)
            expected = Q(1)
            for h in a:
                expected *= g[sum(h+k >= z for k in b)]
            for k in b:
                expected *= f[sum(h+k >= z for h in a)]
            assert actual == expected
            threshold[z] = actual
            nonprimitive += index != 1
            tied += sum(h+k == z for h in a for k in b) > 1
            count += 1
        # The cost is left continuous. On (level, next] it has the value at next.
        integral = Q(1)
        for z, nxt in zip(levels, levels[1:]):
            integral *= threshold[nxt]**(nxt-z)
        rhs = Q(1)
        for c, p in zip(costs, heights):
            for i in range(1, 3):
                rhs *= c[i]**(3*(p[i-1]-p[i]))
        assert integral == rhs
    assert nonprimitive and tied
    return count, nonprimitive, tied


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that the checks are active.")
    print("Cross product ranks including two-copy tests:", check_repetitions())
    print("Formal multiplication (total, strict lower, strict upper):", check_formal())
    print("Projected heights (total, sharp families):", check_projection())
    print("Binomial mass and cost recursions:", check_binomial())
    print("Rational grids (total, index > 1, tied):", check_grids())
