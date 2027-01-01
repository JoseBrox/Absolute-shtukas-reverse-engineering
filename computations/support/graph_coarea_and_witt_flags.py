#!/usr/bin/env python3
"""Finite checks for AP-007.34x8j24a, using only the Python standard library.

Run without -O. These are exhaustive computations in the displayed finite
examples, not tests of the analytic comparison or substitutes for its proof.
The graph readings are computed by enumerating actual submodules. Independent
Smith valuations are obtained from gcds of minors of the integral matrices.
"""
from functools import reduce
from itertools import combinations, product
from math import comb, factorial, gcd


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def transpose(A):
    return tuple(zip(*A, strict=True))


def apply(A, x):
    return tuple(dot(row, x) for row in A)


def matmul(A, B):
    columns = transpose(B)
    return tuple(apply(columns, row) for row in A)


def identity(s):
    return tuple(tuple(int(i == j) for j in range(s)) for i in range(s))


def det(A):
    if not A:
        return 1
    return sum(
        (-1)**j * a * det(tuple(r[:j] + r[j + 1:] for r in A[1:]))
        for j, a in enumerate(A[0]) if a
    )


def smith(A):
    """Nonzero diagonal factors only, via determinantal divisors."""
    diagonal = []
    previous = 1
    for d in range(1, min(len(A), len(A[0]) if A else 0) + 1):
        divisor = 0
        for rows in combinations(A, d):
            for cols in combinations(range(len(A[0])), d):
                minor = tuple(tuple(row[j] for j in cols) for row in rows)
                divisor = gcd(divisor, abs(det(minor)))
        if not divisor:
            break
        assert divisor % previous == 0
        diagonal.append(divisor // previous)
        previous = divisor
    return tuple(diagonal)


def valuation(a, p):
    assert a
    count = 0
    while a % p == 0:
        count += 1
        a //= p
    return count


def clipped(A, p, n):
    return sum(min(n, valuation(a, p)) for a in smith(A))


def length(module, p):
    count = len(module)
    result = valuation(count, p)
    assert p**result == count
    return result


def reduce_vector(v, q):
    return tuple(a % q for a in v)


def add(u, v, q):
    return reduce_vector((a + b for a, b in zip(u, v, strict=True)), q)


def span(rows, q, dimension):
    zero = (0,) * dimension
    if not rows:
        return {zero}
    return {reduce_vector(apply(transpose(rows), x), q)
            for x in product(range(q), repeat=len(rows))}


def radical(module, form, q):
    """Test orthogonality against actual generators found by enumeration."""
    zero = (0,) * len(form)
    seen, generators = {zero}, []
    for x in sorted(module):
        if x not in seen:
            generators.append(x)
            seen = span(generators, q, len(form))
    assert seen == module
    tests = [apply(form, x) for x in generators]
    return {x for x in module if all(dot(x, y) % q == 0 for y in tests)}


def graph_data(D, p, n):
    q = p**n
    graph = {x: reduce_vector(apply(D, x), q)
             for x in product(range(q), repeat=len(D[0]))}
    return graph, {x for x, y in graph.items() if not any(y)}, set(graph.values())


def twice_readings(graph, A, C, p, n):
    """Read the three steps, in half units, without a Smith calculation."""
    zero = (0,) * len(next(iter(graph.values())))
    middle = set(graph.items())
    top = {(x, add(y, c, p**n)) for x, y in middle for c in C}
    bottom = {(x, zero) for x in A}
    assert bottom <= middle <= top
    positive = sum(length(M, p) for M in (top, middle, bottom))
    negative = -sum(length({y for x, y in M}, p) for M in (top, middle, bottom))
    return positive, negative


def gram(rows, g):
    return tuple(tuple(dot(x, apply(g, y)) for y in rows) for x in rows)


def bordered(D, g):
    b = len(D)
    return (tuple(u + v for u, v in zip(g, transpose(D), strict=True))
            + tuple(row + (0,) * b for row in D))


def leading(g, B, r):
    """Leading coefficient by the r-th forward difference in the pencil."""
    def value(t):
        return det(tuple(tuple(a + t * b for a, b in zip(u, v, strict=True))
                         for u, v in zip(g, B, strict=True)))
    return sum((-1)**(r - t) * comb(r, t) * value(t)
               for t in range(r + 1)) // factorial(r)


def check_example(D, K, S, g, h, p, depth):
    """K and S list bases by rows; check their primitivity independently."""
    s, b = len(g), len(h)
    r = len(smith(D))
    assert len(S) == r and len(K) == s - r and len(D) == b
    assert smith(K) == (1,) * len(K) and smith(S) == (1,) * r
    assert all(not any(apply(D, x)) for x in K)
    assert len(smith(S + transpose(D))) == r
    B = matmul(transpose(D), matmul(h, D))
    M = bordered(D, g)
    gK, hS = gram(K, g), gram(S, h)
    hP = matmul(S, matmul(h, D)) if S else ()
    index = reduce(lambda u, v: u * v, smith(D), 1)
    assert leading(g, B, r) == index**2 * det(gK) * det(hS)
    assert len(smith(M)) == s + r and len(smith(B)) == r
    final = 2 * valuation(index, p) + valuation(det(gK) * det(hS), p)
    prim, modular = [0], [0]
    for n in range(1, depth + 1):
        q = p**n
        graph, U, P = graph_data(D, p, n)
        Kn = span(K, q, s)
        Sn = span(S, q, b)
        assert Kn <= U and P <= Sn
        A = radical(Kn, g, q)
        C = radical(Sn, h, q)
        da = clipped(gK, p, n)
        dp = clipped(D, p, n)
        dc = clipped(hP, p, n) - dp
        assert length(A, p) == da and length(C & P, p) == dc
        base = 2 * (s - r) * n
        y, o = twice_readings(graph, A, C, p, n)
        y1, o1 = twice_readings(graph, A, C & P, p, n)
        assert (y1, o1) == (2 * s * n + da + dc, 2 * (dp - r * n))
        assert y - y1 == o1 - o == length(C, p) - dc
        prim.append(y + o - base)
        assert prim[-1] == dp + clipped(hP, p, n) + da

        am, cm = radical(U, g, q), radical(P, h, q)
        ym, om = twice_readings(graph, am, cm, p, n)
        db, dm = clipped(B, p, n), clipped(M, p, n)
        assert length(am, p) == dm - dp and length(cm, p) == db - dp
        assert (ym, om) == (2 * s * n + db + dm - 2 * dp, 2 * (dp - r * n))
        modular.append(ym + om - base)
        if D == ((4,),) and p == 2 and n <= 2:
            assert ym - 2 * s * n == 0 and modular[-1] > modular[-2]
        if D == ((2,), (2,)) and p == 2 and n <= 3:
            assert (length(am, p), length(cm, p)) == ((0, 0), (1, 1), (1, 2))[n - 1]
            assert ym - 2 * s * n == (0, 2, 3)[n - 1]
            assert prim[-1] == (2, 3, 3)[n - 1]
            if n == 1:
                assert C != (C & P)

    for values, X, Y, expected in (
        (prim, gK, hP, final), (modular, B, M, final + 2 * valuation(index, p))
    ):
        cutoff = max((valuation(a, p) for a in smith(X) + smith(Y)), default=0)
        diffs = [b - a for a, b in zip(values, values[1:])]
        assert diffs == sorted(diffs, reverse=True) and min(diffs) >= 0
        assert all((diff == 0) == (j >= cutoff) for j, diff in enumerate(diffs))
        if depth >= cutoff:
            assert values[-1] == expected
    return depth


def check_small():
    g2 = ((4, 2), (2, 3))
    g3 = ((3, 1, 1), (1, 3, -1), (1, -1, 4))
    i1, i2 = identity(1), identity(2)
    cases = (
        (((2,), (2,)), (), ((1, 1),), i1, i2),
        (((2, 2), (2, 2)), ((1, -1),), ((1, 1),), i2, i2),
        (((4,),), (), i1, i1, i1),
        (((4, 2, 0), (0, 2, 2)), ((1, -2, 2),), i2, g3, g2),
        (((3, 0), (2, 1), (1, -1)), (), ((1, 1, 0), (1, 0, 1)), g2, g3),
        (((0, 0),), i2, (), ((4, 0), (0, 9)), i1),
    )
    count = 0
    for case in cases:
        for p, limit in ((2, 5), (3, 3), (5, 2)):
            depth = min(limit, 3 if p == 2 else 2) if len(case[3]) == 3 else limit
            count += check_example(*case, p, depth)
    print("Both graph constructions and the stopping rules:", count, "finite inputs")


def check_columns():
    checked = 0
    for p in (2, 3):
        for n in (1, 2):
            q = p**n
            for x in product(range(q), repeat=2):
                graph, U, P = graph_data((x,), p, n)
                A = radical(U, identity(2), q)
                C = radical(P, identity(1), q)
                y, o = twice_readings(graph, A, C, p, n)
                e = n + o // 2
                predicted = y - 4 * n + 2 * e - min(n, 2 * e)
                actual = min(n, valuation(dot(x, x), p)) if any(x) else n
                assert predicted == actual
                checked += 1
    print("Clipped squared length recovered on", checked, "two-coordinate columns")


def check_two_poles():
    a, b = 2**63, 65**62
    F = ((-a, a, 2 * a), (-520 * b, 16 * b, 4225 * b))
    E = transpose(F)
    assert smith(F) == (1, 7 * a * b)
    w = (599, 455, 72)
    delta = dot(w, w)
    assert delta == 2 * 5 * 11 * 29 * 179 == 571010
    assert apply(F, w) == (0, 0)
    g = matmul(F, E)
    assert g == ((6 * a**2, 8986 * a * b), (8986 * a * b, 18121281 * b**2))
    assert det(g) == (7 * a * b)**2 * delta
    u, v = tuple(tuple(a0 // q for a0 in row)
                 for row, q in zip(F, (-a, -b), strict=True))
    second = tuple(16 * c - d for c, d in zip(u, v, strict=True))
    assert second == tuple(7 * c for c in (-72, 0, 599))
    intrinsic = (u, tuple(c // 7 for c in second))
    assert smith(intrinsic) == (1, 1)
    assert gram(intrinsic, identity(3)) == ((6, -1270), (-1270, 363985))
    x = (0, -1, 0)
    assert apply(intrinsic, x) == (1, 0)
    least = tuple(delta * xi - dot(x, w) * wi for xi, wi in zip(x, w, strict=True))
    assert least == (272545, -363985, 32760) and dot(least, w) == 0
    assert apply(F, least) == tuple(delta * a for a in apply(F, x))
    assert least[0] % 2 == 1 and delta % 7 != 0
    for p, counts, radicals, readings in (
        (2, (4, 16), (2, 0), (5, -2)),
        (7, (343, 343), (1, 1), (5, -3)),
    ):
        q = p**2
        _, raw_kernel, raw_image = graph_data(F, p, 2)
        assert (len(raw_image), len(raw_kernel)) == counts
        graph, U, P = graph_data(E, p, 2)
        A = radical(U, g, q)
        C = radical(P, identity(3), q)
        assert A == U and (length(A, p), length(C, p)) == radicals
        y, o = twice_readings(graph, A, C, p, 2)
        assert (y, o) == tuple(2 * v for v in readings)
        source_radical = radical(set(graph), g, q)
        assert {graph[x] for x in source_radical} == C
        assert y == 8 + length(source_radical, p)
        assert 6 + o // 2 == length(raw_kernel, p)
        print("Two poles at", p, "image/kernel counts", counts, "dual readings", readings)

    chart_factors = []
    t, k = 28, -4519
    assert 807 * t + 5 * k == 1 and t % 14 == 0
    pins = (0, 3 * t, -6 * t, -5 * t)
    other = (15 * t + 20 * k, -21 * t - 51 * k, 93 * t + 102 * k, t)
    for copies in ((4, 4, 4, 3), (4, 4, 4, 4)):
        column = tuple(v for a, b, count in zip(pins, other, copies, strict=True)
                       for v in ((a,) + (b,) * 5) * count)
        assert gcd(*column) == 1
        factor = dot(column, column)
        assert (valuation(factor, 2), valuation(factor, 7)) == (2, 1)
        chart_factors.append(factor)
    assert chart_factors == [5420162838020, 5420162861540]
    assert chart_factors[1] - chart_factors[0] == 30 * t**2
    print("Original chart squared lengths:", chart_factors)


def check_witt():
    # W_2(F_4) = (Z/4)[a]/(a^2+a+1), Frobenius takes a to a^2.
    ring = tuple(product(range(4), repeat=2))

    def mul(x, y):
        r, s = x
        u, v = y
        return (r * u - s * v) % 4, (r * v + s * u - s * v) % 4

    def line(scale, alpha):
        return {(mul(scale, x), mul(mul(scale, x), alpha)) for x in ring}

    alpha = (0, 1)
    first = line((1, 0), alpha)
    same = line((2, 0), alpha)
    turned = line((2, 0), mul(alpha, alpha))
    assert length(first & same, 4) == 1
    assert length(first & turned, 4) == 0
    print("W_2(F_4) intersections in the two phases: 1 and 0")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O so assertions are run")
    check_small()
    check_columns()
    check_two_poles()
    check_witt()
