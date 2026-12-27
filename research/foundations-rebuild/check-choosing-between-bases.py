"""Finite checks for AP-007.32t. Python 3, standard library only.

Check pivot elimination and the projections on actual column vectors.
Independently compare the allowed blocks with all translates of their
missing positions on small exterior sectors. No spectral price is sampled.
"""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, prod


def reduce_list(columns, order):
    """Eliminate earlier pivots and track the support of the input maps."""
    pivots = {}
    supports = {}
    for j in order:
        column = list(map(Fraction, columns[j]))
        coefficients = {j: Fraction(1)}
        for p, (earlier, previous) in pivots.items():
            factor = column[p]
            column = [a - factor * b for a, b in zip(column, earlier)]
            for i, t in previous.items():
                coefficients[i] = coefficients.get(i, 0) - factor * t
        p = next(k for k, a in enumerate(column) if a)
        pivot = column[p]
        new = [a / pivot for a in column]
        transform = {i: t / pivot for i, t in coefficients.items() if t}
        assert all(order.index(i) <= order.index(j) for i in transform)
        for k, a in enumerate(new):
            assert sum(t * columns[i][k] for i, t in transform.items()) == a
        pivots[p] = new, transform
        supports[j] = p, {k: a for k, a in enumerate(new) if a}
    return supports


def test_pivots(first, second, common):
    d = len(first[0])
    result = 0
    for u, v in product(permutations(range(len(first))),
                        permutations(range(len(second)))):
        a = reduce_list(first, u)
        b = reduce_list(second, v)
        pivot_a = {p for p, _ in a.values()}
        pivot_b = {p for p, _ in b.values()}
        assert pivot_a | pivot_b == set(range(d))
        assert pivot_a & pivot_b == set(common)
        columns = []
        for p, column in list(a.values()) + list(b.values()):
            columns.extend([(p, column)] * (1 if p in common else 2))
        # One order suffices here. A simultaneous permutation of the
        # columns and row choices preserves the product and margins.
        survivors = []
        for rows in product(*(column for _, column in columns)):
            if all(rows.count(i) == 2 for i in range(d)):
                coefficient = prod(c[j] for j, (_, c) in zip(rows, columns))
                survivors.append((rows, coefficient))
        assert survivors == [(tuple(p for p, _ in columns), 1)]
        result += 1
    return result


def test_partition(d, n, k):
    positions = range(d * n)
    omitted = set(product(*(range(i * d, (i + 1) * d) for i in range(n))))
    assert len(omitted) == d**n
    received = set()
    for missing in combinations(positions, n):
        # Choose one translate by sending the first position of block
        # i to missing[i]. This choice works for every input split.
        perm = dict(zip(range(0, d * n, d), missing))
        perm.update(zip(sorted(set(positions) - perm.keys()),
                        sorted(set(positions) - set(missing))))
        assert sorted(perm.values()) == list(positions)
        for mask in combinations(range(n), k):
            left = tuple(perm[d * i] for i in mask)
            right = tuple(perm[d * i] for i in range(n) if i not in mask)
            received.add((left, right, tuple(sorted(set(positions) - set(missing)))))
    exact = {(left, right, tuple(sorted(set(positions) - set(left) - set(right))))
             for left in combinations(positions, k)
             for right in combinations(sorted(set(positions) - set(left)), n - k)}
    assert received == exact
    assert len(exact) == comb(d * n, n) * comb(n, k)
    return len(exact)


def main():
    pivot_checks = test_pivots([(1, 2), (3, 5)], [(2, 1), (-1, 2)], [0, 1])
    pivot_checks += test_pivots(
        [(1, 0, 2, 3), (2, 0, 1, 4), (3, 0, 1, 2)],
        [(0, 2, 1, 3), (0, 1, 2, 4), (0, 2, 1, -1)], [2, 3])
    terms = sum(test_partition(d, n, k)
                for d in (2, 3, 4) for n in range(1, 5) for k in range(n + 1))
    print(f"Checked {pivot_checks} pairs of pivot orders and {terms} partition terms.")


if __name__ == "__main__":
    main()
