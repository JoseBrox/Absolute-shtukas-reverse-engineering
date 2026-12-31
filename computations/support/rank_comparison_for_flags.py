"""Finite verifications for AP-007.34x8j11, A rank comparison for systems of flags.

Run with Python 3.10+ and assertions enabled. Standard library only.
A list of generators is stored as rows. All image lengths are computed
by elimination in the actual combined module, including at depth two.
The scalar minima on two rows use all subgroups, including nonfree ones.
"""

from itertools import combinations, product


def image_length(rows, p, h):
    """Length of a row span modulo p**h, by unit pivots and division."""
    a = [list(row) for row in rows]
    total = 0
    while h and a:
        pivot = next(((i, j) for i, row in enumerate(a)
                      for j, x in enumerate(row) if x % p), None)
        if pivot is None:
            a = [[x // p for x in row] for row in a]
            h -= 1
            continue
        i, j = pivot
        v = a.pop(i)
        m = p**h
        inv = pow(v[j], -1, m)
        for k, row in enumerate(a):
            if row[j] % m:
                c = row[j] * inv % m
                a[k] = [(x - c*y) % m for x, y in zip(row, v)]
        total += h
    return total


def tensor(a, b):
    return tuple(tuple(x * y for x in u for y in v) for u in a for v in b)


def zeros(n):
    return (0,) * n


def basis(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def planes(t):
    """Axes, diagonal and graph. The columns of the operator are rows of t."""
    k = len(t)
    eye = basis(k)
    horizontal = tuple(x + zeros(k) for x in eye)
    vertical = tuple(zeros(k) + x for x in eye)
    diagonal = tuple(x + x for x in eye)
    graph = tuple(x + y for x, y in zip(eye, t, strict=True))
    return horizontal, vertical, diagonal, graph


MARKS = planes(((0, 1), (-1, 1)))
AXES = ((1, 0), (0, 1), (1, 1))


def length(module, p):
    s, h = len(module), 0
    while s > 1:
        s, r = divmod(s, p)
        assert not r
        h += 1
    return h


def add_sets(a, b, m):
    return frozenset(((x + u) % m, (y + v) % m) for x, y in a for u, v in b)


def modules(p, h):
    """Enumerate subgroups in two rows by all sums of two cyclic modules."""
    m = p**h
    cyclic = {}
    for x, y in product(range(m), repeat=2):
        a = frozenset(((x*j) % m, (y*j) % m) for j in range(m))
        cyclic.setdefault(a, ((x, y),) if (x or y) else ())
    result = dict(cyclic)
    for a, b in combinations(cyclic, 2):
        result.setdefault(add_sets(a, b, m), cyclic[a] + cyclic[b])
    if h == 1:
        assert len(result) == p + 3
    if h == 2:
        assert len(result) == p**2 + 3*p + 5
    for a, rows in result.items():
        assert length(a, p) == image_length(rows, p, h)
    return result


def two_rows(flags, p, h, expected, *, lower=False, layers=False):
    """Exhaust all choices of scalar submodules, with optional lower steps."""
    generators = modules(p, h)
    sub = list(generators)
    n = len(flags[0][0])
    r = len(flags[0])
    assert n == 2*r and all(len(mark) == r for mark in flags)
    charges = {v: [length(v, p) - length(v & w, p) for w in sub] for v in sub}
    base = [n*length(w, p) for w in sub]
    choices = ([(v, w) for v in sub for w in sub if w <= v] if lower
               else [(v, sub[0]) for v in sub])
    cost = [[r*(x + y) for x, y in zip(charges[v], charges[w])]
            for v, w in choices]
    lifts = [[tensor(generators[v], u) + tensor(generators[w], basis(n))
              for v, w in choices] for u in flags]
    table = {}
    worst, count = 0, 0
    for tup in product(range(len(choices)), repeat=len(flags)):
        rows = [row for options, i in zip(lifts, tup) for row in options[i]]
        actual = image_length(rows, p, h)
        upper = min(map(sum, zip(base, *(cost[i] for i in tup))))
        error = upper - actual
        assert 0 <= error <= expected, (tup, error, p, h)
        worst = max(worst, error)
        count += 1
        if layers:
            table[tup] = error
    assert worst == expected
    if layers:
        # The first two marks fill the packet. On an interval H/J take the
        # preimages of the induced inputs, so their scalar modules contain J.
        # Adding J to any scalar trial pays for itself from these two marks.
        assert not lower and image_length(flags[0] + flags[1], p, h) == n*h
        lookup = {s: j for j, s in enumerate(sub)}
        reductions = []
        for top in sub:
            mult = {((p*x) % (p**h), (p*y) % (p**h)) for x, y in top}
            for bot in sub:
                if bot < top and mult <= bot:
                    size = length(top, p) - length(bot, p)
                    indices = [lookup[add_sets(v & top, bot, p**h)] for v in sub]
                    reductions.append((size, indices))
        for tup, error in table.items():
            assert any(error*size <= 2*h*table[tuple(f[i] for i in tup)]
                       for size, f in reductions)
        print(f"  residue subquotients per test: {len(reductions)}")
    print(f"  p={p} h={h} marks={len(flags)} lower={lower} tests={count}"
          f" maximum={worst}")
    return count


def lines(points):
    return tuple((v,) for v in points)


def trace_arrays(points, p):
    """Build the trace space directly, then use both ranks of each 2x2 array."""
    # A strict map for the line (x,y) is a multiple of (x,y)^t (-y,x).
    nil = [(-x*y, x*x, -y*y, y*x) for x, y in points]
    space = []
    for c in product(range(p), repeat=len(points)):
        entry = [[a*v % p for v in m] for m, a in zip(nil, c)]
        if all(sum(t) % p == 0 for t in zip(*entry)):
            space.append(tuple(row for a, b, d, e in entry
                               for row in ((a, b), (d, e))))
    # Every functional on K extends to an ambient one, so coordinate
    # evaluations span the coefficient space in the second rank.
    trials = list(modules(p, 1).values())
    best, count = [0, 0, 0], 0
    for blocks in product(space, repeat=4):
        rows = [x + y for i in (0, 2) for x, y in zip(blocks[i], blocks[i+1])]
        s = image_length(rows, p, 1)
        count += 1
        if not 0 < s <= 2:
            continue
        coords = list(zip(*(sum(block, ()) for block in blocks)))
        r = min(2 - len(z) + image_length(
            ((a*x + b*y, c*x + d*y) for x, y in z for a, b, c, d in coords),
            p, 1) for z in trials)
        for j in range(s, 3):
            best[j] = max(best[j], r)
    target = ([0, 1, 2] if len(set(points)) < len(points)
              else [0, 0, int(len(points) >= 4)])
    assert best == target, (points, best, target)
    print(f"  p={p} |K|={len(space)} arrays={count} maxima={best[1:]}")


def arithmetic_examples():
    # Four scalar modules on two rows. At the split prime lift one
    # simple root by testing the p possible next digits.
    a = 3
    for h in range(1, 10):
        if h > 1:
            a = next(z for j in range(7) if
                     ((z := a + j*7**(h-1))**2 - z + 1) % 7**h == 0)
        for p, lam, want in ((2, 1, 0), (3, 2, 1), (7, a, h)):
            scalar = planes(((lam,),))
            pairs = [tensor(v, u) for v, u in zip(scalar, MARKS)]
            rows = sum(pairs, ())
            assert image_length(rows, p, h) == 8*h - want
            # Four scalar rows with the same operator as the packet.
            rows = sum((tensor(u, u) for u in MARKS), ())
            assert image_length(rows, p, h) == 16*h - 2*h
    print("  Eisenstein graphs at 2, 3 and 7: two and four scalar rows, h=1..9")


def veronese():
    p = 5
    points = [(1, t) for t in range(p)] + [(0, 1)]
    for h in (1, 2, 3):
        v = [(x*x, x*y, y*y) for x, y in points]
        assert all(image_length(b, p, h) == 3*h for b in combinations(v, 3))
        rows = [tensor((w,), (u,))[0] for w, u in zip(v, points)]
        assert image_length(rows, p, h) == 4*h
    print("  six lines and three scalar rows: all triples, h=1..3")


def mixed_prime():
    cols = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, -1),
            (-1, 2, 2), (-2, -1, -2))
    rows = sum((tensor(cols[2*i:2*i+2], (u,)) for i, u in enumerate(AXES)), ())
    assert all(image_length(t, 7, 1) == 3 for t in combinations(cols, 3))
    for p in (2, 3, 5, 7, 11):
        for h in range(1, 6):
            assert image_length(rows, p, h) == 6*h - int(p in (2, 7))
        good = []
        size = image_length(rows, p, 1)
        for v in product(range(p), repeat=3):
            if image_length(rows + tensor((v,), basis(2)), p, 1) == size:
                good.append(v)
        assert image_length(good, p, 1) == {2: 2, 7: 1}.get(p, 3)
    print("  determinant 14: five primes, h=1..5, and all 20 scalar minors at 7")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for this check.")
    print("Two scalar rows, all input choices")
    total = two_rows(lines(AXES), 2, 1, 0, lower=True)
    total += two_rows(lines(AXES), 2, 2, 0)
    total += two_rows(lines(AXES + ((1, 3),)), 2, 2, 2, layers=True)
    total += two_rows(lines(AXES + ((1, 2),)), 3, 1, 1, lower=True)
    total += two_rows(lines(AXES + ((1, 2), (1, 3))), 5, 1, 1)
    for p, h, expected in ((2, 1, 0), (2, 2, 0), (3, 1, 1),
                           (3, 2, 1), (7, 1, 1)):
        total += two_rows(MARKS, p, h, expected)
    print(f"Total two-row tests: {total}")
    print("Trace spaces and block ranks")
    for points, p in ((AXES, 2), (AXES + ((1, 1),), 2),
                      (AXES + ((1, 2),), 3), (((1, 0),)*4, 2)):
        trace_arrays(points, p)
    print("Integral arrays")
    arithmetic_examples()
    veronese()
    mixed_prime()


if __name__ == "__main__":
    main()
