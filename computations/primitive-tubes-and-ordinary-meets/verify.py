#!/usr/bin/env python3
"""Exact coefficient replay for the AP27Q conductor-4 primitive-strip example.

The physical bands and their simultaneous positive-rank test strip are proved
in the text. This script checks the integer matrices only, not a surrogate
physical score law.
"""
from fractions import Fraction as F
from sympy import Matrix, kronecker_product
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.domains import ZZ

P = 2
A = (
    Matrix([[1, 0], [0, 4]]),
    Matrix([[1, 0], [2, 4]]),
    Matrix([[0, 4], [1, 0]]),
    Matrix([[1, 0], [1, 4]]),
)

CASES = {
    (0, 1): (3, 10, 30, 76),
    (0, 2): (4, 12, 36, 88),
    (0, 2, 3): (4, 14, 38, 98),
    (0, 1, 2, 3): (4, 14, 39, 99),
}


def integ(m):
    assert all(x.q == 1 for x in m)
    return m.applyfunc(int)


def vp(n):
    n = abs(int(n))
    assert n != 0
    e = 0
    while n % P == 0:
        n //= P
        e += 1
    return e


def tp(m, n):
    out = Matrix([[1]])
    for _ in range(n):
        out = kronecker_product(out, m)
    return out


def meet(tensors, inds, n):
    floor = P ** (2 * n)
    cols = integ(Matrix.hstack(*(floor * tensors[i].T.inv() for i in inds)))
    dual_hnf = hermite_normal_form(cols)
    basis = hermite_normal_form(integ(floor * dual_hnf.T.inv()))
    assert all(all(x.q == 1 for x in tensors[i].inv() * basis) for i in inds)
    return basis


def label_for_interval(partition, strip):
    a, b, c = partition
    lo, hi = strip
    if hi <= a:
        return 0
    if a <= lo and hi <= b:
        return 1
    if b <= lo and hi <= c:
        return 2
    if c <= lo:
        return 3
    raise AssertionError("not inside one band")


if __name__ == "__main__":
    strip = (F(69, 100), F(71, 100))
    triples = tuple(
        tuple(F(k, 100) for k in row)
        for row in ((72, 74, 76), (64, 72, 74), (62, 65, 74), (62, 64, 66))
    )
    assert tuple(label_for_interval(row, strip) for row in triples) == (0, 1, 2, 3)
    print("All four marked lattices occur on the same mass strip (69/100,71/100).")
    relative = []
    for m in A[1:]:
        d = smith_normal_form(integ(4 * A[0].inv() * m), domain=ZZ)
        relative.append(tuple(vp(d[i, i]) - 2 for i in range(2)))
    assert relative == [(-1, 1), (-2, 2), (-2, 2)]
    print("Relative Smith exponents against A0:", relative)
    results = {inds: [] for inds in CASES}
    single = []
    for n in range(1, 5):
        tensors = [tp(m, n) for m in A]
        single.append(vp(tensors[0].det()))
        for inds in CASES:
            results[inds].append(vp(meet(tensors, inds, n).det()))
    assert tuple(single) == (2, 8, 24, 64)
    print("Individual tensor lengths, N=1..4:", tuple(single))
    for inds, expected in CASES.items():
        assert tuple(results[inds]) == expected
        print(f"Ordinary meet {inds}, N=1..4:", expected)
