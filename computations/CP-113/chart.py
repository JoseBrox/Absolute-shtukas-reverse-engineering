"""Exact finite atlas checks for CP-113, Python 3.12.16 standard library."""
from itertools import combinations, product, permutations
from collections import Counter
from fractions import Fraction as F
V = range(5)
T = list(combinations(V, 3))


def bits(t, x):
    i, j, k = t
    return ((x >> i ^ x >> j) & 1) * 2 + ((x >> i ^ x >> k) & 1)


def side(t, e, i):
    a, b = sorted(e)
    z = dict(zip(t, (0, i >> 1, i & 1)))
    return z[a] ^ z[b]


def mk(t):
    yield ('D', t, None, ())
    for i in range(4):
        yield ('U', t, None, (i,))
    for e in combinations(t, 2):
        yield ('B', t, e, ())
        for j in range(2):
            yield ('C', t, e, tuple((i for i in range(4) if side(t, e, i) == j)))


def classes(mark):
    a, t, e, q = mark

    def cell(i):
        if a == 'D':
            return i
        if a == 'B':
            return side(t, e, i)
        return i if i in q else -1
    return tuple((cell(bits(t, x)) for x in range(16)))


def table(x, y):
    u, v = (sorted(set(x)), sorted(set(y)))
    z = Counter(zip(x, y))
    return min((tuple(sorted((tuple((z[i, j] for j in v)) for i in u))) for v in permutations(v)))


def cov(m, n, p):
    a, t, e, q = m
    b, u, f, r = n
    c = p * (5 * p - 2)
    s = tuple(sorted(set(t) & set(u)))

    def score(a):
        return {'B': (1, 0), 'U': (p, p), 'D': (1, 1), 'C': (1, F(1, 2))}[a]
    h, l = score(a)
    k, j = score(b)
    if len(s) == 1:
        return 0
    if len(s) == 3:
        main = h * k + l * j if e == f else h * j + l * k

        def term(x, y):
            return 2 * p * (1 - p) if x == y else 2 * p * (2 * p - 1)
    else:
        main = (h if e == s else l) * (k if f == s else j)

        def term(x, y):
            return -c / 2 if side(t, s, x) == side(u, s, y) else c
    return main + sum((term(x, y) for x in q for y in r)) / (4 * p) ** ((a == 'C') + (b == 'C'))


def pairs():
    M = [m for t in T for m in mk(t)]
    C = {m: classes(m) for m in M}
    # Multiplication by p^2 clears denominators. Degree at most four.
    cache = {}
    for m in M:
        for n in M:
            key = table(C[m], C[n])
            value = tuple((cov(m, n, F(i)) for i in range(1, 6)))
            assert cache.setdefault(key, value) == value
    print(len(M) ** 2, 'ordered pairs of nontrivial single-factor marks,', len(cache), 'tables')


def edges(t):
    return [sum((1 << i for i in v)) for v in combinations(t, 2)]


def span(a):
    s = {0}
    for v in a:
        s |= {x ^ v for x in s}
    return frozenset(s)


def grid(small):
    frames = []
    for t, u in combinations(T, 2):
        if len(set(t) & set(u)) == 1 and (small or (0 in t and 0 in u)):
            frames.append((t, u))

    def options(t):
        return [('0', t, None, ())] + [m for m in mk(t) if not small or m[0] != 'C']

    def mask(m):
        a = classes(m)
        return sum((1 << k for k, (i, j) in enumerate(combinations(range(16), 2)) if a[i] == a[j]))

    def info(m):
        a, t, e, q = m
        if a == 'D':
            return edges(t)
        if a in ('B', 'C'):
            return [sum((1 << i for i in e))]
        return []

    def mark(m):
        return {m} if m[0] in ('U', 'C') else set()

    def data(m, n):
        return (span(info(m) + info(n)), frozenset(mark(m) | mark(n)))

    def support(pair):
        V, A = pair
        return span(list(V) + [e for m in A for e in edges(m[1])])
    masks = {}
    for t, u in frames:
        for m, n in product(options(t), options(u)):
            rel = mask(m) & mask(n)
            value = data(m, n)
            assert masks.setdefault(rel, value) == value
    comp = 0
    for fine, (V, A) in masks.items():
        for coarse, (W, B) in masks.items():
            if fine & coarse != fine:
                continue
            comp += 1
            assert W <= V
            for m in B - A:
                if span(edges(m[1])) <= V:
                    continue
                assert not small and m[0] == 'U'
                assert any((n[0] == 'C' and n[1] == m[1] and (m[3][0] in n[3]) for n in A))
            assert support((W, B)) <= support((V, A))
    print(len(frames), 'frames,', len(masks), 'partitions,', comp, 'weak refinements')


def product_witness():
    x = (('U', (0, 1, 2), None, (0,)), ('B', (0, 3, 4), (0, 3), ()))
    y = (('B', (0, 1, 3), (1, 3), ()), ('C', (0, 2, 4), (0, 2), (0, 1)))
    z = (('C', (0, 1, 3), (0, 1), (0, 1)), ('B', (0, 2, 4), (2, 4), ()))

    def cells(m):
        return tuple(zip(*map(classes, m)))
    assert table(cells(x), cells(y)) == table(cells(x), cells(z))

    def dims(m, n):

        def parts(a):
            high = [sum((1 << i for i in v[2])) for v in a if v[2]]
            return (span(high), span(high + sum((edges(v[1]) for v in a if v[0] in ('U', 'C')), [])))
        return [len(a & b).bit_length() - 1 for a in parts(m) for b in parts(n)]
    assert dims(x, y) == [0, 0, 2, 2] and dims(x, z) == [0, 1, 1, 2]
    print('product witness verified, rectangle dimensions', dims(x, y), dims(x, z))
if __name__ == '__main__':
    assert 3 ** 5 < 2 ** 8 and 3 ** 9 > 2 ** 14 and (19683 > 307 * 64)
    assert __debug__
    pairs()
    grid(False)
    grid(True)
    product_witness()
