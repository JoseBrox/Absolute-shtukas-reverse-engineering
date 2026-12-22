"""Exact controls for When repeated word equations recover an integral graph.

Proposed by @artuskg (AI-assisted research). CPython 3.12, standard library.
Finite checks only. The article proves the statements with unbounded quantifiers.
"""
from itertools import product
from math import factorial, gcd, lcm


if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def compose(r, s):
    """Apply r, then s. A tuple of bit sets represents a finite relation."""
    result = []
    for row in r:
        union = 0
        for i in bits(row):
            union |= s[i]
        result.append(union)
    return tuple(result)


def op(r):
    rows = [0] * len(r)
    for i, row in enumerate(r):
        for j in bits(row):
            rows[j] |= 1 << i
    return tuple(rows)


def profile(r):
    domain = sum(1 << x for x, row in enumerate(r) if row)
    kernel = sum(1 << x for x, row in enumerate(r) if row & 1)
    image = 0
    for row in r:
        image |= row
    return domain, kernel, image, r[0]


def transient(r, limit):
    """Find the first repetition of the entire relation, using no slope formula."""
    current = tuple(1 << i for i in range(len(r)))
    visited, profiles = {}, []
    while current not in visited:
        visited[current] = len(visited)
        profiles.append(profile(current))
        current = compose(current, r)
    first = visited[current]
    profiles.append(profile(current))
    stable = next(i for i in range(len(visited)) if profiles[i] == profiles[i+1])
    assert stable == first <= limit
    for col in (0, 2):
        sizes = [profile_at_n[col].bit_count() for profile_at_n in profiles]
        losses = [x//y for x, y in zip(sizes, sizes[1:])]
        assert all(x % y == 0 for x, y in zip(sizes, sizes[1:]))
        assert all(x % y == 0 for x, y in zip(losses, losses[1:]))
    return first, len(visited) - first


def finite_relations(p, h, d):
    """All subgroups by adjoining one generator at a time, no classification."""
    q = p**h
    points = list(product(range(q), repeat=d))
    n = len(points)
    vectors = [x + y for x in points for y in points]
    ix = {v: i for i, v in enumerate(vectors)}
    add = [[ix[tuple((a+b) % q for a, b in zip(x, y))] for y in vectors]
           for x in vectors]
    perp = [sum(1 << j for j, w in enumerate(vectors)
                if sum(u*v for u, v in zip(x[:d], w[:d])) % q ==
                sum(u*v for u, v in zip(x[d:], w[d:])) % q)
            for x in vectors]
    full = (1 << (n*n)) - 1
    row = (1 << n) - 1

    def rows(mask):
        return tuple((mask >> (i*n)) & row for i in range(n))

    # Every generator in the same cyclic extension gives the same next group.
    seen, stack = {1}, [(1, full)]
    worst = periods = 0
    while stack:
        group, dual = stack.pop()
        assert group.bit_count() * dual.bit_count() == n*n
        r, s = rows(group), rows(dual)
        t, k = transient(r, d*h)
        assert transient(s, d*h) == (t, k) == transient(op(r), d*h)
        worst = max(t, worst)
        periods = max(k, periods)
        # Independently annihilate the square using all of its pairs.
        dual_square = full
        for i, mask in enumerate(compose(r, r)):
            for j in bits(mask):
                dual_square &= perp[i*n+j]
        assert rows(dual_square) == compose(s, s)
        candidates = full ^ group
        while candidates:
            a = (candidates & -candidates).bit_length() - 1
            ext = group
            u = a
            while not group >> u & 1:
                ext |= sum(1 << add[u][i] for i in bits(group))
                u = add[u][a]
            # Over a nonfield, non-generating cosets must still be tried.
            candidates &= ~sum(1 << add[a][i] for i in bits(group))
            if ext not in seen:
                seen.add(ext)
                stack.append((ext, dual & perp[a]))
    assert worst == d*h
    return len(seen), worst, periods


def all_small_relations():
    counts = []
    for p, h, d in [(2, 1, 1), (2, 1, 2), (2, 1, 3), (3, 1, 2),
                    (2, 2, 1), (2, 3, 1), (3, 2, 1), (2, 2, 2)]:
        count, _, _ = finite_relations(p, h, d)
        counts.append(count)
    print("finite relations", counts, "total", sum(counts))


def mv(a, v):
    x, y = v
    return a[0]*x+a[1]*y, a[2]*x+a[3]*y


def tr(a):
    return a[0], a[2], a[1], a[3]


def mm(a, b):
    x, z = mv(a, (b[0], b[2]))
    y, w = mv(a, (b[1], b[3]))
    return x, y, z, w


I = (1, 0, 0, 1)


def finite_table(q, a, s):
    """Solve s(y-Ax)=0 directly for each x and y modulo q."""
    pts = list(product(range(q), repeat=2))
    def image(x):
        u, v = mv(a, x)
        return sum(1 << j for j, (y, z) in enumerate(pts)
                   if s*(u-y) % q == s*(v-z) % q == 0)
    return tuple(image(x) for x in pts)


def rates():
    # A companion block can have a nonintegral valuation. A Jordan
    # block can have a nonconstant periodic correction to the slope.
    cases = 0
    for p in (2, 3, 5):
        for k in (1, 2, 3, 5):
            a = (0, 1, p**k, 0)
            b = (p, 1, 0, p)
            for h in range(1, 33):
                q = p**h
                r, t = I, I
                first = second = None
                for n in range(1, 2*h+2):
                    r, t = mm(a, r), mm(b, t)
                    if first is None and all(u % q == 0 for u in r):
                        first = n
                    if second is None and all(u % q == 0 for u in t):
                        second = n
                assert first == 2*((h+k-1)//k)
                assert second == h + int(h % p != 0)
                cases += 1
    hidden = 0
    for p, h in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)):
        q = p**h
        for k in (1, 2, 3):
            for s in range(h+1):
                r = finite_table(q, (0, 1, p**k, 0), p**s)
                target = max(1, 2*((h-s+k-1)//k))
                assert transient(r, 2*h) == transient(op(r), 2*h) == (target, 1)
                # Distinct test with a quantified, nonunique input witness.
                one = tuple(1 << (p**k*x % q) if x % p**s == 0 else 0
                            for x in range(q))
                assert transient(one, h) == (max(1, (h-s+k-1)//k), 1)
                hidden += 1
    print("matrix rate pairs", cases, "pairs of restricted tests", hidden)


def det2(a):
    return a[0]*a[3] - a[1]*a[2]


def row_kernel(r, s, q):
    """Basis columns for r*x + s*y = 0 mod q, via ordinary Bezout."""
    if not (r or s):
        return I
    a, b, c, d = 1, 0, 0, 1
    while s:
        m = r // s
        r, s, a, b, c, d = s, r-m*s, c, d, a-m*c, b-m*d
    scale = q // gcd(r, q)
    return scale*a, c, scale*b, d


def price():
    """Whole integral domains. One step has q | x[0] and A*x = a*y."""
    cases = 0
    for a in (1, 2, 3, 5):
        for q in (1, 2, 5, 9):
            for mat in [(3, -4, 4, 3), (1, 2, -2, 1), (2, 1, 0, 2),
                        (1, 1, 0, 25), (2, -1, -2, -4), (0, 3, 5, 0),
                        (4, 1, 6, 9), (-7, 8, 9, -11)]:
                trc = mat[0]+mat[3]
                content = gcd(a*a, a*trc, det2(mat))
                lead, const = a*a // content, abs(det2(mat)) // content
                first = (q, 0, 0, 1)
                lattice = I
                power, old_image = I, I
                losses, reverse = [], []
                for n in range(1, 11):
                    x, y, z, t = lattice
                    adj = (t, -y, -z, x)
                    modulus = a * abs(det2(lattice))
                    test = mm(mm(adj, mat), first)
                    rest = row_kernel(test[0], test[1], modulus)
                    test2 = mm(test, rest)
                    rest = mm(rest, row_kernel(test2[2], test2[3], modulus))
                    nxt = mm(first, rest)
                    assert all(u % modulus == 0 for u in mm(test, rest))
                    # Independent index from the maximal minors of
                    # [test | modulus*I] (index of the image modulo modulus).
                    image_size = modulus**2 // gcd(
                        det2(test), modulus**2, *(modulus*u for u in test))
                    assert abs(det2(nxt)) == q*image_size
                    assert all(u % abs(det2(lattice)) == 0 for u in mm(adj, nxt))
                    losses.append(abs(det2(nxt)) // abs(det2(lattice)))
                    power = mm(mat, power)
                    output = mm(power, nxt)
                    assert all(u % a**n == 0 for u in output)
                    output = tuple(u // a**n for u in output)
                    x, y, z, t = old_image
                    assert all(u % abs(det2(old_image)) == 0
                               for u in mm((t, -y, -z, x), output))
                    reverse.append(abs(det2(output)) // abs(det2(old_image)))
                    lattice, old_image = nxt, output
                for sequence in (losses, reverse):
                    assert all(r % s == 0 for r, s in zip(sequence, sequence[1:]))
                assert (losses[-1], reverse[-1]) == (lead, const)
                cases += 1
    print("integer domain chains", cases)


def delayed():
    count = 0
    for p, max_h in ((2, 6), (3, 4), (5, 2), (7, 2)):
        for h in range(1, max_h+1):
            q = p**h
            for depth in range(1, 9):
                multiples = {p**depth*z % q for z in range(q)}

                def power(n):
                    return tuple(sum(1 << y for y in range(q)
                                     if (x-p**n*y) % q in multiples)
                                 for x in range(q))

                r = power(1)
                assert transient(r, h) == (min(h, depth), 1)
                cur = tuple(1 << i for i in range(q))
                for n in range(1, 10):
                    cur = compose(cur, r)
                    assert cur == power(n)
                    assert profile(cur)[0].bit_count() == q // p**min(n, h, depth)
                    count += 1
    print("delayed domain powers", count)


def rotation():
    d = (2, -1, 1, 2)
    w = I
    for n in range(1, 81):
        w = mm(w, d)
        assert mm(tr(w), w) == (5**n, 0, 0, 5**n)
        assert gcd(w[0], w[2], 5**n) == 1
        assert mv(tr(w), (w[0], w[2])) == (5**n, 0)
        assert gcd(w[0], w[1], w[2], w[3]) == 1

    windows = boundary_pairs = 0
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27):
        pts = list(product(range(q), repeat=2))
        def image(a, v):
            x, y = mv(a, v)
            return x % q, y % q

        def formula(a):
            return {(image(tr(a), z), image(a, z)) for z in pts}

        one = formula(d)
        step = {}
        for x, y in one:
            step.setdefault(x, set()).add(y)
        # Dual from the original transposed one-step constraints.
        dual_step = {(u, v) for u in pts for v in pts
                     if image(d, u) == image(tr(d), v)}
        assert dual_step == one
        curr = {(v, v) for v in pts}
        w = I
        for n in range(1, 7):
            w = mm(w, d)
            # Fresh existential composition using actual middle states.
            curr = {(x, z) for x, y in curr for z in step.get(y, ())}
            assert curr == formula(w) and len(curr) == q*q
            # Contract one axis and, separately, its opposite.
            j = {x[0] for x, y in curr if x[1] == 0}
            opp = {u[0] for u, v in curr if v == (0, 0)}
            assert j == {5**n*i % q for i in range(q)}
            assert opp == {u for u in range(q) if all(u*x % q == 0 for x in j)}
            obs = {(x, y) for x, y in pts if (y-x) % q in j and (y+x) % q in opp}
            adj = {((-a-b) % q, (-a+b) % q) for a in opp for b in j}
            assert adj == obs and len(obs) == q
            assert all((x*u-y*v) % q == 0 for x, y in obs for u, v in obs)
            if gcd(5, q) == 1:
                assert obs == {(x, -x % q) for x in range(q)}
            elif 5**n % q == 0:
                assert obs == {(x, x) for x in range(q)}
            else:
                assert len({x for x, y in obs}) < q
            assert {(5**n*x % q, -5**n*x % q) for x in range(q)} <= obs
            boundary_pairs += len(obs)
            windows += 1
    print("rotation powers", 80, "windows", windows, "reported pairs", boundary_pairs)


def moving():
    # A fixed unipotent step, one exceptional integer rank, infinitely
    # repeated modular rank drops. Direct checks use only exact integers.
    count = 0
    for a in (1, 3, 6, 13):
        for q in (2, 3, 4, 5, 7, 8, 9):
            states = [(0, z) for z in range(q)]
            generator = (0, 1)
            for n in range(a+2*q+1):
                # Impose the terminal row on the propagated Z-generator.
                u, v = generator
                raw = {v*t % q for t in range(q) if (u-a*v)*t == 0}
                assert raw == (set(range(q)) if n == a else {0})
                generator = u+v, v
                diffs = {z for w, z in states if (w-a*z) % q == 0}
                assert raw <= diffs
                assert len(diffs) == gcd(q, n-a)
                assert (len(diffs) == q) == ((n-a) % q == 0)
                states = [((w+z) % q, z) for w, z in states]
                count += 1

    # Hidden swap, hidden symmetric shear factor, pair swap. Every
    # prefix is observed, including the halfway states in the hidden pair.
    def swap_hidden(x, y, z, w):
        return x, y, w, z

    def symmetric(x, y, z, w):
        return x, y, z+w, z

    def swap_pairs(x, y, z, w):
        return z, w, x, y

    standard = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    for opn in (swap_hidden, symmetric, swap_pairs):
        matrix = [opn(*e) for e in standard]
        assert matrix == list(zip(*matrix))
        assert abs(det4(matrix)) == 1

    point = (1, 1, 1, 1)
    total, swaps, menu = 0, 0, 1
    for n in range(1, 9):
        target = 1 + factorial(n)
        while point[2] < target:
            before = point
            for opn in (swap_hidden, symmetric):
                point = opn(*point)
                total += 1
                assert point[:2] == before[:2]
                assert point[1] == 1 and (point[0]-1) % menu == 0
            assert point[2] == before[2]+1 and point[3] == 1
        old = point[0]
        point = swap_pairs(*point)
        total += 1
        swaps += 1
        assert point[:2] == (target, 1)
        assert lcm(point[0], old) > n*menu
        menu = factorial(n)
        assert (point[0]-1) % menu == 0
    print("unipotent windows", count, "visible prefixes", total, "pair swaps", swaps)


def recurrent():
    # First 8192 letters of the Thue-Morse word. Search for nonzero
    # identity returns followed by the same first 24 letters.
    word = "0"
    for _ in range(13):
        word += word.translate(str.maketrans("01", "10"))
    letters = {"0": (0, 1, 1, 0), "1": (1, 1, 1, 0)}
    returns = []
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 16, 27):
        products = [I]
        for a in word:
            products.append(tuple(x % q for x in mm(letters[a], products[-1])))
        hits = [i for i, g in enumerate(products)
                if i and g == I and word.startswith(word[:24], i)]
        assert len(hits) >= 3
        for i in hits:
            assert products[i:i+25] == products[:25]
        returns.append(hits[0])
    print("first returns", returns)


def det4(a):
    from itertools import permutations
    from math import prod
    return sum((-1)**sum(i > j for t, j in enumerate(perm) for i in perm[:t]) *
               prod(a[i][j] for i, j in enumerate(perm))
               for perm in permutations(range(4)))


if __name__ == "__main__":
    all_small_relations()
    rates()
    delayed()
    price()
    rotation()
    moving()
    recurrent()
    print("OK")
