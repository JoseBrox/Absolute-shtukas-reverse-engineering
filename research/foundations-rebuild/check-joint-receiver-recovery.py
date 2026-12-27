#!/usr/bin/env python3
"""Exact finite checks for Recovery under joint receiver equations, F0.7a / F0.7b.

Proposed by @artuskg (AI-assisted research). Standard library, no network.
Start from the marked inputs of section 1. This is not a proof checker.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd


def check(ok, *data):
    if not ok:
        raise AssertionError(data)


def rank(rows):
    """Rank over Q by forward elimination, with no numerical thresholds."""
    pivots = {}
    for row in rows:
        v = list(map(Q, row))
        for i in sorted(pivots):
            if v[i]:
                v = [a - v[i] * b for a, b in zip(v, pivots[i])]
        i = next((j for j, x in enumerate(v) if x), None)
        if i is not None:
            pivots[i] = [a / v[i] for a in v]
    return len(pivots)


def identity(d):
    return [tuple(int(i == j) for j in range(d)) for i in range(d)]


def mix(rows, coeff):
    check(len(rows) == len(coeff))
    return tuple(sum(a * b for a, b in zip(col, coeff)) for col in zip(*rows))


def matmul(a, b):
    return [mix(b, row) for row in a]


def pair_hull_dimension(forms):
    """One nonzero scalar form per slot, on a common parameter space."""
    equations = []
    basis = identity(len(forms))
    for i, row in enumerate(forms):
        check(any(row))
        pivot = next(k for k, x in enumerate(row) if x)
        for j, other in enumerate(forms[:i]):
            if rank((row, other)) == 1:
                equations.append(mix([basis[i], basis[j]], [other[pivot], -row[pivot]]))
    return len(forms) - rank(equations)


def rational_examples():
    unit = identity(2)
    total = passing = involutions_failing = 0
    for a, b, c, d in product(range(-3, 4), repeat=4):
        if a * d == b * c:
            continue
        matrix = [(a, b), (c, d)]
        dim = pair_hull_dimension(unit + matrix)
        check((dim == 2) == ((a == d == 0) or (b == c == 0)), matrix, dim)
        total += 1
        passing += dim == 2
        involutions_failing += dim > 2 and matmul(matrix, matrix) == unit
    example = [(3, 4), (-2, -3)]
    check(matmul(example, example) == unit and pair_hull_dimension(unit + example) == 4)
    print("Rational two-slot graphs | invertible", total, "pair-determined", passing,
          "failing involutions", involutions_failing)

    # Group four coordinate lines into two input slots and two output slots.
    # Each pair equation matches a common line of two slots.
    counts = defaultdict(int)
    for order in permutations(range(4)):
        slots = [(0, 1), (2, 3), order[:2], order[2:]]
        basis = identity(8)
        constraints = []
        for j, slot in enumerate(slots):
            for i, other in enumerate(slots[:j]):
                for line in set(slot) & set(other):
                    constraints.append(mix([basis[2*i+other.index(line)],
                                            basis[2*j+slot.index(line)]], [1, -1]))
        check(rank(constraints) == 4, order)
        counts[len(set(order[:2]) & {0, 1})] += 1
    check(counts == {0: 4, 1: 16, 2: 4}, counts)
    print("Grouped coordinate permutations | pair-determined", sum(counts.values()),
          "genuine split switches", counts[1])

    # Cosets of A=<e1>, B=<e2>, C=<e1+e2>. The equations on a centre
    # are y=0, x=0, x-y=1. Test all proper projections and the triple.
    rows = [(0, 1, 0), (1, 0, 0), (1, -1, 1)]
    check(rank(rows) == 3 and rank([r[:2] for r in rows]) == 2)
    for i in range(3):
        check(rank([r[:2] for j, r in enumerate(rows) if i != j]) == 2)
    h = [(1, 0), (0, -1)]
    j = [(1, -1), (0, -1)]
    check(matmul(h, h) == matmul(j, j) == unit)
    shear = matmul(j, h)
    v = unit
    for n in range(1, 101):
        v = matmul(shear, v)
        check(v == [(1, n), (0, 1)], n, v)
    print("Coset star | 3 feasible pairs, infeasible triple")
    print("Principal quotient | 2 involutions, shear powers 1..100")


def mixed_mark_certificate():
    # Slopes 0 and 1. Variables a, f0, U, V, H, T, T'. The last two
    # targets share 0 only. The rows keep both raw weights in each joint.
    rows = [
        (-18, 0, 126, 0, 0, 0, 0),
        (4*126-18, -126, 0, 126, 0, 0, 0),
        (0, 126, 0, 0, 0, -28*126, 0),
        (0, 0, 0, 0, 28*126, 0, -28*126),
        (0, 0, 0, 0, 0, 7, -7),
    ]
    # 126 (28 H - 27 U - V) vanishes over every ring, no cancellation.
    target = (0, 0, -27*126, -126, 28*126, 0, 0)
    check(mix(rows, [-27, -1, -1, 1, -4*126]) == target)
    check(rank(rows) == 5)
    for u, v in [(28, 0), (0, 28)]:
        h = (27*u+v)//28
        values = (7*u, 27*u+v, u, v, h, h, h)
        check(all(sum(a*b for a, b in zip(r, values)) == 0 for r in rows))
    check(pair_hull_dimension(identity(2) + [(Q(27, 28), Q(1, 28))]) == 3)
    print("Mixed 0 | exact 126 (28H - 27U - V) row certificate and 2 scaled lifts")


def projected_divisor(rows, m, external="x"):
    """Eliminate homogeneous linear rows over Z/m for m a prime power.

    At one column choose a pivot with least valuation, scale to d|m by
    a unit and clear the column in every other row. Projecting away this
    column leaves (m/d) times the pivot row on the remaining variables.
    The final constraints c*x=0 cut out multiples of m/gcd(m, all c).
    """
    data = {}
    occurrence = defaultdict(set)
    order = []
    serial = 0

    def put(row):
        nonlocal serial
        r = {c: v % m for c, v in row.items() if v % m}
        if r:
            serial += 1
            data[serial] = r
            for c in r:
                if c not in occurrence and c != external:
                    order.append(c)
                occurrence[c].add(serial)

    def take(i):
        r = data.pop(i)
        for c in r:
            occurrence[c].remove(i)
        return r

    for row in rows:
        put(row)
    for c in order:
        if not occurrence[c]:
            continue
        i = min(occurrence[c], key=lambda j: (gcd(m, data[j][c]), len(data[j]), j))
        u = take(i)
        d = gcd(m, u[c])
        unit_inv = pow(u[c]//d, -1, m)
        u = {col: (v * unit_inv) % m for col, v in u.items()}
        check(u[c] == d)
        for j in sorted(occurrence[c]):
            row = take(j)
            factor, remainder = divmod(row[c], d)
            check(remainder == 0)
            for col, v in u.items():
                row[col] = row.get(col, 0) - factor * v
            put(row)
        if d > 1:
            put({col: (m//d) * v for col, v in u.items()})
        check(not occurrence[c])
    check(all(set(r) == {external} for r in data.values()))
    return m // gcd(m, *(r[external] for r in data.values()))


def validate_elimination():
    count = 0
    # Compare all allowed x with explicit enumeration of the hidden variable.
    for m in [2, 4, 5, 8, 9]:
        for a, b, c, d in product(range(-2, 3), repeat=4):
            rows = [{"x": a, "u": b}, {"x": c, "u": d}]
            div = projected_divisor(rows, m)
            xs = {x for x, u in product(range(m), repeat=2)
                  if (a*x+b*u) % m == (c*x+d*u) % m == 0}
            check(xs == set(range(0, m, div)), m, rows, div, xs)
            count += 1
    # Includes a genuine two-step nonunit condition.
    for h in range(1, 12):
        m = 2**h
        check(projected_divisor([{"u": 2, "v": -1}, {"v": 2, "x": -1}], m)
              == gcd(4, m))
    print("Modular elimination |", count, "brute comparisons and 11 nonunit chains")


def switch_rows(p, r, n):
    """Construct (19)-(21) on marked projections with the origin subtracted.

    q1 and q4 both multiply each alpha equality. Both beta equalities
    give the same q1*q4 constraint up to sign. An occurrence uses
    unconstrained two-tag gauges U,V and two private slack coordinates.
    """
    w, t = 126, -98
    rows = []
    slot = {}

    def add(terms):
        row = defaultdict(int)
        for c, v in terms:
            if c is not None:
                row[c] += v
        rows.append(dict(row))

    def amp(k):
        return ("A", k) if k < n else None

    for k in range(n):
        a = [None, amp(k)] + [("a", k, j) for j in range(2, p)] + [amp(k+1)]
        d = ("D", k)
        for j in range(p):
            u1, u2, v1, v2, s1, s2 = slot[k, j] = [
                (name, k, j) for name in ("u1", "u2", "v1", "v2", "s1", "s2")]
            add([(s1, -p**(k+r)), (v1, w), (u1, -w)])
            add([(s2, -p**(k+r)), (v2, w), (u2, -w)])
            for q in [w, t]:
                add([(u1, q), (a[j], -q)])
                add([(v1, q), (a[j+1], -q)])
            add([(u1, w*t), (u2, w*t*p**r)])
            add([(v1, w*t), (v2, w*t*p**r), (d, -w*t)])
    add([("t", -p**(r+1)), (amp(0), -w), ("x", p**r)])
    return rows, slot


def verify_witness(rows, slot, p, r, n, mode):
    # mode "exact" for the pass, "multiple" for x=p, "fresh" for
    # x=1 at the last good level. Check every row including the slacks.
    m = p**(n+r) if mode == "fresh" else 0
    value = {"x": p if mode == "multiple" else 1, "t": int(mode == "multiple")}
    w = 126
    if mode != "multiple":
        z = pow(w, -1, m or p)
        if not m:
            check(r == 1)
            value["t"] = (1-w*z)//p
        for k in range(n if m else 1):
            step = p**(k+r)*z
            value["A", k] = value["D", k] = step
            a = [j*step for j in range(p+1)]
            if not m:
                a[-1] = 0
            for j in range(2, p):
                value["a", k, j] = a[j]
            for j in range(p):
                u1, u2 = a[j], -a[j]//p**r
                v1, v2 = a[j+1], (step-a[j+1])//p**r
                s1, s2 = (w*(v1-u1)//p**(k+r), w*(v2-u2)//p**(k+r))
                value.update(zip(slot[k, j], [u1, u2, v1, v2, s1, s2]))
    for row in rows:
        residual = sum(v * value.get(col, 0) for col, v in row.items())
        check((residual % m if m else residual) == 0, mode, p, r, n, row, residual)


def switch_tests():
    systems = levels = other = exact = fresh = 0
    for p, r, n in product((5, 11), (1, 2, 3), range(1, 6)):
        rows, slot = switch_rows(p, r, n)
        systems += 1
        verify_witness(rows, slot, p, r, n, "exact" if r == 1 else "multiple")
        exact += 1
        if r > 1:
            verify_witness(rows, slot, p, r, n, "fresh")
            fresh += 1
        for h in range(1, n+r+3):
            got = projected_divisor(rows, p**h)
            expected = 1 if (r == 1 or h <= n+r) else p
            check(got == expected, p, r, n, h, got)
            levels += 1
        for m in (2**5, 3**4, 7**4):
            check(projected_divisor(rows, m) == 1, p, r, n, m)
            other += 1
    print("Marked switch |", systems, "diagrams,", levels, "tested depths,",
          other, "other-prime checks")
    print("Witnesses |", exact, "integer,", fresh, "last full fresh depth")


def digit_system(p, h, orbits, links, negative, direct=False):
    """Exact fixed-resolution linear test on independent scalar channels.

    Each orbit also has a free copy with lattice Z_p. A link (i,j,a,b,r)
    has lattice (p^a x,p^b y), x=y mod p^r. The parameter X homogenizes
    the target identity. A unit X gives the test by rescaling. All exact
    signs are substituted, including forced zero at a dyadic midpoint.
    """
    depth = max([0]+[max(a, b)+r for _, _, a, b, r in links])
    sigma = max(1, depth + int(p == 2 and bool(negative)))
    check(h >= sigma)
    size = p**h
    precision = h + max([0]+[a+b+r for _, _, a, b, r in links])
    rows = []

    def term(i, x, c=1):
        x %= size
        if i in negative:
            if 2*x == size:
                return None, 0
            if 2*x > size:
                x, c = size-x, -c
        return ((i, x), c) if x else (None, 0)

    def require(terms, exponent):
        check(0 <= exponent <= precision)
        if exponent == 0:
            return
        row = defaultdict(int)
        for col, c in terms:
            if col is not None:
                row[col] += c * p**(precision-exponent)
        rows.append(dict(row))

    def diff(i, x, d, c=1):
        return [term(i, x+d, c), term(i, x, -c)]

    for i, x in product(range(orbits), range(size)):
        require([term(i, x), ("x", -x)], sigma)
        for k in range(1, h):
            require(diff(i, x, p**k), k)
    for i, j, a, b, r in links:
        for k in range(h):
            gens = [(p**(a+k), p**(b+k)), (0, p**(b+r+k))]
            if direct:
                # Entire finite antecedent p^k M + p^h Lambda.
                steps = {((c*u+d*v) % size, (c*w+d*z) % size)
                         for (u, w), (v, z) in [gens]
                         for c, d in product(range(size), repeat=2)}
                origins = list(product(range(size), repeat=2))
            else:
                # Check generators at every origin. For a fixed increment the
                # two independent origin variables occur in separate sums,
                # so sections (x,0), (0,y) suffice by subtraction of (0,0).
                steps = gens
                origins = [(x, 0) for x in range(size)]+[(0, y) for y in range(1, size)]
            for dx, dy in steps:
                if dx % size == dy % size == 0:
                    continue
                for x, y in origins:
                    require(diff(i, x, dx), a+k)
                    require(diff(j, y, dy), b+k)
                    require(diff(i, x, dx, -p**b)+diff(j, y, dy, p**a), k+a+b+r)
    return projected_divisor(rows, p**precision)


def digit_tests():
    link = [(0, 1, 0, 0, 1)]
    cases = [
        ("one-digit", 2, link, set(), True),
        ("two-digit", 2, [(0, 1, 0, 0, 2)], set(), False),
        ("self-shift", 1, [(0, 0, 0, 1, 1)], set(), False),
        ("free shift", 2, [(0, 1, 0, 1, 1)], set(), True),
        ("balanced", 3, [(0, 1, 0, 1, 1), (1, 2, 1, 0, 1), (2, 0, 0, 0, 1)], set(), True),
        ("unbalanced", 3, [(0, 1, 0, 1, 1), (1, 2, 0, 0, 1), (2, 0, 0, 0, 1)], set(), False),
        ("linked sign", 2, link, {0}, None),
        ("free sign", 1, [], {0}, True),
    ]
    total = independent = 0
    for p in (2, 3):
        minima = []
        for name, count, links, negative, expected in cases:
            b = max([0]+[max(a, e)+r for _, _, a, e, r in links])
            sigma = max(1, b+int(p == 2 and bool(negative)))
            levels = []
            for h in range(sigma, 4):
                div = digit_system(p, h, count, links, negative)
                total += 1
                if p**h <= 4:
                    brute = digit_system(p, h, count, links, negative, direct=True)
                    check(brute == div, name, p, h, div, brute)
                    independent += 1
                if div == 1:
                    levels.append(h)
            passes = (p != 2) if expected is None else expected
            check(bool(levels) == passes, name, p, levels, passes)
            check(not levels or levels == list(range(min(levels), 4)), name, levels)
            minima.append(str(min(levels)) if levels else "-")
        print("Rounding p="+str(p), "| first passing depth through 3 |", " ".join(minima))
    print("Digit systems |", total, "fixed-resolution tests,", independent, "full antecedent cross-checks")


def valuation(i, p):
    check(i > 0)
    n = 0
    while i % p == 0:
        i //= p
        n += 1
    return n


def unary_tests():
    # For the binary and ternary examples at every k, input residues can
    # be tested on 0..p^r-1 since a cut above digit r leaves all unchanged
    # mod p^r. This checks the specific common cutoff, without signs.
    # Independently, use only the triples (j,1,j+1) and the two zero
    # axes. A failure on this subset already excludes the stated cutoff.
    trials = fail = systems = 0
    for p, r in product((2, 3, 5), (1, 2, 3)):
        m = p**r
        for level in range(r+1):
            def cut(i):
                return i if i and valuation(i, p) < level else 0

            check(all((cut(x)-cut(x % m)) % m == 0 for x in range(2*m)))
            bad = any((cut(x)+cut(y)-cut((x+y) % m)) % m
                      for x, y in product(range(m), repeat=2))
            check(bad == (0 < level < r), p, r, level)
            trials += 1
            fail += bad
        for end in range(1, 7):
            prec = end+r
            rows = []

            def pin(terms, h):
                row = defaultdict(int)
                for key, c in terms:
                    if key is not None:
                        row[key] += c*p**(prec-h)
                rows.append(dict(row))

            def inp(i, k, j):
                return (i, p**k*j) if j and p**k*j % p**end else None

            pin([(inp(0, 0, 1), 1), ("x", -1)], 1)
            for k in range(end):
                for j in range(p):
                    for a, b in ((j, 1), (j, 0), (0, j), (j+1, 0), (0, j+1)):
                        pin([(inp(0, k, a), 1), (inp(1, k, b), 1),
                             (inp(2, k, a+b), -1)], k+r)
            check(projected_divisor(rows, p**prec) == (1 if r == 1 else p), p, r, end)
            systems += 1
            # A self-link with shift 1. Here r is at least 1.
            rows = []
            pin([(inp(0, 0, 1), 1), ("x", -1)], 1)
            for k in range(end):
                pin([(inp(0, k+1, 1), 1), (inp(0, k, 1), -p)], k+2)
            check(projected_divisor(rows, p**prec) == p, p, r, end)
            systems += 1
    print("Unary tests |", trials, "residue cutoffs,", fail,
          "ternary carry failures,", systems, "restricted projection systems")


def shell_automata():
    # Reduced dyadic examples. At each level use the same table on
    # the units 1,3 in every coordinate. Each coordinate has full
    # projection and thus loses no digits. The next table supplies
    # both possible unit completions of the residue 2. This auxiliary
    # search tests these tables, not the general algorithm of section 9.
    counts = []
    for signed, r, arity in product((False, True), (1, 2), (2, 3)):
        def image(x, t, u):
            if x == 0:
                return {0}
            if x == 2:
                return {2*e % 4 for e in u}
            return {t[x//2]}

        tables = [a for a in product(range(4), repeat=2)
                  if not signed or sum(a) % 4 == 0]
        samples = [v for v in product(range(4), repeat=arity)
                   if (sum(v[:-1])-v[-1]) % 2**r == 0]
        edges = defaultdict(set)
        for left, right in product(tables, repeat=2):
            if all((sum(out[:-1])-out[-1]) % 2**r == 0
                   for v in samples
                   for out in product(*(image(x, left, right) for x in v))):
                edges[left].add(right)
        start, stop = (1, 3), (0, 0)
        check(start in edges[start] and stop in edges[stop])
        reachable = {start}
        while True:
            more = {t for s in reachable for t in edges[s]} - reachable
            if not more:
                break
            reachable.update(more)
        check((stop in reachable) == (r == 1 or arity == 2), signed, r, arity)
        counts.append(len(reachable))
    print("Dyadic valuation tables | reachable sizes |", *counts)


if __name__ == "__main__":
    rational_examples()
    mixed_mark_certificate()
    validate_elimination()
    digit_tests()
    switch_tests()
    unary_tests()
    shell_automata()
    print("PASS | finite checks only, conditional on the stated marked inputs")
