#!/usr/bin/env python3
"""Independent finite checks for AP-007.34x8j24b. Standard library only.

Run without -O. A lattice in [p^n L, L] is stored as its entire image in
L/p^n L. The rank-two check enumerates all submodules by pairs of generators.
Squared distances from the offset calculation are compared with the two
relative elementary divisors obtained from determinants of lifted columns.
The checks concern finite quotients only. They do not prove any limit claim.
"""
from functools import lru_cache
from itertools import product


def scale(a, v, q):
    return tuple(a * x % q for x in v)


def add(v, w, q):
    return tuple((x + y) % q for x, y in zip(v, w, strict=True))


def cyclic(v, q):
    return frozenset(scale(a, v, q) for a in range(q))


def join(E, F, q):
    return frozenset(add(v, w, q) for v in E for w in F)


def vp(t, p):
    if t == 0:
        return float("inf")
    a = 0
    while t % p == 0:
        t //= p
        a += 1
    return a


def length(E, p):
    a = vp(len(E), p)
    assert p**a == len(E)
    return a


def rank_two_check(p, n):
    q = p**n
    ambient = frozenset(product(range(q), repeat=2))
    cyclics = {cyclic(v, q): v for v in ambient}
    generators = {join(E, F, q): (x, y, (q, 0), (0, q))
                  for E, x in cyclics.items() for F, y in cyclics.items()}
    modules = set(generators)

    @lru_cache(None)
    def detval(E, F):
        return min(vp(a * d - b * c, p) for a, b in generators[E] for c, d in generators[F])

    @lru_cache(None)
    def outside(E, F, j):
        image = frozenset(scale(p**j, x, q) for x in E)
        return length(image, p) - length(image & F, p)

    @lru_cache(None)
    def dist2(E, F):
        return sum((1 if j == 0 else 2) * (outside(E, F, j) + outside(F, E, j))
                   for j in range(n))

    @lru_cache(None)
    def plus(E, F):
        U = E | F
        target = len(E) * len(F) // len(E & F)
        return next(D for D in by_order[target] if U <= D)

    @lru_cache(None)
    def meet(E, F):
        return canonical[E & F]

    @lru_cache(None)
    def gain(D, H):
        return length(meet(D, H), p)

    canonical = {M: M for M in modules}
    by_order = {}
    for M in modules:
        by_order.setdefault(len(M), []).append(M)

    for E, F in product(modules, repeat=2):
        a = detval(E, F) - detval(F, F)
        b = detval(E, E) - detval(F, F) - a
        assert a <= b and dist2(E, F) == a*a + b*b
        for H in modules:
            assert dist2(meet(E, H), meet(F, H)) <= dist2(E, F)
            assert dist2(plus(E, H), plus(F, H)) <= dist2(E, F)
            assert gain(E, H) + gain(F, H) <= gain(meet(E, F), H) + gain(plus(E, F), H)


    # A full one-step enlargement or shrinkage is kept inside the window.
    inner = cyclic((p**(n-1), 0), q)
    floor = plus(inner, cyclic((0, p**(n-1)), q))
    ceiling = frozenset(scale(p, v, q) for v in ambient)
    centers = [M for M in modules if floor <= M <= ceiling]
    down = {M: frozenset(scale(p, v, q) for v in M) for M in centers}
    up = {M: frozenset(v for v in ambient if scale(p, v, q) in M) for M in centers}
    clips = 0
    for E, L in product(centers, repeat=2):
        for F in modules:
            if down[L] <= F <= up[L]:
                H = plus(down[E], F & up[E])
                assert down[E] <= H <= up[E]
                assert dist2(H, F) <= dist2(E, L)
                clips += 1

    # Two repeated inputs. No inversion of the element 2 is involved.
    def shear(M, i):
        if i == 0:
            return frozenset(((a + b) % q, b) for a, b in M)
        return frozenset((a, (a + b) % q) for a, b in M)

    for E in modules:
        S = E
        for i in (0, 1):
            X = shear(E, i)
            S = plus(S, X)
            for j in (0, 1):
                S = plus(S, shear(X, j))
        projections = {c for x in E for c in x}
        # In a cyclic p-group the two projections are nested.
        assert S == frozenset(product(projections, repeat=2))
    assert clips > 0
    print(f"p={p}, n={n}: {len(modules)} modules, {len(modules)**3} triples, {clips} clips")


def three_row_check(p, d):
    q = p**d
    A = cyclic((1, 0, 0), q)
    records = 0
    strict = 0
    for a, b in product(range(d + 1), repeat=2):
        v = (1, p**a, p**b)
        line = cyclic(v, q)
        plane = join(line, cyclic((0, 1, 0), q), q)
        contacts = []
        for D in (line, plane):
            values = []
            for n in range(d + 1):
                images = [frozenset(scale(1, x, p**n) for x in M) for M in (A, D)]
                values.append(length(images[0] & images[1], p))
            assert all(2*values[j] >= values[j-1] + values[j+1] for j in range(1, d))
            contacts.append(values)
        H1, H2 = contacts
        for c in range(d + 1):
            # Right heights d, c, 0. No saturation of the sum in the quotient.
            U = join(line, frozenset(scale(p**(d-c), x, q) for x in plane), q)
            lower = H1[d] - H1[c] + H2[c]
            actual = length(U & A, p)
            upper = H1[d-c] + H2[c]
            assert lower <= actual <= upper
            assert length(U, p) == d + c
            assert length(U & line, p) == d
            assert length(U & plane, p) == d + c
            strict += lower < actual < upper
            records += 1
            if (a, b, d, c) == (2, 3, 5, 2):
                assert (lower, actual, upper) == (2, 3, 4)
    assert strict
    print(f"p={p}, three rows: {records} flags, {strict} strict on both sides")


def moving_base_check(p):
    cases = 0
    for e in range(7):
        total = 0
        for k in range(8):
            # In the basis (p^(-k) c, e_2), where c=e_1+p^e e_2.
            v = (p**max(0, k-e), -p**max(0, e-k))
            for n in range(1, 5):
                q = p**n
                H = length(cyclic(v, q) & cyclic((1, 0), q), p)
                assert H == min(n, max(e-k, 0))
                cases += 1
                if n == 1:
                    total += H
            assert total == min(e, k+1)
    print(f"p={p}, moving base: {cases} actual intersections")


def opposite_pair_check(p):
    """Use actual intersections to test aggregation and the common optimum."""
    h = 2
    q = p**h
    A = cyclic((1, 0), q)
    C = cyclic((1, p**h), q)
    A2 = cyclic((0, 1), q)
    C2 = cyclic((p**h, 1), q)
    Z = frozenset(product(range(q), repeat=2))
    cyclics = {cyclic(v, q) for v in Z}
    subgroups = {join(E, F, q) for E in cyclics for F in cyclics}

    def gain(U, E):
        return length(U & E, p)

    def test(E):
        return (gain(A, E) + gain(C, E) - gain(Z, E),
                gain(A2, E) + gain(C2, E) - gain(Z, E))

    assert test(A) == (h, -h)
    assert test(A2) == (-h, h)
    for a, b in product(range(5), repeat=2):
        assert max(a*x + b*y for x, y in map(test, subgroups)) == h * abs(a-b)
    print(f"p={p}, fixed opposite: {len(subgroups)} changes and 25 objective functions")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for prime, depth in ((2, 3), (3, 3)):
        rank_two_check(prime, depth)
        moving_base_check(prime)
        opposite_pair_check(prime)
    three_row_check(2, 5)
    print("All finite checks passed.")
