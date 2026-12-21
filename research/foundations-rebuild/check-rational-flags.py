"""Exact finite controls for Rational flags from finite equation windows.

Proposed by @artuskg (AI-assisted research). Standard library only.
The finite models have one row Q^k of mass one. This checks examples and
the estimates in the note. It does not establish the comparison hypotheses.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, lcm, prod

if not __debug__:
    raise RuntimeError("assertions must be enabled")


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def cross(u, v):
    a, b, c = u
    x, y, z = v
    return b * z - c * y, c * x - a * z, a * y - b * x


def det(rows):
    if not rows:
        return 1
    if len(rows) == 1:
        return rows[0][0]
    if len(rows) == 2:
        (a, b), (c, d) = rows
        return a * d - b * c
    if len(rows) == 3:
        return dot(rows[0], cross(rows[1], rows[2]))
    return sum((-1)**i * a * det([r[:i] + r[i+1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]))


def factors(rows, width):
    """Nonzero Smith factors by determinantal divisors."""
    last = 1
    ans = []
    for j in range(1, min(len(rows), width) + 1):
        d = 0
        for rs in combinations(rows, j):
            for ix in combinations(range(width), j):
                d = gcd(d, det([tuple(r[i] for i in ix) for r in rs]))
                if d == 1:
                    break
            if d == 1:
                break
        if not d:
            break
        assert d % last == 0
        ans.append(d // last)
        last = d
    return ans


def ker_size(rows, width, n):
    ds = factors(rows, width)
    value = n**(width - len(ds)) * prod(gcd(n, z) for z in ds)
    if n <= 4:
        assert value == sum(all(dot(r, x) % n == 0 for r in rows)
                            for x in product(range(n), repeat=width))
    return value


def primitive_classes(m, n):
    units = [i for i in range(n) if gcd(i, n) == 1]
    for v in product(range(n), repeat=m):
        if gcd(n, *v) == 1 and v == min(tuple(i*x % n for x in v) for i in units):
            yield v


def equations(v, d):
    m = len(v)
    if d == m - 1 and d > 1:
        return [v]
    assert d == 1
    return [tuple((v[i] if s == j else -v[j] if s == i else 0)
                  for s in range(m)) for i, j in combinations(range(m), 2)]


def lattice(m, d, n, v):
    """Select a basis by minimum successive exterior volumes.

    For m <= 3 the centered representatives and shifts below contain
    reduced lifts. Each projected minimum is <= n. Nearest-plane rounding
    in the earlier directions gives squared norm <= (1+(m-1)/4)*n^2.
    We also verify membership, the full index and the required ratios.
    """
    rel = equations(v, d)
    if d == 1:
        reps = [tuple(t*x % n for x in v) for t in range(n)]
    else:
        reps = [r for r in product(range(n), repeat=m) if dot(r, v) % n == 0]
    assert len(reps) == n**d
    pool = []
    for r in reps:
        centered = [x if 2*x <= n else x-n for x in r]
        for w in product(*[(x-n, x, x+n) for x in centered]):
            if any(w):
                pool.append(w)
    g = min(pool, key=lambda w: (dot(w, w), w))
    volumes = [1, dot(g, g)]
    if m == 2:
        b = min((w for w in pool if det([g, w])),
                key=lambda w: (abs(det([g, w])), w))
        basis = [g, b]
    else:
        area, b, normal = min((dot(u, u), w, u) for w in pool
                              if any(u := cross(g, w)))
        volumes.append(area)
        c = min((w for w in pool if dot(w, normal)),
                key=lambda w: (abs(dot(w, normal)), w))
        basis = [g, b, c]
    assert all(dot(row, w) % n == 0 for row in rel for w in basis)
    assert abs(det(basis)) == n**(m-d)
    volumes.append(det(basis)**2)
    lengths = [F(b, a) for a, b in zip(volumes, volumes[1:])]
    assert all(F(0) < x <= n*n for x in lengths)
    assert all(4*y >= 3*x for x, y in zip(lengths, lengths[1:]))
    flags = [equations(g, 1)]
    if m == 3:
        flags.append([normal])
    return rel, flags, volumes, lengths


def identity(n):
    return [tuple(int(i == j) for j in range(n)) for i in range(n)]


def models():
    # Stacked integral frames by output row. The listed polygon heights
    # are numerators with denominator k, justified in the note or below.
    i2, i3 = identity(2), identity(3)
    c = [(0, 2), (1, 0)]
    z = [(0, 0), (0, 0)]
    yield "quadratic", [i2, c], [0, 1, 2]
    yield "split", [i3, [(0, 0, 0), (0, 0, 0), (0, 0, 1)]], [0, 2, 3]
    yield "vertical", [[(0,)], [(1,)]], [0, 1, 1]
    yield "plane", [[(1, 0)], [(2, 1)], [(3, 1)]], [0, 1, 2, 2]
    yield "tie", [i2, [(0, 4), (2, 0)], z], [0, 1, 2, 2]
    yield "cubic", [i3, [(0, 0, 2), (1, 0, 0), (0, 1, 0)],
                    [(0, 2, 0), (0, 0, 2), (1, 0, 0)]], [0, 1, 2, 3]
    # The two atoms give the plane (e1,e2) and the line e3 respectively.
    # Their intersections with a rational V have dimensions adding to <= dim V.
    yield "fractional", [[(1, 0, 0), (0, 0, 0)], [(0, 1, 0), (0, 0, 0)],
                         [(0, 0, 0), (0, 0, 1)]], [0, 1, 2, 3]
    # First two rows carry an irreducible graph, the third is free.
    # A rational line meets in rank at most 1, attained by e3. A rational
    # plane has reading 1 as well (any nonzero rational row has full image).
    yield "graph+row", [[(1, 0, 0, 0), (0, 1, 0, 0)],
                        [(0, 2, 0, 0), (1, 0, 0, 0)],
                        [(0, 0, 1, 0), (0, 0, 0, 1)]], [0, 2, 3, 4]


def on_frame(rel, blocks):
    k, s = len(blocks[0]), len(blocks[0][0])
    return [tuple(sum(a*b[i][j] for a, b in zip(row, blocks)) for j in range(s))
            for row in rel for i in range(k)]


def flag_checks():
    tests = certificates = decoded = contacts = 0
    spaces = list(models())
    for m, moduli in [(2, (2, 3, 4, 6, 7, 8, 9, 12, 14, 25, 49)),
                      (3, (2, 3, 4, 5, 6, 7, 8, 9, 10, 12))]:
        cases = []
        for name, blocks, y in spaces:
            if len(blocks) != m:
                continue
            frame = sum(blocks, [])
            k, s = len(blocks[0]), len(frame[0])
            assert factors(frame, s) == [1]*s and y[-1] == s
            gram = det([[dot(a, b) for b in zip(*frame)] for a in zip(*frame)])
            price = gram * F(4, 3)**(k*(m*m//4))
            cases.append((name, blocks, y, k, s, gram, price))
        for n in moduli:
            for d in range(1, m):
                best = {case[0]: 0 for case in cases}
                for v in primitive_classes(m, n):
                    rel, flags, vols, norms = lattice(m, d, n, v)
                    tests += 1
                    for name, blocks, y, k, s, gram, price in cases:
                        contacts += 1
                        size = ker_size(on_frame(rel, blocks), s, n)
                        best[name] = max(best[name], size)
                        ts = [0] + [s - len(factors(on_frame(f, blocks), s))
                                    for f in flags] + [s]
                        assert all(t <= p for t, p in zip(ts, y))
                        # (3), then (4) with all interior slope drops.
                        assert size**2 * prod(q**(b-a) for q, a, b in
                                              zip(norms, ts, ts[1:])) <= gram*n**(2*s)
                        lhs = size**2
                        for j in range(1, m):
                            drop = 2*y[j] - y[j-1] - y[j+1]
                            slack = F(vols[j], n**(2*max(0, j-d)))
                            assert drop >= 0 and slack >= 1
                            lhs *= slack**drop
                        assert lhs <= price*n**(2*y[d])
                        gap = 2*y[d] - y[d-1] - y[d+1]
                        if gap and size >= n**y[d] and n**gap > price:
                            certificates += 1
                            assert ts[d] == y[d]
                        if s == k*d and price*n**(2*s) < size**2*n**k:
                            decoded += 1
                            assert 2*ts[d] > 2*s-k
                            assert n**(2*(s-ts[d])) * size**2 <= price*n**(2*s)
                            assert vols[d]**k * size**2 <= price*n**(2*s)
                        if name == "split":
                            assert size * (n // gcd(n, v[1])) <= n**2
                        if name == "vertical":
                            assert size * (n // gcd(n, v[0])) == n
                for name, _, y, *_ in cases:
                    if 2*y[d] > y[d-1] + y[d+1]:
                        assert best[name] >= n**y[d]
    print("lattices", tests, "contacts", contacts, "corner certificates",
          certificates, "near-full tests", decoded)


def fresh_checks():
    cases = readings = extra = lost = visible = 0
    rows = list(product(range(-1, 2), range(-1, 2), range(-2, 3)))
    for u, v in product(rows, repeat=2):
        x, y, z = cross(u, v)
        if not (x or y):
            continue
        cases += 1
        da = gcd(x, y, z)
        g = gcd(x, y) // da
        b, a = x // (da*g), y // (da*g)
        assert prod(factors([u, v], 3)) == da
        assert abs(det([u[1:], v[1:]])) == da*g*abs(b)
        assert (da*g)**2 * (a*a+b*b) <= x*x + y*y + z*z
        for n in (2, 3, 4, 6):
            fresh = {(w[0], w[1]) for w in product(range(n), repeat=3)
                     if dot(u, w) % n == dot(v, w) % n == 0}
            pure = {(i*b % n, i*a % n) for i in range(n)}
            actual = {(i*g*b % n, i*g*a % n) for i in range(n)}
            assert actual <= fresh & pure
            assert len(pure) <= g * len(actual) and len(fresh) <= da * len(actual)
            extra += int(len(fresh) > len(actual))
            lost += int(len(pure) > len(actual))
            if n < 6 and len(fresh) == n and n > gcd(da, n):
                vals = [t for j, t in fresh if j == 1]
                if vals:
                    assert len(vals) == 1 and gcd(b, n) == 1
                    assert (a-b*vals[0]) % (n//gcd(n, da)) == 0
                    visible += 1
            for q in primitive_classes(2, n):
                line = {(i*q[0] % n, i*q[1] % n) for i in range(n)}
                r, s = len(fresh & line), len(pure & line)
                assert r <= da*s and s <= g*r
                readings += 1
    assert extra and lost and visible
    print("fresh frames", cases, "line tests", readings, "extra", extra, "lost", lost, "visible graphs", visible)


def polygon_controls():
    # Pure summation-by-parts check. Normalize T to 1 and choose the
    # smallest nonnegative adjacent loss k for each synthetic profile.
    # No realizability of these rational profiles is assumed.
    count = near = 0
    for m in range(2, 5):
        for raw in product(range(4), repeat=m):
            x = [F(i, 2) for i in raw]
            d = sum(raw)//2
            X = [sum(x[:j]) for j in range(m+1)]
            if not (0 < d < m and X[m] == d and all(z <= j for j, z in enumerate(X))):
                continue
            k = max([0] + [b-a for a, b in zip(x, x[1:])])
            cost = (m*m//4)*k
            for nums in product(range(3), repeat=m):
                count += 1
                t = [F(sum(nums[:i]), 2) for i in range(m+1)]
                Q = [max([t[i]]+[((b-i)*t[a]+(i-a)*t[b])/(b-a)
                                  for a in range(i) for b in range(i+1, m+1)])
                     for i in range(m+1)]
                penalty = sum((2*Q[i]-Q[i-1]-Q[i+1])*(min(i,d)-X[i])
                              for i in range(1,m))
                c = sum((t[i+1]-t[i])*x[i] for i in range(m))
                assert 0 <= penalty and c + penalty <= Q[d] + cost
                budget = d + cost - c
                if t[-1] == d and budget < F(1,2):
                    near += 1
                    assert t[d] == Q[d] and max(d-t[d], d-X[d]) <= budget
    assert near
    print("abstract profiles", count, "near-full profiles", near)


def controls():
    a, n = 3, 7
    for h in range(1, 13):
        assert n == 7**h and (a*a - 2) % n == 0
        assert ker_size([(-a, 2), (1, -a)], 2, n) == n
        choices = [a+i*n for i in range(7) if ((a+i*n)**2 - 2) % (7*n) == 0]
        assert len(choices) == 1
        a, n = choices[0], 7*n
        two = 2**h
        alternate = [(0, -two//2, 1)]
        tie = next(blocks for name, blocks, _ in models() if name == "tie")
        assert (two//2) % two and ker_size(on_frame(alternate, tie), 2, two) == two**2
    assert all((a*a - 2*b*b) % 3 for b, a in primitive_classes(2, 3))
    # A whole family without a rational line of positive mass.
    lifts = 0
    for m in range(2, 9):
        t = (2*m)**m//2-1
        p = 3
        while p*p <= t and t % p:
            p += 2
        if p*p > t:
            p = t
        assert t % p == 0 and gcd(p, 2*m) == 1
        a, n = 2*m % p, p
        for _ in range(8):
            assert (a**m-2) % n == 0
            v = [pow(a, m-1-i, n) for i in range(m)]
            assert v[-1] == 1
            assert all((x-a*y) % n == 0 for x, y in zip([2*v[-1]]+v[:-1], v))
            digit = -((a**m-2)//n) * pow(m*a**(m-1), -1, p) % p
            a, n = a+n*digit, n*p
            lifts += 1
    assert lifts == 56
    print("companion solutions", lifts, "in dimensions 2..8")
    # The input index 1+n! is unbounded but invisible on its own menu.
    for i in range(2, 15):
        c, d = 1+factorial(i), 1+factorial(i+1)
        assert gcd(c, factorial(i)**4) == 1
        assert lcm(c, d) <= 3 * factorial(i)**4
    # Successive rational slopes with compatible local records.
    n, beta, prev_b, prev_a = 2, 0, 1, 0
    for i in range(1, 8):
        b = 1+i*(i+1)*n
        a = beta + ((b//2-beta)//n + (i % 2))*n
        assert (2*a > b) == bool(i % 2) and 0 < abs(2*a-b) <= 2*n
        h = gcd(a, b)
        a, b = a//h, b//h
        nn = (i+1)*n**(i+1)
        assert nn % factorial(i+1) == 0 and gcd(b, nn) == 1
        new_beta = a * pow(b, -1, nn) % nn
        assert new_beta % n == beta
        common = lcm(b, prev_b)
        difference = (common//b)*a - (common//prev_b)*prev_a
        assert difference and difference % n == 0
        n, beta, prev_b, prev_a = nn, new_beta, b, a
    # Hidden-witness family, taking w=0 and y=Bz directly.
    for i in range(1, 6):
        B = 2**i
        for n in (B, 3, 5, 7, 9):
            points = {(x, (B*z) % n) for x, z in product(range(n), repeat=2)
                      if B*(2*B*z-x) % n == 0}
            assert points == {(x, 0 if n == B else x*pow(2, -1, n) % n)
                              for x in range(n)}
    print("root and tie depths 12, growing indices 13, nested transitions 7, masked tests 25")


if __name__ == "__main__":
    flag_checks()
    fresh_checks()
    polygon_controls()
    controls()
    print("OK")
