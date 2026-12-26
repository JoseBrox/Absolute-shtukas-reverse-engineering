"""Exact finite checks for deciding fresh recovery for dependent channels.

Proposed by @artuskg (AI-assisted research), F0.7a / F0.7b.
Standard library only. Starts from the marked triple and integral gauge of §1.
No network, file inputs, downloaded code, or formal proof assistant.
"""
from itertools import combinations, permutations, product
from math import gcd


def val(n, p):
    """Only for nonzero integers."""
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def projection(rows, modulus, keep=0):
    """Generator of the input ideal after projecting homogeneous congruences.

    Modulus is a prime power. In one column, normalize a least-valuation
    pivot to d dividing modulus. Eliminate the column elsewhere. On deleting
    the pivot, retain its remainder times modulus/d to enforce solvability.
    """
    numbers = {}
    columns = {}
    serial = 0

    def add(row):
        nonlocal serial
        row = {j: c % modulus for j, c in row.items() if c % modulus}
        if row:
            numbers[serial] = row
            for j in row:
                columns.setdefault(j, set()).add(serial)
            serial += 1

    def pop(i):
        row = numbers.pop(i)
        for j in row:
            columns[j].remove(i)
        return row

    for row in rows:
        add(row)
    # Descending creation order keeps the marked step variables local.
    for j in sorted(columns, reverse=True):
        if j == keep or not columns[j]:
            continue
        key = min(columns[j], key=lambda i: (gcd(numbers[i][j], modulus),
                                             len(numbers[i]), i))
        pivot = pop(key)
        d = gcd(pivot[j], modulus)
        scale = pow(pivot.pop(j) // d, -1, modulus)
        pivot = {a: c * scale % modulus for a, c in pivot.items()}
        for i in tuple(columns[j]):
            row = pop(i)
            c = row.pop(j)
            assert c % d == 0
            for a, b in pivot.items():
                row[a] = row.get(a, 0) - (c // d) * b
            add(row)
        if d > 1:
            add({a: (modulus // d) * c for a, c in pivot.items()})
        assert not columns[j]
    assert all(set(row) == {keep} for row in numbers.values())
    return modulus // gcd(modulus, *(row[keep] for row in numbers.values()))


def brute_projection():
    total = 0
    for m in (2, 3, 4, 5, 8, 9):
        for a, b, c, d in product(range(-2, 3), repeat=4):
            gen = projection([{0: a, 1: b}, {0: c, 1: d}], m)
            brute = {x for x, y in product(range(m), repeat=2)
                     if (a*x + b*y) % m == 0 and (c*x + d*y) % m == 0}
            assert brute == set(range(0, m, gen))
            total += 1
    print("Modular projection |", total, "exhaustive comparisons")


def moving():
    both = hidden = bad = 0
    for a, b, c, d, e, f in product(range(-2, 3), repeat=6):
        # Readings ax+by+cu, dx+ey+fu. Image into the two row values.
        passes = (a*f == c*d and b*f == c*e if (c or f)
                  else not (a or b or d or e))
        singles = (c or not (a or b)) and (f or not (d or e))
        both += bool(passes)
        hidden += bool(singles and not passes)
        # No nonzero minor can be divisible by 11 here.
        for p in (2, 3, 5, 11):
            image = {((c*u) % p, (f*u) % p) for u in range(p)}
            mod_pass = ((a % p, d % p) in image and (b % p, e % p) in image)
            if p == 11:
                assert mod_pass == passes
            elif mod_pass != passes:
                bad += 1
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        rows = [{1: 1, 2: -p}, {1: 1, 0: -1, 3: -p}]
        for q in (2, 3, 5, 7, 11, 13, 17, 19):
            assert projection(rows, q**4) == (p if p == q else 1)
    print("Moving primes | 15625 menus | simultaneous passes", both,
          "| singletons miss", hidden, "| small-prime discrepancies", bad)
    print("Moving scalar | 64 prime pairs at depth 4")


def partial_paths():
    universe = tuple(range(3))
    options = []
    for size in range(4):
        for src in combinations(universe, size):
            for tgt in permutations(universe, size):
                d = dict(zip(src, tgt))
                options.append(tuple(d.get(i, -1) for i in universe))

    def inverse(a):
        return tuple(a.index(i) if i in a else -1 for i in universe)

    def compose(a, b):
        return tuple(b[j] if j >= 0 else -1 for j in a)

    strict = links = 0
    for first, second in product(options, repeat=2):
        steps = {first, second, inverse(first), inverse(second)}
        paths = {universe}
        queue = [universe]
        while queue:
            f = queue.pop()
            for g in steps:
                h = compose(f, g)
                if h not in paths:
                    paths.add(h)
                    queue.append(h)
        k = [set.intersection(*({j for j in universe if f[j] >= 0}
                                 for f in paths if f[i] >= 0)) for i in universe]
        for i in universe:
            assert i in k[i] and all(k[j] <= k[i] for j in k[i])
        strict += any(k[j] < k[i] for i in universe for j in k[i])
        for f in paths:
            for i in universe:
                if f[i] >= 0:
                    assert {f[j] for j in k[i]} == k[f[i]]
                    links += 1
        for mask in range(8):
            active = {i for f in paths for i in universe
                      if f[i] >= 0 and mask & (1 << f[i])}
            assert all((i in active) == (f[i] in active)
                       for f in steps for i in universe if f[i] >= 0)
    print("Partial paths |", len(options)**2, "pairs | strict dependencies", strict,
          "| transported intersections", links)


def offsets_and_copies():
    # A mixed slice of the sum congruence z1+z2=z3 (mod 2).
    # With b=1, two low values 2u(a),2v(b), one high 2W(a,b),
    # (20) at k=0 asks for u+v=W mod 2. Both low values are even.
    def fits(w, n):
        for s in product(range(2), repeat=n):
            for t in product(range(2), repeat=n):
                if all((2*s[i] + 2*t[j] - 2*w[i*n+j]) % 4 == 0
                       for i in range(n) for j in range(n)):
                    return s, t
        return None

    def pull(w, n, left, right):
        return tuple(w[i*n + j] for i in left for j in right)

    def square(w, n):
        return all((w[i*n+j] - w[i*n] - w[j] + w[0]) % 2 == 0
                   for i, j in product(range(n), repeat=2))

    passed = 0
    for w in product(range(2), repeat=9):
        full = fits(w, 3) is not None
        small = all(fits(pull(w, 3, (0, i), (0, j)), 2) is not None
                    for i, j in product((1, 2), repeat=2))
        assert full == square(w, 3) == small
        passed += full

    # Use a single name set for both arguments. Repeated names are allowed.
    # Vary the additive constant on each subproblem before pulling back.
    n = 6
    w = tuple(3*i - j + 2*i*j + 11 for i, j in product(range(n), repeat=2))
    refs = tuple(range(1, n))
    total = [0]*(n*n)
    s, t = [0]*n, [0]*n
    weight = count = 0
    for z in range(3):
        for big in combinations(refs, z):
            for k in range(z+1):
                for small in combinations(big, k):
                    sub = (0,) + small
                    retraction = tuple(sub.index(i) if i in sub else 0 for i in range(n))
                    val = pull(w, n, sub, sub)
                    a, b = fits(val, len(sub))
                    # Noncanonical integral lifts, including negative signs.
                    sign = (-1)**(z-k)
                    for i, d in enumerate(retraction):
                        s[i] += sign * (a[d] + count)
                        t[i] += sign * (b[d] - count)
                    for i, x in enumerate(pull(val, len(sub), retraction, retraction)):
                        total[i] += sign * x
                    count += 1
                    weight += sign
    assert tuple(total) == w and weight == 1
    assert all((2*s[i]+2*t[j]-2*w[i*n+j]) % 4 == 0
               for i, j in product(range(n), repeat=2))
    for pos in range(n*n):
        bad = tuple(x + (j == pos) for j, x in enumerate(w))
        assert not square(bad, n)
        assert any(not square(pull(bad, n, sub, sub), len(sub))
                   for sub in ((0,) + pair for pair in combinations(refs, 2)))
    print("Mixed linear slice |", passed, "of 512 | signed terms", count,
          "| detected 36 one-bit faults")


def signed_interface():
    """A complete finite restriction of §8's elimination step.

    p=2,b=1,q=2, M: a+b=c mod 2, three separate unary coordinates.
    The low set is {1,-1}, the high set is twice {0,1,-1}.
    The sign acts separately on each low function and its output.
    """
    high = (0, 2, -2)
    low = (1, -1)
    cells = high + low
    tests = []
    for h in product(cells, repeat=3):
        if all(z in high for z in h):
            continue
        # Every mixed triple is tested at k=-1. If h lies in M, also
        # impose k=0, which gives even outputs and a sum mod 4.
        tests.append((tuple(cells.index(z) for z in h), sum(h) % 2 == 0))
    assert len(tests) == 98
    free, affine, linear = set(), set(), set()
    for w in product(range(2), repeat=9):
        # No equivariance restriction on the high arrays in this interface.
        highs = [tuple(2*x for x in w[3*i:3*i+3]) for i in range(3)]
        for v in product(range(4), repeat=3):
            out = [a+(u, -u) for a, u in zip(highs, v)]  # exact low lifts
            for (a, b, c), linked in tests:
                x, y, z = out[0][a], out[1][b], out[2][c]
                if (x+y-z) % 2 or (linked and
                                    (x % 2 or y % 2 or z % 2 or (x+y-z) % 4)):
                    break
            else:
                free.add(w)
                if v[:2] == (2, 0):
                    affine.add(w)
                if v[:2] == (0, 0):
                    linear.add(w)
    # Independent closed test by the equations with two low coordinates:
    # W_i = (v_j+v_k)/2 mod 2 is constant and the three bits sum to zero.
    predicted = {tuple(x for x in (a, b, a ^ b) for _ in high)
                 for a, b in product(range(2), repeat=2)}
    assert free == predicted
    assert affine == {w for w in free if w[6] == 1}
    assert linear == {w for w in free if w[6] == 0}
    for base in affine:
        assert {tuple(x ^ y for x, y in zip(w, base)) for w in linear} == affine
    print("Signed interface | 512 high arrays x 64 low lifts | mixed triples",
          len(tests), "| free, affine, homogeneous", len(free), len(affine), len(linear))


def dyadic():
    # x -> -x, on prefix d with affine tail -x+c. A cell stable under
    # the sign has an exact fixed point iff it contains zero in Z_2.
    checks = splits = 0
    for n in range(9):
        m = 1 << n
        for d in range(m):
            other = (-d) % m
            c = (-d-other)//m
            assert c in (0, -1)
            for h in (2, 3, 4):
                u = 1 << h
                for x in range(u):
                    y = (-x+c) % u
                    assert other + m*y == (-(d+m*x)) % (m*u)
                    if d == other and x == y and (d or x):
                        splits += 1
                        assert all((-v+c) % (2*u) != v for v in (x, x+u))
                    checks += 1

    def odd_cut(x, t):
        half = 1 << t
        residue = x % (2*half)
        return 0 if residue == half else (residue if residue < half
                                         else residue - 2*half)

    count = 0
    for t in range(1, 7):
        for n in range(t+3):
            m = 1 << n
            for d in range(m):
                f = odd_cut(d, t)
                fneg = odd_cut(-d, t)
                assert fneg == -f and (f-d) % (1 << t) == 0
                v = f % m
                e = (-v - fneg % m) // m
                c = (-d - (-d) % m) // m
                for bit in (0, 1):
                    x = d + bit*m
                    z = odd_cut(x, t)
                    assert z % m == v
                    w = (z-v)//m % 2
                    for a, digit, val_ in ((c, bit, x), (e, w, z % (2*m))):
                        new = (-digit+a-((-digit+a) % 2))//2
                        assert new == (-val_ - (-val_) % (2*m)) // (2*m)
                    count += 1
    print("Dyadic sign |", checks, "cells | extra splits", splits,
          "| paired carry updates", count)


def roundings():
    cases = 0
    for p, rho in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)):
        m = p**rho
        for y, a, b in product(range(m), range(m*m), range(m*m)):
            first = (y+a) % m - y
            # p^rho T((b-a)/p^rho) with t=rho.
            second = first + (b-a) % (m*m)
            pair = a % m, a % m + (b-a) % (m*m)
            unary = a % m, b % m
            assert all((x-a) % m == (z-b) % m == 0
                       for x, z in ((first, second), pair, unary))
            options = [(first, second), unary]
            if rho == 1:
                options.append((first, b % m))
            for k in range(-rho, rho+1):
                scale = p**max(k, 0)
                linked = p**(rho+k)
                if not (a % scale or b % scale or (a-b) % linked):
                    assert all(x % scale == z % scale == (z-x) % linked == 0
                               for x, z in options)
                # Arbitrary independent origins (y,y2) in split coordinates.
                # The second original-coordinate residue is encoded by b.
                y2, change = divmod(b, m)
                x0, x1 = (y+a) % m - y, (y2+change) % m - y2
                if a % scale == b % scale == 0:
                    assert x0 % scale == 0 and x1 % scale == 0
            cases += 1
    # Carry obstruction on the shortest interval connecting two levels.
    impossible = possible = 0
    for p in (2, 3, 5, 7):
        for rho in (1, 2, 3):
            m = p**rho
            residues = {p*a % m for a in range(1, m, p)}
            assert (0 in residues) == (rho == 1)
            possible += 0 in residues
            impossible += 0 not in residues
    print("Rounding |", cases, "residue triples | carry passes", possible,
          "| obstructions", impossible)


def marked_rows(p, rho, m, star):
    """Reduced marked presentation. Include scaled endpoint and slack rows.

    One variable per first-tag master gauge. Only tag one of the master
    copies enters (24). Tag two there can be set zero. All unused supported
    directions, b readings, and the j=1 star can be set zero. Keep both
    tags at the shared 0-readers and Z, and a free first-tag a at each
    target 4. Each copy's 0-match is retained even at seven.
    """
    N = 2*p**rho
    ell = val(N, p)
    e = val(126*N, p)
    q4 = -98
    rows, assignment = [], []

    def var(a):
        assignment.append(a)
        return len(assignment)-1

    def eq(*terms):
        row = {}
        for c, i in terms:
            row[i] = row.get(i, 0) + c
        rows.append(row)

    def triple(f, a):
        # D_2, D_4, D_6 coefficients in the common stable basis, b_0=0.
        return (-f+a, f, -a)

    def raw(key, a):
        return tuple(key*assignment[j] for j in a)

    def link(factor_f, fi, factor_a, ai, master):
        # q4*source_0 = 28*target_4 on the first tag of the raw reader.
        dup = var(assignment[master])
        eq((7, dup), (-7, master))
        eq((q4*factor_f, fi), (-28*q4, dup))
        assert (q4*factor_a*assignment[ai]) % 28 == 0
        a4 = var(q4*factor_a*assignment[ai] // 28)
        eq((q4*factor_a, ai), (-28, a4))
        src = triple(factor_f*assignment[fi], factor_a*assignment[ai])
        tgt = triple(q4*assignment[dup], assignment[a4])
        return tuple(q4*v-28*w for v, w in zip(src, tgt))

    x = var(1)
    origin = var(0)
    assert x == 0
    terminals = [var(N*p**n if n < m and (star == 0 or n == 0) else 0)
                 for n in range(m+1)]
    eq((7, terminals[-1]), (-7, origin))
    eq((126*N, x), (-126, terminals[0]), (126, origin), (-p**(e+1), var(0)))
    raw_errors = []
    for n in range(m):
        step = N*p**n
        power = p**(ell + val(28, p) + n)
        g = ([origin, terminals[n]]
             + [var(i*step if star == 0 else 0) for i in range(2, p)]
             + [terminals[n+1]])
        for i in range(p):
            last = n == m-1 and i == p-1
            d = (i*step, -(i*step // p**rho))
            left = ((i+1)*step, d[1])
            z = d
            if star == 1:
                d = z = (assignment[g[i]], 0)
                left = (assignment[g[i+1]], 0)
            elif last and rho == 1:
                left = (0, d[1]+step)
            elif last and p == 3:
                d = (-step, step // p**rho)
                left = (0, d[1])
                z = ((p-1)*step, d[1])
            f0 = [var(28*v) for v in left]
            a0 = [var(7*v) for v in d]
            zz = [var(v) for v in z]
            for tag in range(2):
                c = assignment[f0[tag]]-4*assignment[a0[tag]]
                assert c % power == 0
                eq((1, f0[tag]), (-4, a0[tag]), (-power, var(c//power)))
                eq((126, zz[tag]), (-18, a0[tag]))
            if star == 0:
                trip = tuple(triple(*pair) for pair in zip(raw(1, f0), raw(1, a0)))
                beta = tuple(u+p**rho*v for u, v in zip(*trip))
                assert beta == triple(28*step, 0)
                if i == 0:
                    base_f, base_a = f0, a0
                else:
                    for r, s in ((f0, base_f), (a0, base_a)):
                        eq((1, r[0]), (p**rho, r[1]), (-1, s[0]), (-p**rho, s[1]))
            raw_errors.extend(link(28, zz[0], 7, zz[0], g[i]))
            raw_errors.extend(link(1, f0[0], 1, a0[0], g[i+1]))
    errors = [sum(c*assignment[j] for j, c in row.items()) for row in rows]
    return rows, errors, raw_errors


def marked_witnesses():
    diagrams = depths = other = positive = negative = 0
    primes = (2, 3, 5, 7, 11)
    for p, rho, m, star in product(primes, range(1, 4), range(1, 6), (0, 1)):
        bound = val(2*p**rho, p) + m + max(val(28*98, p), val(126, p))
        rows, err, raw = marked_rows(p, rho, m, star)
        failure = star == 0 and rho >= 2
        if failure:
            assert min(val(x, p) for x in err if x) == bound
            assert all(x % p**bound == 0 for x in raw)
            assert any(raw) == (p != 3)
            negative += 1
        else:
            assert not any(err+raw)
            positive += 1
        for h in range(1, bound+3):
            actual = projection(rows, p**h)
            wanted = p if failure and h > bound else 1
            assert actual == wanted, (p, rho, m, star, h, actual, wanted)
            depths += 1
        for q in primes:
            if q != p:
                assert projection(rows, q**5) == 1
                other += 1
        diagrams += 1
    print("Marked projection |", diagrams, "diagrams |", depths,
          "local depths |", other, "other-prime checks")
    print("Substitutions |", positive, "integral controls |",
          negative, "last-depth witnesses")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    brute_projection()
    moving()
    partial_paths()
    offsets_and_copies()
    signed_interface()
    dyadic()
    roundings()
    marked_witnesses()
    print("PASS | finite checks under the stated marked hypotheses")
