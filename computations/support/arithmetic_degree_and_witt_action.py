"""Finite checks for Arithmetic degree and the Witt action (AP-007.34x8j21).

Use Python 3.10+ and the standard library. All calculations below are
exact. These are checks on finite instances of the identities. They
do not construct a Gaussian model or take limits over places.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import gcd


def length(size, p):
    """Composition length of a finite group of p-power order."""
    ans = 0
    while size > 1:
        size, remainder = divmod(size, p)
        assert not remainder
        ans += 1
    assert size == 1
    return ans


def dot(row, point):
    return sum(i * j for i, j in zip(row, point, strict=True))


@lru_cache(None)
def primitive(previous, modulus):
    """Primitive lattice of the rational nullspace of a list of rows.

    This is computed before reducing. For two unknowns a rank-one
    rational subspace has a primitive integer generator.
    """
    if not previous:
        return frozenset(product(range(modulus), repeat=2)), 2
    a, b = previous[0]
    h = gcd(a, b)
    direction = (b // h, -a // h)
    if any(dot(row, direction) for row in previous):
        return frozenset({(0, 0)}), 0
    return frozenset(
        (i * direction[0] % modulus, i * direction[1] % modulus)
        for i in range(modulus)
    ), 1


def ordered(p, t, rows):
    """Theorem 3. Impose T_i x = 0 on two unknowns, in order."""
    modulus = p**t
    fresh, _ = primitive((), modulus)
    full = frozenset(range(modulus))
    zero = frozenset({0})
    debit = distance = hidden = excess = 0
    for i, row in enumerate(rows):
        before, r = primitive(rows[:i], modulus)
        after, s = primitive(rows[: i + 1], modulus)
        expected = full if r > s else zero
        output = {dot(row, x) % modulus for x in fresh}
        common = {dot(row, x) % modulus for x in before}
        fresh = frozenset(x for x in fresh if dot(row, x) % modulus == 0)
        assert before and after <= fresh and common <= expected & output
        # These are subgroups of a cyclic p-group, hence nested.
        big, small = sorted((expected, output), key=len, reverse=True)
        assert small <= big
        gap = length(len(expected), p) - length(len(common), p)
        new_excess = length(len(fresh), p) - t * s
        assert length(len(output), p) - length(len(common), p) == (
            gap + excess - new_excess
        )
        excess = new_excess
        debit += gap
        distance += length(len(big), p) - length(len(small), p)
        hidden += length(len(small), p) - length(len(common), p)
    assert 2 * debit == distance + 2 * hidden + excess
    return debit, distance, hidden, excess


def check_ordered():
    count = 0
    for p in (2, 3, 5, 7):
        assert ordered(p, 1, ((p, 0), (1, p), (0, 1))) == (2, 2, 1, 0)
        choices = ((p, 0), (1, p), (0, 1), (p, -p), (1, 0), (0, p**2))
        for t in (1, 2, 3):
            if p**t > 32:
                continue
            for rows in product(choices, repeat=3):
                ordered(p, t, rows)
                count += 1
    return count


def check_graphs():
    """Theorems 7 and 17 and Lemma 32 on Z/p^n, all marked pairs."""
    count = 0
    # Compare normalized lengths. No logarithms enter these checks.
    for p, n in ((2, 4), (3, 3), (5, 2), (7, 2)):
        mod = p**n
        graph = [
            frozenset((i, a * i % mod) for i in range(mod))
            for a in range(mod)
        ]
        for a, b in combinations(range(mod), 2):
            divisor = gcd(a - b, mod)
            ell = length(divisor, p)
            common = graph[a] & graph[b]
            total = {
                ((u + v) % mod, (x + y) % mod)
                for u, x in graph[a] for v, y in graph[b]
            }
            # Retain the graph of the common slope and its original
            # second coordinate, even when the lengths agree.
            r = a % divisor
            assert common == {(i, j) for i, j in graph[r] if divisor * i % mod == 0}
            assert total == {
                (i, (j + z) % mod)
                for i, j in graph[r] for z in range(0, mod, divisor)
            }
            assert length(len(total), p) - length(len(common), p) == 2 * (n - ell)
            count += 1
    return count


def check_ramified():
    """Corollary 8 for O = Z_p[pi], pi^2 = p, with the original basis 1, pi."""
    count = 0
    for p, n in ((2, 2), (3, 2), (7, 1)):
        m = p**n
        ring = list(product(range(m), repeat=2))
        graphs = {}
        for a, b in ring:
            # First form the matrix over Z / p^n from the two basis images.
            matrix = ((a, b * p), (b, a))
            graphs[a, b] = {
                (z, tuple(dot(row, z) % m for row in matrix)) for z in ring
            }
        for u, v in combinations(ring, 2):
            c, d = (x - y for x, y in zip(u, v, strict=True))
            # The valuation in the extension is computed independently.
            order = min(2 * length(gcd(c, m), p), 1 + 2 * length(gcd(d, m), p))
            assert length(len(graphs[u] & graphs[v]), p) == order
            assert {
                point for point, output in graphs[u] if (point, output) in graphs[v]
            } == {
                (x, y) for x, y in ring if (c*x + p*d*y) % m == (d*x + c*y) % m == 0
            }
            count += 1
    return count


def check_lines():
    """Ordinary lines in mixed charts, with one simultaneous system of congruences."""
    vectors = [(2, 7), (7, 2), (1, 0), (0, 1), (2, 1), (1, 7), (4, -7)]
    moduli = ((2, 3), (3, 2), (7, 1))
    modulus = 8 * 9 * 7
    count = 0
    for a, b, c in product(vectors, repeat=3):
        index = 1
        allowed = set(range(modulus))
        for (p, n), vector in zip(moduli, (b, c, b), strict=True):
            m = p**n
            image = {(j * vector[0] % m, j * vector[1] % m) for j in range(m)}
            allowed = {i for i in allowed if (i * a[0] % m, i * a[1] % m) in image}
            index *= m // gcd(m, a[0] * vector[1] - a[1] * vector[0])
        assert len(allowed) * index == modulus
        assert allowed == set(range(0, modulus, index))
        count += 1
    return count


# Represent F_2^3 by three bits. A subspace is the set of its elements.
ORIGIN = frozenset({0})
SPACE = frozenset(range(8))


def join(a, b):
    return frozenset(x ^ y for x in a for y in b)


def span(*vectors):
    out = ORIGIN
    for v in vectors:
        out = join(out, {0, v})
    return out


def rk(a):
    return length(len(a), 2)


def subspaces(vectors):
    seen = {ORIGIN}
    for v in vectors:
        seen.update(join(a, {0, v}) for a in list(seen))
    return sorted(seen, key=lambda a: (rk(a), sorted(a)))


def flag(basis, levels):
    """Sum of c 1_D on a nested chain, from lowest level to highest."""
    assert len(basis) == len(levels) == 3 and span(*basis) == SPACE
    previous = Q(0)
    out = []
    for i, t in enumerate(levels):
        if i:
            assert t >= previous
        out.append((span(*basis[i:]), t - previous))
        previous = t
    return out


def pair(x, y):
    return sum(c * d * rk(a & b) for a, c in x for b, d in y)


def value(x, a):
    return pair(x, [(a, Q(1))])


def largest(domain, scores):
    best = max(scores[a] for a in domain)
    maximizers = [a for a in domain if scores[a] == best]
    ans = max(maximizers, key=rk)
    assert all(a <= ans for a in maximizers)
    return ans


def cost(a):
    # A nonnegative submodular cost, zero on the full and zero spaces.
    r = rk(a)
    coordinate_ranks = sum(rk(a & span(i)) for i in (1, 2, 4))
    return Q(r * (3 - r), 2) + (r - coordinate_ranks)


def maximize(domain, scores):
    """All possible changes in the maximum of b(A) - a rk(A)."""
    knots = sorted({
        Q(scores[u] - scores[v], rk(u) - rk(v))
        for u, v in combinations(domain, 2) if rk(u) != rk(v)
    })
    z = []
    previous = Q(0)
    for t, above in zip(knots, knots[1:] + [knots[-1] + 1], strict=True):
        at = largest(domain, {u: scores[u] - t * rk(u) for u in domain})
        right = largest(domain, {u: scores[u] - (t + above) * rk(u) / 2 for u in domain})
        assert right <= at
        if at != right:
            z.append((at, t - previous))
            previous = t
    assert z[0][0] == SPACE
    assert all(scores[a] <= value(z, a) for a in domain)
    assert all(scores[a] == value(z, a) for a, _ in z)
    return z


def check_maximum():
    """Theorems 26 and 29, including ties and a proper horizontal image."""
    vertical = subspaces(range(1, 8))
    coordinates = subspaces((1, 2, 4))
    assert len(vertical) == 16 and len(coordinates) == 8
    for a, b in product(vertical, repeat=2):
        assert cost(join(a, b)) + cost(a & b) <= cost(a) + cost(b)
    count = 0
    for domain in (coordinates, vertical):
        pairs = [(a, b) for a in domain for b in vertical if b <= a]
        for basis in ((1, 2, 4), (3, 5, 7), (7, 2, 6)):
            levels = (Q(-2), Q(1), Q(7, 2))
            x = flag(basis, levels)
            move = flag((1, 5, 6), (Q(-1), Q(-1, 2), Q(2)))
            for local in ([], move):
                shifted = {a: cost(a) - value(local, a) for a in domain}
                for s in (Q(1, 3), Q(2)):
                    scores = {a: value(x, a) - s * shifted[a] for a in domain}
                    z = maximize(domain, scores)
                    # Direct evaluation of the minimum and of its supporting
                    # inequality for a collection of competing flags.
                    for u in [z, [], *[[(a, Q(3))] for a in domain]]:
                        price = sum(c * shifted[a] for a, c in u)
                        assert pair(x, u) - s * price <= pair(z, u)
                        if u == z:
                            assert pair(x, z) - s * price == pair(z, z)
                    for d in (Q(-5), *levels, Q(2), Q(5)):
                        clamp = flag(basis, [max(t, d) for t in levels])
                        cut = span(*(i for i, t in zip(basis, levels, strict=True) if t >= d))
                        for level in (Q(-6), d, Q(0), Q(8)):
                            h = {
                                a: value(clamp, a) - s * shifted[a] - level * rk(a)
                                for a in domain
                            }
                            a_star = largest(domain, h)
                            b_star = a_star & cut
                            # Enumerate the original two-variable problem
                            # independently. theta = 3/2 and b = d + s theta.
                            theta = Q(3, 2)
                            raw = {}
                            for a, b in pairs:
                                loss = rk(a) - rk(b)
                                raw[a, b] = (
                                    value(x, b) - s * (shifted[a] + theta * loss)
                                    - level * rk(a) + (d + s * theta) * loss
                                )
                            best = max(raw.values())
                            assert best == h[a_star] == raw[a_star, b_star]
                            assert all(
                                a <= a_star and b <= b_star
                                for (a, b), v in raw.items() if v == best
                            )
                            if not local and level < d:
                                assert a_star == SPACE and b_star == cut
                            count += 1
    return count


if __name__ == "__main__":
    print("Ordered systems:", check_ordered())
    print("Pairs of distinct scalar graphs:", check_graphs())
    print("Ramified graph intersections:", check_ramified())
    print("Simultaneous line conditions:", check_lines())
    print("Two-variable maxima:", check_maximum())
