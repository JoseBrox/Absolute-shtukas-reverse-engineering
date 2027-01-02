"""Exact finite checks for 'Flags of linear forms at every digit'.

Uses rational subspaces and integer heights. This tests the finite
linear algebra, not the limiting arithmetic model or its height laws.
"""
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from random import Random


@cache
def span(rows):
    """Canonical reduced echelon basis of a rational row space."""
    if not rows:
        return ()
    a = [list(map(Fraction, row)) for row in rows]
    r = 0
    for j in range(len(rows[0])):
        k = next((k for k in range(r, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        a[r] = [x / a[r][j] for x in a[r]]
        for k, row in enumerate(a):
            if k != r and row[j]:
                a[k] = [x - row[j] * y for x, y in zip(row, a[r])]
        r += 1
    return tuple(tuple(row) for row in a[:r])


def identity(m):
    return tuple(tuple(int(i == j) for j in range(m)) for i in range(m))


@cache
def kernel(a, m):
    rows = span(a)
    pivots = [next(j for j, x in enumerate(r) if x) for r in rows]
    answer = []
    for j, e in enumerate(identity(m)):
        if j in pivots:
            continue
        v = list(e)
        for i, k in enumerate(pivots):
            v[k] = -rows[i][j]
        answer.append(tuple(v))
    return span(tuple(answer))


@cache
def meet(a, b):
    if not a or not b:
        return ()
    m = len(a[0])
    c = kernel(kernel(a, m) + kernel(b, m), m)
    assert len(c) + len(span(a + b)) == len(a) + len(b)
    return c


def filtration(rows, heights):
    """Index zero stores the whole space, including height zero."""
    assert len(rows) == len(heights) == len(span(rows))
    return tuple(span(tuple(r for r, h in zip(rows, heights) if h >= s))
                 for s in range(max(heights) + 1))


def coord(*heights):
    return filtration(identity(len(heights)), heights)


def nested(a, b):
    return len(a) >= len(b) and all(meet(x, y) == y for x, y in zip(a, b))


def weight(a):
    return sum(map(len, a[1:]))


def norm2(a):
    return sum((2 * i - 1) * len(a[i]) for i in range(1, len(a)))


def pairing(a, b):
    return sum(len(meet(x, y)) for x in a[1:] for y in b[1:])


def distance2(a, b):
    return norm2(a) + norm2(b) - 2 * pairing(a, b)


@cache
def add(a, b):
    """Sum by the grid of actual intersections, with no chosen splitting."""
    steps = [() for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            steps[i + j] = span(steps[i + j] + meet(x, y))
    while not steps[-1]:
        steps.pop()
    result = tuple(steps)
    assert nested(result, result[1:])
    assert weight(result) == weight(a) + weight(b)
    assert norm2(result) == norm2(a) + norm2(b) + 2 * pairing(a, b)
    return result


def balance(a, schedule):
    totals = [sum(col) for col in zip(*schedule)]
    assert len(set(totals)) == 1
    c = totals[0]
    b = a
    for row in schedule:
        b = add(b, coord(*row))
    assert b[c] == a[0]
    result = b[c:]
    assert weight(result) == weight(a) and len(result) <= len(a)
    return result


def examples():
    e, f = identity(2)
    a = filtration((e, f), (6, 5))
    b = filtration((f, e), (4, 3))
    c = filtration(((1, 1), e), (2, 1))
    other = coord(2, 1)
    assert nested(a, b) and nested(b, c)
    assert sum(map(norm2, (a, b, c))) == 91
    assert distance2(c, other) == 2
    # Distinct lines can have the same graded image.
    x, y = coord(1, 0), coord(0, 1)
    z = filtration(((1, 1), f), (1, 0))
    assert add(x, y) == add(z, y) and distance2(x, z) == 2
    # Regrouping unrestricted sums is not a valid proof.
    assert add(add(x, y), z) != add(x, add(y, z))
    t = filtration(((1, 1), e), (5, 0))
    output = balance(t, [(1, 0), (0, 1)])
    assert output == filtration(((1, 1), e), (4, 1))


def rank_three():
    rng = Random(87)
    count = mixed = 0
    for _ in range(350):
        while True:
            rows = tuple(tuple(rng.randint(-2, 2) for _ in range(3))
                         for _ in range(3))
            if len(span(rows)) == 3:
                break
        w = tuple(rng.randrange(6) for _ in range(3))
        a = filtration(rows, w)
        b = filtration(rows, tuple(rng.randint(0, k) for k in w))
        first = tuple(rng.randrange(5) for _ in range(3))
        second = tuple(rng.randrange(5 - k) for k in first)
        third = tuple(4 - u - v for u, v in zip(first, second))
        schedule = [first, second, third]
        upper, lower = (balance(x, schedule) for x in (a, b))
        assert nested(upper, lower)
        assert distance2(upper, lower) <= distance2(a, b)
        mixed += any(sum(bool(t) for t in v) > 1 for step in upper for v in step)
        # Compare actual two additions to prefix ranks of the row spans.
        for x in (a, b):
            graded = balance(x, [(0, 5, 10), (10, 5, 0)])
            ranks = [sum(len(span(tuple(r[:k] for r in step))) for step in x[1:])
                     for k in range(4)]
            heights = [s - t for s, t in zip(ranks[1:], ranks)]
            assert coord(*heights) == graded
            count += 1
    assert mixed > 0
    return count, mixed


def transfers():
    rows = ((1, 1), (1, -1))
    count = 0
    table = {}
    for u, v, t in product(range(10), repeat=3):
        a, b = max(u, v), min(u, v)
        x = filtration(rows, (u, v))
        actual = balance(x, [(t, 0), (0, 20), (20 - t, 0)])
        h = max(a - t, b), min(b + t, a)
        assert actual == coord(*h)
        table[u, v, t] = h
        count += 1
    order_count = 0
    for (u, v, t), h in table.items():
        for r, s in product(range(u + 1), range(v + 1)):
            k = table[r, s, t]
            assert h[0] >= k[0] and h[1] >= k[1]
            order_count += 1
    z = [table[u, v, 2] for u, v in zip((9, 5, 5, 1), (8, 8, 2, 2))]
    assert list(zip(*z)) == [(8, 6, 3, 1), (9, 7, 4, 2)]
    return count, order_count


def sorts():
    # Nonsingularity for s chosen rows on s columns implies all prefix ranks.
    count = 0
    for m in range(1, 11):
        q = next(n for n in range(m + 1, 2 * m + 1)
                 if all(n % t for t in range(2, n)))
        c = tuple(tuple(pow(k, i, q) for i in range(m)) for k in range(1, m + 1))
        assert sum(t * t for row in c for t in row) <= (2 * m * m)**2
        for s in range(1, m + 1):
            for subset in combinations(c, s):
                assert len(span(tuple(row[:s] for row in subset))) == s
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for these checks")
    examples()
    print("rank-three gradings, mixed upper outputs:", *rank_three())
    print("two-letter transfers, digit inequalities:", *transfers())
    print("nonempty row subsets for simultaneous sorting:", sorts())
