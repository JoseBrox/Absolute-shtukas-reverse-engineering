#!/usr/bin/env python3
"""Exact finite checks for AP-007.34x8j19, Python 3.10 or later.

The mixed orders are computed by minors. A separate local elimination
computes the sum lattice, then all subset ranks in its first layer.
The composition test enumerates lifts over the finite quotient rings.
These finite calculations illustrate the proofs. No limit is simulated.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random


def order(a, p):
    """Integer order of a nonzero rational."""
    assert a
    if isinstance(a, Fraction):
        return order(a.numerator, p) - order(a.denominator, p)
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def det(cols):
    """Determinant by fraction-free elimination, with vectors as columns."""
    a = [list(c) for c in cols]  # The transpose has the same determinant.
    n = len(a)
    if n == 0:
        return 1
    sign = previous = 1
    for i in range(n - 1):
        pivot = next((h for h in range(i, n) if a[h][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            a[pivot], a[i] = a[i], a[pivot]
            sign = -sign
        for h in range(i + 1, n):
            for j in range(i + 1, n):
                x = a[i][i] * a[h][j] - a[h][i] * a[i][j]
                assert x % previous == 0
                a[h][j] = x // previous
        previous = a[i][i]
    return sign * a[-1][-1]


def compound(cols, q):
    """Columns of the exterior power, using the ordered exterior basis."""
    basis = list(combinations(range(len(cols)), q))
    return [
        [det([[cols[j][i] for i in rows] for j in js]) for rows in basis]
        for js in basis
    ]


def order_table(blocks, p):
    r, l = len(blocks[0][0]), len(blocks)
    items = [(i, v) for i in range(l) for v in blocks[i]]
    costs = {}
    for slots in combinations(items, r):
        value = det([v for i, v in slots])
        if value:
            e = order(value, p)
            k = tuple(sum(i == h for i, v in slots) for h in range(l))
            costs[k] = min(costs.get(k, e), e)
    return costs


def residue(a, p):
    return a.numerator * pow(a.denominator, -1, p) % p


def local_coordinates(cols, p):
    """Find a basis of the span over Z_(p), retaining all input vectors.

    At each step select a column with a least-order remaining entry.
    Make the column a coordinate vector by row operations over Q.
    The transformed columns are integral at p and span each position.
    """
    r = len(cols[0])
    a = [[Fraction(x) for x in row] for row in zip(*cols)]
    used = set()
    index = 0
    for i in range(r):
        e, h, j = min(
            (order(x, p), h, j)
            for h in range(i, r)
            for j, x in enumerate(a[h])
            if x and j not in used
        )
        index += e
        used.add(j)
        a[i], a[h] = a[h], a[i]
        pivot = a[i][j]
        a[i] = [x / pivot for x in a[i]]
        for k in range(r):
            if k != i:
                factor = a[k][j]
                a[k] = [x - factor * y for x, y in zip(a[k], a[i])]
    return -index, [tuple(residue(x, p) for x in col) for col in zip(*a)]


def rank(vectors, p):
    pivots = {}
    for v in vectors:
        for i, row in sorted(pivots.items()):
            v = tuple((x - v[i] * y) % p for x, y in zip(v, row))
        if any(v):
            i = next(i for i, x in enumerate(v) if x)
            pivots[i] = tuple(x * pow(v[i], -1, p) % p for x in v)
    return len(pivots)


def one_exchange(k, cost):
    for i, n in enumerate(k):
        if not n:
            continue
        for j in range(len(k)):
            b = list(k)
            b[i] -= 1
            b[j] += 1
            if tuple(b) in cost:
                yield i, j, cost[tuple(b)] - cost[k]


def attaining_prices(k, cost):
    t = [0] * len(k)
    for _ in range(len(k) - 1):
        for i, j, c in one_exchange(k, cost):
            t[j] = min(t[j], t[i] + c)
    assert all(t[j] <= t[i] + c for i, j, c in one_exchange(k, cost))
    return tuple(x - t[0] for x in t)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def check_mixed(blocks, p):
    l, r = len(blocks), len(blocks[0][0])
    cost = order_table(blocks, p)
    assert cost
    prices = {(0,) + u for u in product((-2, 0, 2), repeat=l - 1)}
    for k in cost:
        t = attaining_prices(k, cost)
        prices.add(t)
        assert dot(k, t) - cost[k] == max(dot(b, t) - c for b, c in cost.items())
    items = [(i, v) for i in range(l) for v in blocks[i]]
    quotas = [k for k in product(range(r + 1), repeat=l) if sum(k) == r]
    for t in sorted(prices):
        s = max(t)
        cols = [[x * p ** (s - t[i]) for x in v] for i, v in items]
        volume, vectors = local_coordinates(cols, p)
        volume += r * s
        values = {k: dot(k, t) - c for k, c in cost.items()}
        assert volume == max(values.values())
        active = {k for k, v in values.items() if v == volume}
        ranks = {
            sub: rank([vec for (i, _), vec in zip(items, vectors) if i in sub], p)
            for h in range(1, l + 1) for sub in combinations(range(l), h)
        }
        admitted = {
            k for k in quotas if all(sum(k[j] for j in sub) <= a for sub, a in ranks.items())
        }
        exchanges = {
            k for k in cost if all(t[j] - t[i] <= b for i, j, b in one_exchange(k, cost))
        }
        assert admitted == active == exchanges
    return len(cost), len(prices)


def random_lattice(r, p, rng):
    cols = [[int(i == j) * p ** rng.randrange(4) for i in range(r)] for j in range(r)]
    for _ in range(5 * r):
        i, j = rng.sample(range(r), 2)
        b = rng.choice((-p, -1, 1, p))
        for c in cols:
            c[i] += b * c[j]
    return cols


def check_exterior_and_mixed():
    rng = Random(10719)
    tables = prices = orders = powers = 0
    for p in (2, 3, 5):
        cases = [
            [[(1, 0), (0, p)], [(p, 0), (0, 1)], [(1, 1), (0, p)]],
            [[(1, 0), (0, 1)]] * 2,
            [[(1, 2, 1), (1, 0, 0)], [(p, 0, 1)], [(0, 1, 0)], [(1, 0, 2)]],
        ]
        for r in (2, 3, 4):
            blocks = [random_lattice(r, p, rng) for _ in range(4)]
            for a in blocks:
                for q in range(1, r + 1):
                    left = det(compound(a, q))
                    right = det(a) ** comb(r - 1, q - 1)
                    assert left == right
                    powers += 1
            cases.append(blocks)
        for blocks in cases:
            k, t = check_mixed(blocks, p)
            orders += k
            prices += t
            tables += 1
    print(f"Exterior determinants: {powers} checks")
    print(f"Mixed orders: {orders} finite quotas, {prices} price tests in {tables} tables")


def apply_matrix(rows, vector, modulus):
    return tuple(dot(row, vector) % modulus for row in rows)


def length(size, p):
    a = order(size, p)
    assert p**a == size
    return a


def composition(M, N, p, n):
    """Compute layers and the common-lift correction directly from finite sets."""
    m = p**n
    middle = len(M)
    inputs = product(range(m), repeat=len(M[0]))
    image = {apply_matrix(M, x, m) for x in inputs}
    composite = {apply_matrix(N, y, m) for y in image}
    total = correction = 0
    for a in range(n):
        b = n - a
        unit = p**a
        leading = set()
        joint = set()
        for y in image:
            if all(x % unit == 0 for x in y):
                z = tuple((x // unit) % p for x in y)
                leading.add(z)
                if not any(apply_matrix(N, y, m)):
                    joint.add(z)
        kernel = {
            tuple(x % p for x in y)
            for y in product(range(p**b), repeat=middle)
            if not any(apply_matrix(N, y, p**b))
        }
        overlap = leading & kernel
        assert joint <= overlap
        total += length(len(leading), p) - length(len(overlap), p)
        correction += length(len(overlap), p) - length(len(joint), p)
    assert total + correction == length(len(composite), p)
    return total, correction


def check_lifts():
    cases = losses = 0
    for p in (2, 3):
        assert composition([(1,), (p,)], [(0, 1)], p, 2) == (0, 1)
        for M in ([(1,), (p,)], [(1, p), (p, 0)], [(p, 0), (1, p)], [(p, p), (1, 1)]):
            for N in ([(0, 1)], [(1, -p)], [(p, -1), (0, p)], [(p, 0), (0, p*p)]):
                for n in range(1, 5):
                    _, h = composition(M, N, p, n)
                    cases += 1
                    losses += h > 0
    print(f"Composition: {cases} cases, {losses} with a strict common-lift correction")


def tensor(a, b):
    return [[x * y for x in u for y in v] for u in a for v in b]


def elementary_orders(a, p):
    """Successive differences of the orders of determinantal ideals."""
    n = len(a)
    totals = [0]
    for q in range(1, n + 1):
        totals.append(min(order(x, p) for row in compound(a, q) for x in row if x))
    return [b - a for a, b in zip(totals, totals[1:])]


def capped(orders, n):
    return sum(min(x, n) for x in orders)


def check_caps():
    checks = 0
    for p in (2, 3, 5):
        a = [(p, 1), (0, p)]
        b = [(p*p, p), (0, p**3)]
        assert elementary_orders(a, p) == [0, 2]
        x, y = elementary_orders(a, p), elementary_orders(b, p)
        z = elementary_orders(tensor(a, b), p)
        assert z == sorted(i + j for i in x for j in y)
        assert sum(z) == 2 * sum(x) + 2 * sum(y)
        for n in range(1, 10):
            assert capped(z, n) <= 2 * (capped(x, n) + capped(y, n))
            for s in range(n + 1):
                assert 2 * (capped(x, s) + capped(y, n - s)) <= capped(z, n)
                checks += 1
    print(f"Capped and full indices: {checks} lower bounds with the actual tensor matrices")


def check_two_layers():
    # On a word basis every primitive (1,1) condition in the parity example
    # spans exactly the odd row of each pair after reduction.
    for k in range(2, 7):
        words = list(product((0, 1), repeat=k))
        odd = {x for x in words if sum(x) % 2}
        for j in range(k):
            outputs = set()
            for x in words:
                if x[j] == 0:
                    y = x[:j] + (1,) + x[j + 1:]
                    outputs.add(x if sum(x) % 2 else y)
            assert outputs == odd
        assert len(odd) * 2 == len(words)
    # A lattice of order 1/2 has a depth-n raw length (2n-1)/2.
    # In the ramified example J on two different slots has order 1.
    half = Fraction(1, 2)
    for n in range(1, 6):
        assert (n + (n - 1)) * half == n - half
        convolution = sum(max(0, n - i - j) for i in (0, 1) for j in (0, 1)) / Fraction(4)
        assert (convolution != n - 1) == (n == 1)
    print("Parity reductions and ramified half-orders: checked")


def add_matrices(a):
    return [[sum(col) for col in zip(*rows)] for rows in zip(*a)]


def scale(a, k):
    return [[x*k for x in v] for v in a]


def gram(x):
    return [[dot(v, w) for v in x] for w in x]


def check_quantiles():
    """Compare the actual and ordered arrays. No logarithms are rounded."""
    rng = Random(10791)
    count = strict = caps = equal = 0
    for p in (2, 3, 5, 7):
        for m in (2, 3, 4):
            for _ in range(8):
                r, b = 2, 2
                a = [random_lattice(r, p, rng) for _ in range(m)]
                t = [random_lattice(b, p, rng) for _ in range(m)]
                orders = [elementary_orders(v, p) for v in t]
                paired = [col for x, y in zip(a, t) for col in tensor(x, y)]
                ordered = [
                    [col for u, z in zip(a, orders) for col in scale(u, p**z[k])]
                    for k in range(b)
                ]
                lhs = local_coordinates(paired, p)[0]
                rhs = sum(local_coordinates(y, p)[0] for y in ordered)
                assert lhs >= rhs
                strict += lhs > rhs
                count += 1
                for n in range(1, 6):
                    def floor(d):
                        return [[int(i == j)*p**n for i in range(d)] for j in range(d)]
                    left = local_coordinates(paired + floor(r*b), p)[0]
                    right = sum(local_coordinates(y + floor(r), p)[0] for y in ordered)
                    assert left >= right
                    caps += 1

                # At infinity, use columns (3,4), (-4,3) of norm 5,
                # or their signed permutations, to rotate the eigenvectors.
                g = [gram(v) for v in a]
                eig = [sorted(rng.choices(range(1, 12), k=b)) for _ in range(m)]
                mats = []
                for i, (x, y) in enumerate(eig):
                    c, s = rng.choice([(3, 4), (0, 5), (4, -3), (3, -4)])
                    mats.append([[x*c*c + y*s*s, (x-y)*c*s],
                                 [(x-y)*c*s, x*s*s + y*c*c]])
                real = det(add_matrices([tensor(x, y) for x, y in zip(g, mats)]))
                aligned = 1
                for k in range(b):
                    aligned *= det(add_matrices([scale(x, 25*y[k]) for x, y in zip(g, eig)]))
                assert real >= aligned
                equal += real == aligned
    print(f"Common quantiles: {count} local ({strict} strict), {caps} with floors, "
          f"{count} real ({count-equal} strict)")


def check_flags():
    directions = [(1, 0), (0, 1), (1, 1), (1, 2)]
    second = directions[:3] + [(1, 3)]
    p = 7
    pairs = [tensor([x], [y])[0] for x, y in zip(directions, second)]
    assert rank(pairs[:3], p) == 3 and rank(pairs, p) == 4
    for n in (3, 4):
        # A complete flag in a plane is specified by one line.
        scores = []
        for f in [(1, x) for x in range(p)] + [(0, 1)]:
            hit = [v for v, w in zip(directions[:n], second) if rank([f, w], p) == 1]
            miss = [v for v in directions[:n] if v not in hit]
            scores.append(rank(hit, p) + rank(miss, p))
        assert max(scores) == 3
    print("Three and four pairs of lines: all eight flags over F_7 checked")


def check_product_prices():
    # The actual minors at the product multiplicities give both sides.
    rng = Random(10792)
    tests = 0
    for p in (2, 3, 5, 7):
        for _ in range(5):
            a = [random_lattice(2, p, rng) for _ in range(2)]
            d = [random_lattice(2, p, rng) for _ in range(2)]
            combined = [tensor(u, v) for u in a for v in d]
            costs = order_table(combined, p)
            for x, u in order_table(a, p).items():
                for y, v in order_table(d, p).items():
                    k = tuple(i*j for i in x for j in y)
                    assert costs[k] == 2*(u + v)
                    tests += 1
    print(f"Product multiplicities with separate prices: {tests} exact orders")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that the mathematical assertions are checked.")
    check_exterior_and_mixed()
    check_lifts()
    check_caps()
    check_two_layers()
    check_quantiles()
    check_flags()
    check_product_prices()
