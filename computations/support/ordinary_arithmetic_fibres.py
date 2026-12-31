#!/usr/bin/env python3
"""Exact controls for When equations have ordinary arithmetic fibres.

Python 3.10+, standard library only.  The tests of lengths work with
unnormalized integers.  Divide by the dimension of the scalar space
to recover the paper's normalization.
"""

from fractions import Fraction
from itertools import combinations, product
from random import Random


def rank(columns):
    """Ordinary column rank over the rationals."""
    pivots = {}
    for col in columns:
        v = list(map(Fraction, col))
        for i in sorted(pivots):
            if v[i]:
                v = [x - v[i] * y for x, y in zip(v, pivots[i])]
        if any(v):
            i = next(i for i, x in enumerate(v) if x)
            pivots[i] = [x / v[i] for x in v]
    return len(pivots)


def orders(columns, p, n):
    """Smith exponents below n, by elimination over Z/p^n."""
    a = [list(row) for row in zip(*columns)]
    modulus = p**n

    def order(x):
        x %= modulus
        if not x:
            return n
        k = 0
        while x % p == 0:
            k += 1
            x //= p
        return k

    result = []
    while a and a[0]:
        s, i, j = min((order(x), i, j) for i, row in enumerate(a)
                      for j, x in enumerate(row))
        if s == n:
            break
        result.append(s)
        a[0], a[i] = a[i], a[0]
        for row in a:
            row[0], row[j] = row[j], row[0]
        unit = a[0][0] // (p**s)
        first = [x * pow(unit, -1, modulus) % modulus for x in a[0]]
        # The pivot p^s divides the entire remaining matrix.
        a = [[(x - row[0] // (p**s) * y) % modulus
              for x, y in zip(row[1:], first[1:])] for row in a[1:]]
    return result


def length(columns, p, n):
    return sum(n - s for s in orders(columns, p, n))


def index(columns, p, n):
    return n * rank(columns) - length(columns, p, n)


def tensor(x, y):
    return tuple(a * b for a in x for b in y)


def image(coefficients, marks):
    return [tensor(c, v) for c, mark in zip(coefficients, marks) for v in mark]


def line(t):
    return (0, 1) if t is None else (1, t)


def basic_controls():
    u, w = line(0), line(14)
    for p in (2, 3, 5, 7):
        assert index([u, w], p, 4) == int(p in (2, 7))

    # The opposite sign in the comparison with the generic law.
    for p in (2, 3, 5, 7):
        w = line(p)
        primitive = [(1, 0, 0, 0), (0, 1, *w)]
        assert length(primitive, p, 4) == 8
        assert index([v[2:] for v in primitive], p, 4) == 0
        assert index([(p,)], p, 4) == 1

    # Two copies in Example 19.  Solve independently for the residue
    # representatives, then lift coordinates within each assigned line.
    primes = (2, 3, 5)
    marks = [line(t) for t in (0, 2, 5)]
    e = [(1, 0), (0, 1)]
    pairs = set()
    choices = {}
    for p in primes:
        assert index(marks, p, 3) == 0
        collapsed = [(i, j) for i, j in combinations(range(3), 2)
                     if length([marks[i], marks[j]], p, 1) == 1]
        assert len(collapsed) == 1
        pairs.update(collapsed)
        for positions in product(range(2), repeat=4):
            for fill in range(2):
                v = [tensor(e[j], a) for j, a in
                     zip(positions, marks + [e[fill]])]
                if length(v, p, 1) == 4:
                    choices[p] = v
                    break
            if p in choices:
                break
    assert len(pairs) == 3  # 2 sum x_i <= 3/2

    def lift(x):
        return next(t for t in range(30)
                    if all((t - a) % p == 0 for p, a in zip(primes, x)))

    basis = []
    for i, mark in enumerate(marks):
        a = [lift([choices[p][i][j] for p in primes]) for j in (0, 2)]
        basis.append(tensor(a, mark))
    basis.append(tuple(lift([choices[p][3][j] for p in primes])
                       for j in range(4)))
    assert all(length(basis, p, 1) == 4 for p in primes)
    print("Both signs, three different collapsing pairs and simultaneous lifts OK")


def expression_controls():
    """Random products of lines.  Compute the greedy law without sampling.

    E(I) can be nonzero only within a class of equal lines.  Thus a
    maximizing law uses whole classes, picked by descending cardinality
    with independent residues.  An unfilled scalar direction gets U=0.
    """
    random = Random(271828)
    count = exact = 0
    for p in (2, 3, 5, 7):
        for n in (1, 2, 5):
            for _ in range(75):
                k, h = random.randrange(1, 8), random.randrange(1, 5)
                marks = [line(random.choice([None, 0, 1, 2, p, p*p, p+1]))
                         for _ in range(k)]
                coefficients = [tuple(random.randrange(-4, 5) for _ in range(h))
                                for _ in range(k)]
                actual = image(coefficients, [[v] for v in marks])
                chosen = []
                fibres = []
                for v in sorted(set(marks), key=lambda x: (-marks.count(x), x)):
                    if length(chosen + [v], p, 1) > len(chosen):
                        chosen.append(v)
                        fibres.append([c for c, w in zip(coefficients, marks)
                                       if w == v])
                error = k - sum(map(len, fibres))
                out_error = rank(actual) - sum(rank(f) for f in fibres)
                raw_error = (length(actual, p, n)
                             - sum(length(f, p, n) for f in fibres))
                assert 0 <= out_error <= error
                assert 0 <= raw_error <= n * error
                diff = index(actual, p, n) - sum(index(f, p, n) for f in fibres)
                assert -n * (error - out_error) <= diff <= n * out_error
                # Independently maximize the layer bound at each s.
                exponents = orders(actual, p, n)
                layer_orders = {}
                for v in set(marks):
                    cols = [c for c, w in zip(coefficients, marks) if w == v]
                    layer_orders[v] = orders(cols, p, n)
                for s in range(n):
                    sizes = {v: sum(d <= s for d in o)
                             for v, o in layer_orders.items()}
                    estimate = sum(length([v for v in sizes if sizes[v] >= a],
                                          p, 1) for a in range(1, h + 1))
                    measured = sum(d <= s for d in exponents)
                    assert estimate <= measured
                    if error == 0:
                        assert estimate == measured
                count += 1
                exact += error == 0
    print(f"Product and image comparisons OK in {count} cases ({exact} exact)")


def operator_controls():
    rng = Random(1977)
    count = 0
    for p in (2, 3, 5, 7):
        for d in (1, 2, 3, 4):
            e = [tuple(int(i == j) for i in range(d)) for j in range(d)]
            z = (0,) * d
            for _ in range(10):
                # The Smith identity itself needs no transversality.
                t = [tuple(rng.randrange(-5, 6) for _ in range(d))
                     for _ in range(d)]
                c = rng.choice([-3, -1, 2, 3, 5])
                marks = [[x + z for x in e], [z + x for x in e],
                         [x + x for x in e], [x + y for x, y in zip(e, t)]]
                coefficients = [line(a) for a in (0, None, 1, c)]
                raw = image(coefficients, marks)
                pencil = [tuple(y - c * x for x, y in zip(v, w))
                          for v, w in zip(e, t)]
                assert rank(raw) == 3*d + rank(pencil)
                for n in (1, 3, 6):
                    assert orders(raw, p, n) == [0] * (3*d) + orders(pencil, p, n)
                    count += 1
    print(f"Four-subspace Smith identity OK in {count} tests")

    for power in (0, 1, 4, 17):
        t = 2 + 5**power
        raw = image([line(a) for a in (0, None, 1, 2)],
                    [[line(a)] for a in (0, None, 1, t)])
        for n in (1, 2, 7, 18):
            assert index(raw, 5, n) == min(power, n)
            assert all(index(list(cols), 5, n) == 0
                       for cols in combinations(raw, 3))
    print("All proper triples and the four-line obstruction OK")


def complete_flags():
    """Enumerate all flags of F_3^4, including 0 and the full space."""
    vectors = list(product(range(3), repeat=4))
    zero = frozenset([vectors[0]])
    flags = [(zero,)]
    for _ in range(4):
        extensions = {}
        for f in {flag[-1] for flag in flags}:
            choices = set()
            seen = set(f)
            for x in vectors:
                if x in seen:
                    continue
                new = frozenset(tuple((a + t*b) % 3 for a, b in zip(y, x))
                                for t in range(3) for y in f)
                choices.add(new)
                seen.update(new)
            extensions[f] = choices
        flags = [flag + (new,) for flag in flags for new in extensions[flag[-1]]]
    assert len(flags) == 40 * 13 * 4
    return flags


def four_subspace_maximum():
    """Exhaust complete scalar flags; compare with the all-rules theorem."""
    flags = complete_flags()
    edges = set((x, y) for f in flags for x, y in zip(f, f[1:]))
    vectors = list(product(range(3), repeat=2))
    zero = (0, 0)
    axes = [{x + zero for x in vectors}, {zero + y for y in vectors},
            {x + x for x in vectors}]
    common = {(x, y): sum(len(x & a) < len(y & a) for a in axes)
              for x, y in edges}
    counts = {1: 0, 2: 0}
    for a, b, c, d in product(range(3), repeat=4):
        if not ((a*d-b*c) % 3 and ((a-1)*(d-1)-b*c) % 3):
            continue
        graph = {(x, y, (a*x + b*y) % 3, (c*x + d*y) % 3) for x, y in vectors}
        scores = {(x, y): min(2, common[x, y] + (len(x & graph) < len(y & graph)))
                  for x, y in edges}
        best = max(sum(scores[x, y] for x, y in zip(f, f[1:])) for f in flags)
        # In dimension two the geometric multiplicity is two precisely
        # for a scalar matrix, also after extension of the residue field.
        g = 2 if a == d and b == c == 0 else 1
        assert best == 8 - g
        counts[g] += 1
    assert min(counts.values()) > 0
    print(f"All {len(flags)} scalar flags of F_3^4 for each of {sum(counts.values())} "
          f"complementary operators OK, counts by g = {counts}")


if __name__ == "__main__":
    basic_controls()
    expression_controls()
    operator_controls()
    four_subspace_maximum()
