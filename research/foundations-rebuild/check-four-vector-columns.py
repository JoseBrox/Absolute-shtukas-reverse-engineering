#!/usr/bin/env python3
"""AP-007.23a. Compare (8) with all maximal minors, using only integers.

Each contrast on a two-dimensional block has high line e1, e2 or
e1+e2 and any unimodular complement. Use their actual tensor products
on a four-dimensional block and the common two-row matrix. All shifts
and scores in the computation have been multiplied by four.
"""

from itertools import combinations, product


def tensor(x, y):
    return tuple(i * j for i in x for j in y)


def columns(q):
    e, f, g = (1, 0), (0, 1), (1, 1)
    for v, basis in ((e, (e, f)), (f, (g, f)), (g, (f, e)), ((1, q + 1), (e, f))):
        for x, y in product(basis, repeat=2):
            yield tensor(v, tensor(x, y))


def maximal_minors(q):
    """Expand an exterior product a row at a time in the coordinate basis."""
    minors = {(): 1}
    for size, row in enumerate(zip(*columns(q)), 1):
        next_minors = {}
        for indices in combinations(range(len(row)), size):
            det = sum(
                (-1) ** (size - 1 - i) * row[j] * minors.get(indices[:i] + indices[i + 1 :], 0)
                for i, j in enumerate(indices)
                if row[j]
            )
            if det:
                next_minors[indices] = det
        minors = next_minors
    return minors


def valuation(p, n):
    assert n
    order = 0
    while n % p == 0:
        order += 1
        n //= p
    return order


def check(q):
    minors = maximal_minors(q)
    count = 0
    for p in (2, 3, 5, 7, 11, 13, 29):
        k = 4 * valuation(p, q * (q + 1))
        active = 2 if (q + 1) % p == 0 else 0
        costs = [(idx, 4 * valuation(p, det)) for idx, det in minors.items()]
        for x, y in product((1, 2, 4, 6, 8), (1, 2, 4, 6, 8, 16)):
            # Local coordinates ordered high to low, independently on each side.
            a = tuple(4 * i * x + j * y for i, j in product((1, -1), repeat=2))
            b = tuple(i * x + 4 * j * y for i, j in product((1, -1), repeat=2))
            for u, eta in product({0, k // 2, k, max(k - 4, 0)}, {-4, 0, 2, 4, -k // 2}):
                shifts = [0, eta, 0, 0]
                shifts[active] = -u
                scores = [
                    value + offset
                    for block, offset in zip((a, b, a, (0,) * 4), shifts)
                    for value in block
                ]
                actual = max(sum(scores[i] for i in idx) - c for idx, c in costs)
                # The H,B pair has opposite signs on each ray. No assignment
                # of simultaneous signs to all three actual lines is possible.
                predicted = sum(
                    max(t - u, 0) + max(-t, 0)
                    + max(-s + eta, max(-k, min(t - u, 0)))
                    for t, s in zip(a, b)
                )
                assert actual == predicted, (q, p, x, y, u, eta, actual, predicted)
                count += 1
    return count


if __name__ == "__main__":
    total = sum(check(q) for q in (7, 14, 24, 28))
    print(f"{total} exact comparisons passed")
