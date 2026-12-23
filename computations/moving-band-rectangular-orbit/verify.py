#!/usr/bin/env python3
"""Exact coefficient replay for AP26W. Standard library only.

These are checks of literal signed matrices and incidence. The common integer
denominator in the finite Gram test is a test capacity, not a surrogate for
the Gaussian sector weights in the theorem.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd


RIGHT = (
    (1, 2, 0), (1, 0, 0), (1, 1, 1),
    (0, 1, 0), (1, 0, 3), (0, 0, 1),
)
Q = (2, 2, 7, 2, 2, 2)  # 1+, 1-, 2+, 2-, 3+, 3-
COL = {
    (r, j): tuple(a * b for a in RIGHT[r] for b in left)
    for r in range(6)
    for j, left in enumerate(((1, 0), (0, 1), (1, 1), (1, Q[r])), 1)
}
STATES = (
    ("P1 repair", (0, 2, 4), 1, 2),
    ("P1 rest", (0, 2, 4), None, None),
    ("H12", (1, 2, 4), 0, 2),
    ("H23 repair", (1, 3, 4), 0, 3),
    ("H23 rest", (1, 3, 4), None, None),
    ("Q3", (1, 3, 5), None, None),
)
ROWS = tuple(range(6))


def determinant(a):
    """Signed integer Bareiss determinant, with row pivoting."""
    a = [list(row) for row in a]
    n = len(a)
    if n == 0:
        return 1
    sign, old = 1, 1
    for k in range(n - 1):
        p = next((p for p in range(k, n) if a[p][k]), None)
        if p is None:
            return 0
        if p != k:
            a[p], a[k] = a[k], a[p]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pivot - a[i][k] * a[k][j]
                assert num % old == 0
                a[i][j] = num // old
            a[i][k] = 0
        old = pivot
    return sign * a[-1][-1]


def matrix(labels):
    return tuple(tuple(COL[label][i] for label in labels) for i in ROWS)


def submatrix(a, rows, columns):
    return tuple(tuple(a[r][c] for c in columns) for r in rows)


def sector_labels(right_ids, leaf, incoming, receiver):
    def pair(r):
        if leaf == "P" or (leaf in ("D", "B") and r < 2):
            return 1, 4
        if leaf == "Q":
            return 2, 3
        return 1, 3

    labels = [(r, j) for r in right_ids for j in pair(r)]
    if incoming is not None and leaf in ("P", "B"):
        labels[labels.index((receiver, 4 if leaf == "P" else 3))] = incoming, 4
    assert len(set(labels)) == 6
    if leaf == "P":
        assert all(j in (1, 4) for _, j in labels)
    if leaf == "Q":
        assert all(j in (2, 3) for _, j in labels)
    return tuple(labels)


def partitions(rows):
    if not rows:
        yield ()
        return
    first, *rest = rows
    for p in partitions(rest):
        yield ((first,),) + p
        for i, b in enumerate(p):
            yield p[:i] + ((first,) + b,) + p[i + 1:]


def weighted_gram_entry(row, other, weight):
    return sum(weight[label] * COL[label][row] * COL[label][other] for label in weight)


def main():
    sectors = {}
    for name, right_ids, incoming, receiver in STATES:
        for leaf in ("P", "D", "H", "Q") + (("B",) if incoming is not None else ()):
            labels = sector_labels(right_ids, leaf, incoming, receiver)
            a = matrix(labels)
            assert determinant(a)
            minors = {
                (rs, cs): determinant(submatrix(a, rs, cs))
                for k in range(1, 7)
                for rs in combinations(ROWS, k)
                for cs in combinations(ROWS, k)
            }
            sectors[name, leaf] = labels, a, minors
    assert len(sectors) == 27
    assert sum(len(m) for _, _, m in sectors.values()) == 24921
    for name, top, band in (("P1 repair", 48, 24), ("H12", 144, 72),
                             ("H23 repair", 144, 72)):
        assert abs(determinant(sectors[name, "P"][1])) == top
        assert abs(determinant(sectors[name, "B"][1])) == band

    incidence = Counter(label for labels, _, _ in sectors.values() for label in labels)
    den = max(incidence.values())
    price = {(r, j): 7 + 3 * (r + 1) * (j + 1)**2 + (r + 1)**2 * j for r, j in COL}
    assert price[0, 1] * price[1, 2] != price[0, 2] * price[1, 1]
    full_gram = {(r, s): weighted_gram_entry(r, s, price) for r in ROWS for s in ROWS}
    perms = list(permutations(ROWS))
    npart = ngroup = nminor = 0
    for partition in partitions(ROWS):
        npart += 1
        counts = [Counter() for _ in partition]
        for labels, _, minors in sectors.values():
            for perm in perms:
                lo = 0
                chosen = []
                for rows in partition:
                    hi = lo + len(rows)
                    columns = tuple(sorted(perm[lo:hi]))
                    lo = hi
                    if not minors[rows, columns]:
                        break
                    chosen.append(columns)
                if len(chosen) == len(partition):
                    break
            else:
                raise AssertionError("no nonzero block Laplace allocation")
            for count, columns in zip(counts, chosen):
                count.update(labels[j] for j in columns)
                nminor += 1
        for rows, count in zip(partition, counts):
            ngroup += 1
            assert all(n <= incidence[label] <= den for label, n in count.items())
            paid = {label: count[label] * price[label] for label in COL}
            unused = {label: (den - count[label]) * price[label] for label in COL}
            assert all(x >= 0 for x in unused.values())
            for r in rows:
                for s in rows:
                    assert den * full_gram[r, s] - weighted_gram_entry(r, s, paid) == \
                        weighted_gram_entry(r, s, unused)
    assert (npart, ngroup, nminor, den) == (203, 674, 18198, 18)

    # Literal opposite-frame H23 control, w=3/4, t2=2, V=1.
    z0, z1 = F(1, 24), F(1, 12)
    dmin, dmax = F(1, 4) - F(3, 2)*z1, F(1, 4) - F(3, 2)*z0
    assert (dmin, dmax) == (F(1, 8), F(3, 16))
    assert 2*F(-1, 20) + dmin == F(1, 40)
    assert 2*F(-1, 10) + dmax == -F(1, 80)
    for leaf, expected_label, entry, full in (
        ("D", (3, 3), 1, 18),
        ("B", (0, 4), 4, 72),
    ):
        labels, a, _ = sectors["H23 repair", leaf]
        c = labels.index(expected_label)
        row = 3  # e2 tensor e2 in the original row order
        assert a[row][c] == entry and gcd(*a[row]) == entry
        assert sum(x != 0 for x in a[row]) == 1
        cofactor = (-1)**(row+c) * determinant(submatrix(
            a, tuple(i for i in ROWS if i != row), tuple(i for i in ROWS if i != c)
        ))
        assert cofactor == 18 and determinant(a) == full
    print("27 sectors; 24921 signed minors; 203 row partitions")
    print("674 assigned group instances; 18198 nonzero sector/group minors")
    print("exact finite Gram residuals on the original labels: passed")
    print("H23 hostile row: entries 1 and 4; same signed cofactor 18; determinants 18 and 72")


if __name__ == "__main__":
    main()
