#!/usr/bin/env python3
"""Exact finite checks for AP-007.34x8j18. Run with Python 3.10+.

The seven-point example uses F_2. The section matrices and tensor
minors use F_3. No floating point arithmetic or third-party package.
These checks illustrate particular cases of the proofs.
"""
from functools import lru_cache, reduce
from itertools import combinations, product
from math import comb, isqrt


# Polynomials are tuples of coefficients, beginning with the constant.
def poly(a, p=3):
    b = [v % p for v in a]
    while b and b[-1] == 0:
        b.pop()
    return tuple(b)


ZERO, ONE, T = (), (1,), (0, 1)


def add(a, b, p=3):
    out = list(a) + [0] * max(0, len(b) - len(a))
    for i, v in enumerate(b):
        out[i] += v
    return poly(out, p)


def scale(a, v, p=3):
    return poly((v * x for x in a), p)


def mul(a, b, p=3):
    if not a or not b:
        return ZERO
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return poly(out, p)


def power(a, n, p=3):
    return reduce(lambda u, v: mul(u, v, p), [a] * n, ONE)


def derivative(a, p):
    return poly((i * a[i] for i in range(1, len(a))), p)


def gcd(a, b, p):
    while b:
        while a and len(a) >= len(b):
            c = -a[-1] * pow(b[-1], -1, p)
            a = add(a, (0,) * (len(a) - len(b)) + scale(b, c, p), p)
        a, b = b, a
    return scale(a, pow(a[-1], -1, p), p)


def check_seven():
    # Elements are A(x)+B(x)y, with y^2 = y + x^5.
    def plus(u, v):
        return tuple(add(a, b, 2) for a, b in zip(u, v))

    def times(u, v):
        a, b = u
        c, d = v
        bd = mul(b, d, 2)
        return (add(mul(a, c, 2), mul(bd, power(T, 5), 2), 2),
                add(add(mul(a, d, 2), mul(b, c, 2), 2), bd, 2))

    def diff(u):
        a, b = u
        return (add(derivative(a, 2), mul(b, power(T, 4), 2), 2),
                derivative(b, 2))

    def pole(u):
        return max(2 * (len(a) - 1) + 5 * i for i, a in enumerate(u) if a)

    x, y = (T, ZERO), (ZERO, ONE)
    a, b = (add(power(T, 3), ONE, 2), ZERO), plus(y, x)
    h = (add(power(T, 2), ONE, 2), T)
    assert plus(times(a, diff(b)), times(diff(a), b)) == times(h, h)
    assert diff(h) == times(y, y)
    assert [pole(v) for v in (a, b, h)] == [6, 5, 7]

    # h = 0 gives xy = 1+x^2. Eliminate y after multiplying by x^2.
    xy = h[0]
    roots = add(add(mul(xy, xy, 2), mul(T, xy, 2), 2), power(T, 7), 2)
    assert roots == (1, 1, 0, 1, 1, 0, 0, 1)
    assert gcd(roots, derivative(roots, 2), 2) == ONE and roots[0]
    # At a common zero of a,b we would have y=x, x^2+x=x^5.
    assert gcd(a[0], add(add(power(T, 2), T, 2), power(T, 5), 2), 2) == ONE
    count = len(roots) - 1
    high = 2 * count - max(pole(a), pole(b))
    assert (high, 2 * count - high) == (8, 6)
    print("Seven simple marks: heights 7/2, 7/2 pull back to 8, 6.")


def check_digits():
    tested = 0
    for p, h in ((2, 4), (3, 2), (5, 1)):
        q = p ** h
        smaller = [sum(1 << (j - i) for i in range(j + 1) if comb(j, i) % p)
                   for j in range(q)]
        for subset in range(1, 1 << q):
            if any((v & subset) != v for j, v in enumerate(smaller)
                   if subset >> j & 1):
                continue
            indices = [j for j in range(q) if subset >> j & 1]
            assert 2 * sum(indices) <= (q - 1) * len(indices)
            tested += 1
    print(f"Frobenius indices: {tested} nonempty lower sets satisfy the mean bound.")


def rank(rows):
    """Row rank over F_3."""
    pivots = {}
    for raw in rows:
        a = list(raw)
        for i in range(len(a)):
            t = a[i] % 3
            if not t:
                continue
            if i not in pivots:
                pivots[i] = [(v * t) % 3 for v in a[i:]]
                break
            for j, v in enumerate(pivots[i], i):
                a[j] -= t * v
    return len(pivots)


def jet(f, i, point, bound):
    """Coefficient of order i in degree bound, with None meaning infinity."""
    if point is None:
        return f[bound - i] if 0 <= bound - i < len(f) else 0
    return sum(comb(j, i) * point ** (j - i) * f[j]
               for j in range(i, len(f))) % 3


def order(f, point, bound=None):
    if not f:
        raise ValueError("the zero polynomial has no finite order")
    if bound is None:
        bound = len(f) - 1
    return next(i for i in range(bound + 1) if jet(f, i, point, bound))


def row_constraints(basis, point, powers, bound):
    for c, k in enumerate(powers):
        for j in range(k):
            yield [jet(f, j, point, bound) if block == c else 0
                   for block in range(3) for f in basis]


def kernel_rows(basis, g):
    # The moving plane has generic equation P0 + g P1 + g^2 P2 = 0.
    columns = [mul(f, h) for h in (ONE, g, mul(g, g)) for f in basis]
    for k in range(max(map(len, columns))):
        yield [a[k] if k < len(a) else 0 for a in columns]


def check_cover(f, fibre):
    # Only marks zero and infinity downstairs. The latter is totally ramified.
    d, n = len(f) - 1, 17
    assert sum(e for _, e in fibre) == d
    assert all(order(f, point) == e for point, e in fibre)
    places = [(0, fibre, (-1, 1, 3)), (None, [(None, d)], (3, 2, -1))]
    base = [power(T, j) for j in range(n)]
    basis = [mul(power(T, i), power(f, j)) for i in range(d) for j in range(n)]
    assert rank([a + (0,) * (d*n-len(a)) for a in basis]) == d*n

    upstairs, downstairs = [], []
    for s, points, weights in places:
        orders = [3 - k for k in weights]
        for x, e in points:
            upstairs.extend(row_constraints(basis, x, [e*k for k in orders], d*n-1))
        for i in range(d):
            for row in row_constraints(base, s, orders, n-1):
                downstairs.append([row[c*n+j] if h == i else 0
                                   for c in range(3) for h in range(d)
                                   for j in range(n)])
    # Equality of kernels, not just equality of their dimensions.
    assert rank(upstairs) == rank(downstairs) == rank(upstairs + downstairs)
    for g in (T, f):
        moving = list(kernel_rows(basis, g))
        j = len(g) - 1
        raw = 3*d*n - rank(moving)
        assert raw == 2*d*n - 2*j
        left = 3*d*n - rank(moving + upstairs)
        right = 3*d*n - rank(moving + downstairs)
        assert left == right

        # Local image of the weighted lattice by the primitive equation row.
        loss, contacts = 0, []
        for s, points, weights in places:
            for x, e in points:
                row = [ONE, g, mul(g, g)]
                v = [order(h, x, 2*j) for h in row]
                costs = [e*(3-k) for k in weights]
                assert min(v) == 0
                debt = sum(costs) - min(i + k for i, k in zip(v, costs))
                loss += debt
                contacts.append(6*e - debt)
                if g == f:
                    assert v == ([0, e, 2*e] if s == 0 else [2*e, e, 0])
        assert raw - left == loss
        if g == f:
            assert contacts == [2*e for _, e in fibre] + [3*d]
        print(f"Cover degree {d}, plane degree {2*j}: {left} constrained sections,"
              f" local contacts {contacts}.")


@lru_cache(maxsize=None)
def determinant(rows):
    if not rows:
        return ONE
    ans = ZERO
    for j, a in enumerate(rows[0]):
        if not a:
            continue
        minor = tuple(r[:j] + r[j+1:] for r in rows[1:])
        ans = add(ans, scale(mul(a, determinant(minor)), (-1) ** j))
    return ans


def multiply_all(factors):
    return reduce(mul, factors, ONE)


def profile(columns, degrees, point, heights):
    """Minimum of the weighted orders of all nonzero maximal minors.

    At the finite mark 1 use rows (x,y-x), and at infinity use (x,y).
    The integral columns are part of a basis over F_3[t].
    """
    cells = tuple(product((0, 1), repeat=len(degrees)))
    blocks = []
    for a in degrees:
        lower = power(T, a)
        if point == 1:
            lower = add(lower, (2,))
        blocks.append(((ONE, ZERO), (lower, ONE)))
    matrix = tuple(tuple(multiply_all(blocks[h][i][j]
                                      for h, (i, j) in enumerate(zip(row, col)))
                         for col in columns) for row in cells)
    prices = [sum(heights[i][k] for i, k in enumerate(row)) for row in cells]
    volume, weighted = [], []
    for choice in combinations(range(len(cells)), len(columns)):
        f = determinant(tuple(matrix[i] for i in choice))
        if f:
            v = 1 - len(f) if point is None else order(f, point)
            volume.append(v)
            weighted.append(v + sum(prices[i] for i in choice))
    baseline = min(volume)
    if point == 1:
        assert baseline == 0
    return -baseline, min(weighted) - baseline


def check_rectangles():
    cells = tuple(product((0, 1), repeat=3))
    degrees = (1, 3, 4)
    ideals = []
    for mask in range(1 << len(cells)):
        ideal = [v for k, v in enumerate(cells) if mask >> k & 1]
        if all(u in ideal for v in ideal for u in cells
               if all(i <= j for i, j in zip(u, v))):
            ideals.append(ideal)
    assert len(ideals) == 20
    majority = [v for v in cells if sum(v) <= 1]
    examples = []
    for point, heights in [(1, ((4, 0), (5, -1), (2, -2))),
                           (None, ((-1, 4), (0, 6), (-2, 4)))]:
        side = {}
        for i in range(3):
            for size in range(3):
                column = [(k,) for k in range(size)]
                side[i, size] = profile(column, (degrees[i],), point, (heights[i],))
        for ideal in ideals:
            predicted = [0, 0]
            for i in range(3):
                for pair in product((0, 1), repeat=2):
                    size = sum(v[:i] + v[i+1:] == pair for v in ideal)
                    degree, contact = side[i, size]
                    predicted[0] += degree
                    predicted[1] += contact
            measured = profile(ideal, degrees, point, heights)
            assert tuple(predicted) == measured, (point, ideal, predicted, measured)
            if ideal == majority:
                examples.append(measured)
    assert examples[1][0] == 2 * sum(degrees)
    print("All 20 ideals in the three-factor grid: degree and both contacts agree"
          " with the slice sums.")
    print("Majority cut: degree", examples[1][0], "contacts at 1 and infinity",
          examples[0][1], examples[1][1])


def check_joint_threshold():
    """Three symmetric binary blocks of size n. Retain the joint cut

    max(S_1+S_2,S_1+S_3) >= 0. Compute the finite covariance and
    the sum of slice increments separately. S_i is the block sum
    of signs divided by sqrt(n).
    """
    for n in (1, 4, 16, 64, 256, 1024, 4096):
        def binomial(k):
            values = [1]
            for i in range(k):
                values.append(values[-1] * (k-i) // (i+1))
            return values

        rows, smaller = binomial(n), binomial(n-1)
        # When i signs in the first block are positive, the complement
        # of the cut requires both other positive counts to be < n-i.
        count, total = [0], [0]
        for j, b in enumerate(rows):
            count.append(count[-1]+b)
            total.append(total[-1]+(2*j-n)*b)
        assert count[-1] == 2**n and total[-1] == 0
        # Covariance numerators with denominator 2^(3n) sqrt(n).
        c1 = -sum(b*(2*i-n)*count[n-i]**2 for i, b in enumerate(rows))
        c2 = -sum(b*total[n-i]*count[n-i] for i, b in enumerate(rows))
        # Count assignments in which flipping one specified sign matters.
        p1 = sum(b*(count[n-i]**2-count[n-i-1]**2)
                 for i, b in enumerate(smaller))
        p2 = sum(rows[i]*smaller[n-i-1]*count[n-i] for i in range(n))
        assert (n*p1, n*p2) == (c1, c2)
        if n <= 4:
            direct = [0, 0, 0]
            for signs in product((-1, 1), repeat=3*n):
                a, b, c = [sum(signs[i*n:(i+1)*n]) for i in range(3)]
                if max(a+b, a+c) >= 0:
                    direct = [x+y for x, y in zip(direct, (a, b, c))]
            assert direct == [c1, c2, c2]
        den = 2**(3*n)*isqrt(n)
        assert isqrt(n)**2 == n
        if n == 4096:
            # Certified rational brackets at this finite size.
            assert 280*den < 1000*c1 < 285*den
            assert 138*den < 1000*c2 < 143*den
            print("Two overlapping scores at block size 4096, coefficients"
                  " in millionths rounded down:", 10**6*c1//den, 10**6*c2//den,
                  10**6*c2//den)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact assertions are active.")
    check_seven()
    check_digits()
    check_cover(power(T, 3), [(0, 3)])
    check_cover(mul(power(T, 3), (2, 1)), [(0, 3), (1, 1)])
    check_rectangles()
    check_joint_threshold()
