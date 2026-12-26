#!/usr/bin/env python3
"""Exact finite controls for Ordered cut bounds and a growing prime sum.

Proposed by @artuskg (AI-assisted research). Python 3.10+, standard library.
No network or input files. Assertions must be enabled. Finite controls only.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def eye(n):
    return [tuple(int(i == j) for i in range(n)) for j in range(n)]


def lin(cols, x, height=None):
    if not cols:
        return (0,) * height
    assert len(cols) == len(x)
    return tuple(sum(a*b for a, b in zip(r, x)) for r in zip(*cols))


def diagonal(cols, height):
    """Euclidean row and column operations. Track the domain basis in V."""
    n = len(cols)
    assert all(len(c) == height for c in cols)
    a = [list(r) for r in zip(*cols)] if cols else [[] for _ in range(height)]
    v = [list(r) for r in eye(n)]

    def swap(j, k):
        for row in a + v:
            row[j], row[k] = row[k], row[j]

    diag = []
    for k in range(min(n, height)):
        pivot = next(((i, j) for i in range(k, height)
                      for j in range(k, n) if a[i][j]), None)
        if pivot is None:
            break
        i, j = pivot
        a[k], a[i] = a[i], a[k]
        swap(k, j)
        while True:
            i = next((i for i in range(k+1, height) if a[i][k]), None)
            if i is not None:
                d = a[i][k] // a[k][k]
                a[i] = [x-d*y for x, y in zip(a[i], a[k])]
                if a[i][k]:
                    a[k], a[i] = a[i], a[k]
                continue
            j = next((j for j in range(k+1, n) if a[k][j]), None)
            if j is None:
                break
            d = a[k][j] // a[k][k]
            for row in a + v:
                row[j] -= d * row[k]
            if a[k][j]:
                swap(j, k)
        diag.append(abs(a[k][k]))
    assert all(not a[i][j] for i in range(height) for j in range(n) if i != j)
    ker = list(zip(*v))[len(diag):]
    assert all(not any(lin(cols, b, height)) for b in ker)
    return diag, ker


def factors(d):
    """Elementary divisors, grouped by prime. Only small test integers here."""
    out = {}
    for x in d:
        p = 2
        while x > 1:
            if p*p > x:
                p = x
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            if e:
                out.setdefault(p, []).append(e)
            p += 1
    return {p: sorted(t) for p, t in out.items()}


def tors(cols, h):
    return factors(diagonal(cols, h)[0])


def det(cols):
    d, _ = diagonal(cols, len(cols))
    return prod(d) if len(d) == len(cols) else 0


def D(m):
    # Columns of [e_1 | D_m].
    return eye(m)[:1] + [tuple({-1: -2, 0: 3, 1: -1}.get(i-j, 0)
                               for i in range(m)) for j in range(m)]


def cuts(k):
    # The count of vanished donor columns includes z, which has no receiver.
    return max(0, k-1)


def flat(a, tests):
    """Eliminate one separate ordinary witness for each specified equation."""
    m = len(a)-1
    cols = [[] for _ in range(m + sum(len(a)-t for t in tests))]
    start = m
    for t in tests:
        r = cuts(t)
        for j, c in enumerate(cols):
            if j < m:
                c.extend(eye(m)[j][r:])
            elif start <= j < start+len(a)-t:
                c.extend(-x for x in a[t+j-start][r:])
            else:
                c.extend([0]*(m-r))
        start += len(a)-t
    ker = diagonal(cols, sum(m-cuts(t) for t in tests))[1]
    return [c[:m] for c in ker]


def source(a, t, u):
    r = cuts(u)
    return [(0,)*t + x for x in diagonal([c[r:] for c in a[t:]], len(a)-1-r)[1]]


def obs(a, grid, x):
    return x[:grid[-2]] + lin(a, x)[cuts(grid[1]):cuts(grid[-1])]


def span_mod(cols, h, q):
    s = {(0,) * h}
    for c in cols:
        if tuple(a % q for a in c) not in s:
            s = {tuple((x+k*y) % q for x, y in zip(t, c))
                 for t in s for k in range(q)}
    return s


def fresh(a, grid, q):
    # Exhaust all receiver and donor values, with no lifting assumptions.
    m = len(a)-1
    targets = set(product(range(q), repeat=m))
    pool = [(z, tuple(b % q for b in lin(a, z)))
            for z in product(range(q), repeat=m+1)]
    good = set(targets)
    kcols = []
    for i, c in enumerate(grid):
        reads = {y[cuts(c):] for z, y in pool if not any(z[:c])}
        good = {x for x in good if x[cuts(c):] in reads}
        if i < len(grid)-1:
            kcols.extend(z for z, y in pool
                         if not any(z[:c]) and not any(y[cuts(grid[i+1]):]))
    assert good == span_mod(flat(a, grid), m, q)
    raw = [x for t, u in zip(grid, grid[1:]) for x in source(a, t, u)]
    assert span_mod(raw, m+1, q) == span_mod(kcols, m+1, q)


def boxes():
    total = direct = repeated = strict = 0
    for m in range(1, 7):
        a = D(m)
        assert det(a[1:]) == 2**(m+1)-1
        assert diagonal(a, m)[0] == [1]*m
        for n in range(m+2):
            for grid in combinations(range(1, m+2), n):
                tests = (0,)+grid
                expected = [2**(m-j+2)-1 for j in grid if j <= m]
                qout = flat(a, tests)
                assert len(diagonal(qout, m)[0]) == m
                assert tors(qout, m) == factors(expected)
                for g in (tests, tuple(x for c in tests for x in (c, c))):
                    if len(g) < 2:
                        continue
                    u = [x for t, v in zip(g, g[1:]) for x in source(a, t, v)]
                    d = factors([2**(m-j+2)-1 for j in grid if j <= cuts(g[-1])])
                    assert tors(u, m+1) == d
                    width = g[-2] + cuts(g[-1]) - cuts(g[1])
                    w = tors([obs(a, g, x) for x in u], width)
                    v = tors([obs(a, g, x) for x in source(a, 0, g[-1])], width)
                    for p in d.keys() | w.keys() | v.keys():
                        for h in range(1, 9):
                            def length(b):
                                return sum(min(h, e) for e in b.get(p, ()))
                            assert 0 <= length(w)-length(d) <= length(v)
                            strict += int(length(w) > length(d))
                    total += 1
                    if m <= 2 or (m == 3 and n in (1, 4)):
                        for q in (2, 3, 4, 7, 9):
                            fresh(a, g, q)
                            direct += 1
                    repeated += int(len(g) > len(tests))
    assert strict and repeated
    print("Cut grids", total, "with repeated counts", repeated,
          "strict ambient cap inequalities", strict)
    print("Direct residue enumerations", direct, "moduli 2 3 4 7 9")


def test_windows():
    count = 0
    for m in range(2, 8):
        a = D(m)
        for g in (1, 2, 4, 7):
            # One shell, phase 2/5. Slots count from zero.
            n = 2*g*(m+1)
            h = [n//2 + j*g + (2*g)//5 for j in range(m+1)]
            grid = [sum(b < i for b in h) for i in range(n+1)]
            k = [source(a, t, u) for t, u in zip(grid, grid[1:])]
            assert not tors([obs(a, grid, x) for x in eye(m+1)],
                            grid[-2] + cuts(grid[-1]) - cuts(grid[1]))
            for s in range(n):
                u = []
                for t in range(s, n):
                    u.extend(k[t])
                    expected = [2**(m-j+2)-1 for j in range(1, m+1)
                                if s <= h[j-1] and h[j] <= t]
                    # E_{s,t} is pure in the donor lattice, so torsion agrees.
                    diag = diagonal(u, m+1)[0]
                    assert factors(diag) == factors(expected)
                    assert len(diag) == len(source(a, grid[s], grid[t+1]))
                    count += 1
    print("Matched subsegments", count, "gaps 1 2 4 7")



def test_extra_block():
    # State of the added receiver: left bin, permanent middle, or right bin.
    # A donor may leave from either collar; the second donor is always retained.
    n = 5
    cases = 0
    directions = set()
    for region in ("left", "middle", "right"):
        for j in range(n):
            for drop in range(n+1):
                def zero(s, t):
                    return (region == "middle" or (region == "left" and j > t)
                            or (region == "right" and j < s))

                def wide(s, t):
                    if zero(s, t):
                        return [(1, -1)] if s <= drop else []
                    return eye(2) if s <= drop else [(0, 1)]

                k = [wide(i, i) for i in range(n)]
                for i in range(n):
                    for h in range(n):
                        if any(x not in span_mod(k[h], 2, 3) for x in
                               [tuple(y % 3 for y in u) for u in k[i]]):
                            directions.add((i, h))
                for s in range(n):
                    for t in range(s, n):
                        u = sum(k[s:t+1], [])
                        assert diagonal(u, 2)[0] == [1]*len(wide(s, t))
                        assert all(not zero(s, t) or sum(a) == 0 for a in u)
                        assert all(s <= drop or a[0] == 0 for a in u)
                        earlier = (region == "left" and s < j <= t
                                   or region == "right" and s <= j < t)
                        obs_cols = [(a[0]*int(s <= drop < t), sum(a)*int(earlier))
                                    for a in u]
                        assert not tors(obs_cols, 2)
                        cases += 1
    assert directions == {(i, j) for i in range(n) for j in range(n) if i != j}
    print("Extra-block segments", cases, "ordered noninclusions", len(directions))


def test_general():
    # Two unrelated flags built by integral row constraints,
    # with repeated and nonsurjective maps allowed.
    rng = Random(70261)
    count = carried = 0
    for n in range(2, 8):
        for d in range(2, 7):
            for _ in range(8):
                def rows():
                    return [[rng.randint(-3, 3) for _ in range(d)]
                            for _ in range(n-1)]

                l, r = rows(), rows()

                def ker(z):
                    return diagonal(list(zip(*z)) if z else [()]*d, len(z))[1]

                pieces = [ker(l[i:] + r[:i]) for i in range(n)]
                adj = [tors(ker(l[i-1:]) + ker(r[:i]), d) for i in range(1, n)]
                local = {(s, t): tors(sum(pieces[s:t+1], []), d)
                         for s in range(n) for t in range(s, n)}
                primes = set().union(*local.values(), *adj)
                for p in primes | {2, 3}:
                    for e in (1, 2, 5):
                        def cap(z):
                            return sum(min(v, e) for v in z.get(p, ()))

                        def f(s, t):
                            return cap(local[s, t]) if s < t else 0

                        values = {(s, t): f(s, t)-f(s+1, t)-f(s, t-1)+f(s+1, t-1)
                                  for s, t in local if s < t}
                        assert min(values.values()) >= 0
                        assert sum(values.values()) == f(0, n-1)
                        for i, b in enumerate(adj, 1):
                            loads = sum(v for (s, t), v in values.items() if s < i <= t)
                            assert loads <= cap(b)
                            carried += int(loads < cap(b))
                        count += 1
    assert carried
    print("Unrelated flag cap checks", count, "strict cut bounds", carried)


def frame(m):
    # Rows labelled r then z,y. In the terminal basis the positive columns
    # are (C, C). The involution sends (x,y) to (C(y-x),Cy).
    a = D(m)
    d = 2*m+1
    e = eye(d)
    c = [tuple(-x for x in u) for u in e[:m]] + [
        u+v[m:] for u, v in zip(a, e[m:])]
    assert all(lin(c, col) == unit for col, unit in zip(c, e))
    assert max(sum(x*x for x in col) for col in c) <= 15
    xx, yy = eye(2*d)[:d], eye(2*d)[d:]
    qq = [u+u for u in c]
    for i in range(d+1):
        assert det(xx+qq[:i]+yy[i:]) == 1
        assert det(xx+yy[:i]+qq[i:]) == 1
        assert all(not any(q[d+i:]) for q in qq[:i])
    assert det(yy+qq) == 1
    def swap(col):
        return (lin(c, tuple(v-u for u, v in zip(col[:d], col[d:])))
                + lin(c, col[d:]))
    assert list(map(swap, yy)) == qq and list(map(swap, qq)) == yy
    assert all(swap(swap(t)) == t for t in xx+yy)
    return d, xx, yy, qq


def ordered(v, z, marks, width):
    # Greedy selection preserving every prefix rank. Block splitting keeps
    # identical auxiliary pairs independent even with repeated scalar columns.
    basis, cols, chosen = {}, [], []
    for vec, us in zip(v, marks):
        r = 0
        for b in us:
            w = tuple(x*y for x in vec for y in b)
            col = w
            for k in sorted(basis):
                if w[k]:
                    u = basis[k]
                    w = tuple(u[k]*x-w[k]*y for x, y in zip(w, u))
                    g = gcd(*w)
                    if g:
                        w = tuple(x//g for x in w)
            if any(w):
                basis[next(i for i, x in enumerate(w) if x)] = w
                cols.append(col)
                r += 1
        chosen.append(r)
    assert len(cols) == len(v[0])*width
    return det(cols)**2 * prod(x**r for x, r in zip(z, chosen)), chosen


def test_volume():
    rng = Random(70138)
    checked = active = 0
    for m in (1, 2, 3):
        d, x, y, q = frame(m)
        p, r = eye(2)
        # A band crossing the negative grade is a common prefix.
        all_marks = [(x, [p], False), (x+y, [p, r], False), ([], [], False)]
        all_marks += [(x+y[:j], [p, r], False) for j in range(d)]
        for earlier in (True, False):
            for i in range(-1, d):
                for j in range(max(0, i+1), d+1):
                    pad = [r if earlier else (1, 1)] if i == -1 else []
                    k = max(0, i)
                    if earlier:
                        all_marks.append((y[k:j], pad, False))
                    elif i == -1:
                        all_marks.append(([w+w for w in eye(d)[:j]], pad, False))
                    else:
                        all_marks.append((q[k:j], pad, True))
        for h in (1, 2, 3):
            for _ in range(18):
                v = [tuple(rng.randint(-2, 2) for _ in range(h))
                     for _ in range(7)] + eye(h)
                z = [rng.randint(1, 5) for _ in v]
                masks = [rng.choice(all_marks) for _ in range(7)] + [all_marks[1]]*h

                def gram(skip=-1):
                    return [tuple(sum(t*u[i]*u[j] for k, (t, u)
                                      in enumerate(zip(z, v)) if k != skip)
                                  for i in range(h)) for j in range(h)]

                base = det(gram())
                num, picks = ordered(v, z, [t[0] for t in masks], 2*d)
                den, _ = ordered(v, z, [t[1] for t in masks], 2)
                core, pad = F(num, base**(2*d)), F(den, base**2)
                cmax = pmax = F(1)
                for i, (_, _, hard) in enumerate(masks):
                    if hard:
                        gap = F(det(gram(i)), base)
                        cmax *= (64*(1-gap))**picks[i]
                        pmax *= gap**2
                        active += int(picks[i] > 0)
                assert core <= cmax and pad <= pmax
                assert core * pad**(16*d) <= 1
                checked += 1
    assert active
    print("Whitened determinant tests", checked, "selected mixed names", active)


def primes(n):
    return [p for p in range(2, n+1) if all(p % j for j in range(2, p))]


def test_arithmetic():
    def val(x, p):
        e = 0
        while x % p == 0:
            e += 1
            x //= p
        return e

    for p in primes(127)[1:]:
        d = next(i for i in range(1, p) if pow(2, i, p) == 1)
        e = val(2**d-1, p)
        for i in range(1, 257):
            assert val(2**i-1, p) == (e + val(i//d, p) if i % d == 0 else 0)
    # A lower bound in integer powers of two, with each prime used once.
    lower = []
    for m in (4, 8, 16, 32, 64, 128, 256):
        ps = primes(m)
        assert all(gcd(2**a-1, 2**b-1) == 1 for a, b in combinations(ps, 2))
        lower.append(sum((m//r)*((r+1).bit_length()-1) for r in ps))
    print("Prime valuations through 127, exponents through 256")
    print("Depth-one bit lower bounds, M = 4, 8, ..., 256", lower)


if __name__ == "__main__":
    boxes()
    test_windows()
    test_extra_block()
    test_general()
    test_volume()
    test_arithmetic()
    print("Exact finite controls passed.")
