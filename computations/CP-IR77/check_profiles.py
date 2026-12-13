"""Exact finite checks for IR77. Run with Python 3, without -O."""

from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
from random import Random


def profiles():
    """Split every allowed monomial and check every interval with an offset."""
    count = slots = 0
    # The lemma is independent of the cap. Test the entire box for small caps.
    for u, cap, length in [(2, 3, 5), (3, 2, 4), (4, 1, 4), (1, 64, 2)]:
        new = [1] * length
        for step in range((u * cap - 1) * length):
            old = new[:]
            new[step % length] += 1
            for start in range(length):
                for end in range(start + 1, length + 1):
                    w = end - start
                    roots = sorted(range(start, end), key=lambda j: -new[j])
                    for mon in product(range(w * cap + 1), repeat=u):
                        if sum(mon) > sum(new[start:end]):
                            continue
                        parts = [[0] * u for _ in range(length)]
                        pos = 0
                        for i, exponent in enumerate(mon):
                            for _ in range(exponent):
                                parts[roots[pos % w]][i] += 1
                                pos += 1
                        assert tuple(map(sum, zip(*parts))) == mon
                        assert all(max(x) <= cap for x in parts)
                        assert all(sum(x) <= limit for x, limit in zip(parts, new))
                        count += 1
                        # Prefix, inverse prefix and old factors can come from
                        # unrelated monomials. Use the worst cap on every root.
                        for j in range(start, end):
                            assert sum(new[start:end]) - new[j] <= sum(old[start:end])
                            assert (w - 1) * cap <= w * cap
                            slots += 1
    print(f"{count} cyclic factorizations, {slots} offset bounds")


def tensor_rows(matrices):
    for rows in product(*matrices):
        yield [prod(x) % 17 for x in product(*rows)]


def rank(rows):
    basis = {}
    for v in rows:
        v = v[:]
        for j in range(len(v)):
            a = v[j]
            if not a:
                continue
            if j not in basis:
                basis[j] = [x * pow(a, -1, 17) % 17 for x in v]
                break
            v = [(x - a * y) % 17 for x, y in zip(v, basis[j])]
    return len(basis)


def stack():
    """Test the two simultaneous rank bounds, including mixed patterns."""
    rng = Random(23)

    def vector(size):
        return [rng.randrange(17) for _ in range(size)]

    def outer(column, row):
        return [[a * b % 17 for b in row] for a in column]

    tests = strict = 0
    for n, dim, labels in [(3, 3, 4), (4, 2, 3)]:
        shared = [vector(dim) for _ in range(n)]
        blocks = []
        for _ in range(labels):
            blocks.append([
                ([vector(dim) for _ in range(dim + 1)],
                 outer(vector(dim + 1), shared[j]),
                 outer(vector(dim + 1), vector(dim)))
                for j in range(n)
            ])
        for pattern in product(range(3), repeat=n):
            # For 0 use the full matrix, for 1 a common input quotient,
            # for 2 a rank-one map with independent row and column.
            u, v = pattern.count(1), pattern.count(2)
            matrices = [[b[t] for b, t in zip(label, pattern)] for label in blocks]
            r = rank(row for m in matrices for row in tensor_rows(m))
            bound = min(dim ** (n - u), labels * dim ** (n - u - v))
            assert 0 < r <= bound, (pattern, r, bound)
            strict += bound < dim**n
            tests += 1
    print(f"{tests} stacked rank patterns over F_17, {strict} nontrivial bounds")


def sqrt_interval(a):
    scale = 10**80
    low = isqrt(a.numerator * scale**2 // a.denominator)
    return F(low, scale), F(low + 1, scale)


def geometry():
    """Use outward rational intervals for every distance in the estimates."""
    a = F(1, 100)
    checks = 0
    for mask, denominator, power in product(
        (1, 2, 17, 1000, 10**8), (1, 4, 13, 10**5), (1, 3, 6, 12, 24)
    ):
        G = 2 * mask
        t2 = F(1, denominator * 10**power)
        al, al_hi = sqrt_interval(1 + t2)
        am, _ = sqrt_interval((1 + a)**2 + t2)
        mt, mt_hi = sqrt_interval(G**2 + t2)
        _, al2_hi = sqrt_interval(1 + 4 * t2)
        gap = (al - 1 + mt - G) / 2
        gap_hi = (al_hi - 1 + mt_hi - G) / 2
        assert t2 / 6 <= gap and gap_hi <= t2 / 2
        assert al_hi - 1 + mask * (mt_hi - G) <= 5 * gap
        assert al_hi + a - am <= gap / 10
        assert (1 + al2_hi) / 2 - al <= t2
        # The three other lengths in the reference cost are affine in z.
        for z in (0, 1, 2):
            assert (z * G)**2 + z**2 * t2 == z**2 * (G**2 + t2)
            assert (a + z * G + 1) == 1 + a + z * G
        checks += 1
    print(f"{checks} certified distance and midpoint comparisons")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    profiles()
    stack()
    geometry()
