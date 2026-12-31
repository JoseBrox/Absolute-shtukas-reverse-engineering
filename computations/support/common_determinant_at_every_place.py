"""Exact finite checks for AP-007.34x8j9, A common determinant at every place.

Run under Python 3 (standard library only), with assertions enabled.
All matrices are tuples of rows. Components of an injection or
surjection are stored separately. No products of subspace lists are
used to compute the observed profile on a tensor product.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, prod


def transpose(matrix):
    return tuple(zip(*matrix))


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def tensor(a, b):
    return tuple(tuple(u * v for u in row for v in other)
                 for row in a for other in b)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def rank(rows, p):
    pivots = {}
    for row in rows:
        v = tuple(x % p for x in row)
        for k in range(len(v)):
            x = v[k]
            if not x:
                continue
            if k not in pivots:
                inv = pow(x, -1, p)
                pivots[k] = tuple(y * inv % p for y in v)
                break
            v = tuple((y - x * z) % p for y, z in zip(v, pivots[k]))
    return len(pivots)


def subspaces(n, p):
    """Yield every subspace once, together with a basis of the annihilator."""
    for size in range(n + 1):
        for pivots in combinations(range(n), size):
            free = [j for j in range(n) if j not in pivots]
            entries = [(i, j) for i, t in enumerate(pivots) for j in free if j > t]
            for values in product(range(p), repeat=len(entries)):
                rows = [[int(j == k) for j in range(n)] for k in pivots]
                for (i, j), x in zip(entries, values):
                    rows[i][j] = x
                ann = []
                for j in free:
                    v = [int(j == t) for t in range(n)]
                    for i, t in enumerate(pivots):
                        v[t] = -rows[i][j] % p
                    ann.append(tuple(v))
                yield tuple(map(tuple, rows)), tuple(ann)


def pairs(data, p):
    """A central subspace gives total preimage and image dimensions (f,r)."""
    incoming, outgoing = data
    n = len(incoming[0][1][0])
    ins = [(a, tuple(map(transpose, arrows))) for a, arrows in incoming]
    counts = Counter()
    for space, ann in subspaces(n, p):
        f = r = Q(0)
        for a, columns in ins:
            equations = (tuple(dot(z, v) for v in matrix)
                         for z in ann for matrix in columns)
            f += a * (len(columns[0]) - rank(equations, p))
        for b, arrows in outgoing:
            images = (tuple(dot(row, v) for row in matrix)
                      for v in space for matrix in arrows)
            r += b * rank(images, p)
        counts[f, r] += 1
    if n == 4:
        assert counts.total() == p**4 + 3*p**3 + 4*p**2 + 3*p + 5
    else:
        assert n == 2 and counts.total() == p + 3
    return counts


def profile(data, p):
    """Compute masses from the actual upper envelope of all u*f-r."""
    lines = sorted(pairs(data, p))
    crossings = {Q(0)}
    for (f, r), (g, s) in combinations(lines, 2):
        if g > f and s > r:
            crossings.add((s-r)/(g-f))
    result = Counter()
    last = Q(0)
    for u in sorted(crossings):
        _, current = max((u*f-r, f) for f, r in lines)
        if current > last:
            result[u] = current - last
        last = current
    assert last == max(f for f, r in lines)
    return result


def multiply(x, y):
    return tuple([(a*b, tuple(tensor(u, v) for u in aa for v in bb))
                  for a, aa in first for b, bb in second]
                 for first, second in zip(x, y, strict=True))


def check_profiles():
    x, y = ((1,), (0,)), ((0,), (1,))
    ident = [(Q(1), (identity(2),))]
    weighted = [(Q(4, 3), (x,)), (Q(1, 3), (y,)), (Q(1, 3), (x, y))]
    dual = [(a, tuple(map(transpose, arrows))) for a, arrows in weighted]
    examples = [
        ((weighted, ident), {Q(3, 4): Q(4, 3), Q(3, 2): Q(2, 3)}),
        ((ident, dual), {Q(2, 3): 1, Q(4, 3): 1}),
        ((ident, [(Q(2), (transpose(x),))]), {0: 1, 2: 1}),
        (([(Q(2), (x,))], ident), {Q(1, 2): 2}),
    ]
    for p in (2, 3):
        for data, expected in examples:
            assert profile(data, p) == expected
        for (first, s), (second, t) in product(examples, repeat=2):
            prediction = Counter()
            for u, m in s.items():
                for v, k in t.items():
                    prediction[u*v] += m*k
            assert profile(multiply(first, second), p) == prediction
    print("32 tensor profiles over F_2 and F_3, including zero and missing output mass")


def valuation(x, p):
    assert x
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def line_data(vectors, weight):
    n = len(vectors[0])
    ins = [(weight, (tuple((x,) for x in v),)) for v in vectors]
    return ins, [(Q(1), (identity(n),))]


VECTORS = ((1, 0), (0, 1), (2, 7))


def local_test(p):
    """Test valuation changes in actual lattices and all residue subspaces."""
    weight = Q(2, 3)
    orders = [valuation(a*d-b*c, p) for (a, b), (c, d)
              in combinations(VECTORS, 2)]
    lower = -Q(sum(orders), 3)
    assert lower == -Q(1, 3)
    for i, j in product(range(5), repeat=2):
        # The lattice has basis (p^(-i)e_1, p^(-j)e_2).
        coords = [(p**i*x, p**j*y) for x, y in VECTORS]
        content = [min(valuation(z, p) for z in v if z) for v in coords]
        value = i + j - weight*sum(content)
        assert value >= lower
        primitive = [tuple(x // p**c for x in v) for v, c in zip(coords, content)]
        for space, ann in subspaces(2, p):
            # In a basis adapted to the line, only the transverse
            # coordinate is unchanged under a one-step enlargement.
            if len(space) == 1:
                a, b = space[0]
                u, v = (0, 1) if a else (1, 0)
                new = [(p*(v*x-u*y), -b*x+a*y) for x, y in coords]
            else:
                new = [tuple((p if space else 1)*z for z in w) for w in coords]
            new_value = i + j + len(space) - weight*sum(
                min(valuation(z, p) for z in w if z) for w in new)
            inside = sum(all(dot(z, w) % p == 0 for z in ann) for w in primitive)
            assert new_value - value == len(space) - weight*inside
            assert new_value >= lower
        if (i, j) == (0, 0):
            assert value == 0
            before = line_data(primitive, weight)
            assert profile(before, p) == {Q(3, 4): Q(4, 3), Q(3, 2): Q(2, 3)}
        if (i, j) == ((0, 1) if p == 2 else (1, 0)):
            assert value == lower
            after = line_data(primitive, weight)
            assert profile(after, p) == {1: 2}

    # Exhaust all mixed enlargements on the original and the minimizing square.
    assert profile(multiply(before, before), p) == {
        Q(9, 16): Q(16, 9), Q(9, 8): Q(16, 9), Q(9, 4): Q(4, 9)}
    assert profile(multiply(after, after), p) == {1: 4}
    print(f"p = {p}: local minimum {lower} log p, squared product {4*lower} log p")


def det2(x):
    return x[0][0]*x[1][1]-x[0][1]*x[1][0]


def check_real():
    # The metric before the change of basis is the hexagonal Gram matrix.
    x = ((Q(1, 4), -Q(1, 28)), (-Q(1, 28), Q(1, 49)))
    lengths = [dot(v, tuple(dot(row, v) for row in x)) for v in VECTORS]
    assert lengths == [Q(1, 4), Q(1, 49), 1]
    inverse = ((x[1][1]/det2(x), -x[0][1]/det2(x)),
               (-x[1][0]/det2(x), x[0][0]/det2(x)))
    for i, j in product(range(2), repeat=2):
        assert inverse[i][j] == sum(Q(2, 3)*v[i]*v[j]/length
                                    for v, length in zip(VECTORS, lengths))
    # Exponentiate six times the real and global costs to remove all radicals.
    real = prod(lengths)**2 / det2(x)**3
    assert real == 14**2 * Q(4, 3)**3
    assert real / 2**2 / 7**2 == Q(4, 3)**3
    print("Stationary metric and exact global value log(2/sqrt(3))")


def check_gap_constants():
    # exp(7/10)>2, the endpoint estimates in Section 23,
    # and the arithmetic-geometric mean comparison for rational line ratios.
    assert sum(Q(7, 10)**k/factorial(k) for k in range(5)) > 2
    # sqrt(6) >= 1 + sqrt(2) follows on squaring.
    assert 6 >= 3 + 2*Q(3, 2) and Q(3, 2)**2 > 2
    assert Q(7, 3)**2 < 8
    for a in range(1, 20):
        for b in range(1, 20):
            assert a*a+b*b >= 2*a*b
            assert (a*a+b*b == 2*a*b) == (a == b)
    print("Gap proof constants and the two-coordinate equality test")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled")
    check_profiles()
    for prime in (2, 7):
        local_test(prime)
    check_real()
    check_gap_constants()
