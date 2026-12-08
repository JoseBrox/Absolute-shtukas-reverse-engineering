#!/usr/bin/env python3
"""Exact finite checks for CP-010, K4 and K6. Python 3 standard library.

Run: python3 computations/check_kummer_character.py
These test integer identities only, not the global positivity conjecture.
"""
from fractions import Fraction
from math import gcd


def check_floors():
    count = 0
    for n in (3, 5, 7, 11, 13):
        for k in range(101):
            index = n * sum(i * k // n for i in range(n))
            e = n // gcd(n, k)
            assert 2 * index == n * (n - 1) * k - n * n * (e - 1) // e
            for i in range(n):
                for j in range(n):
                    weights = [
                        Fraction(i, n),
                        Fraction(j, n),
                        Fraction(n - 3 - i - j, n),
                    ]
                    fractions = [w - w.__floor__() for w in weights]
                    assert sum(fractions) == Fraction(n - 3, n) - weights[-1].__floor__()
                    for w, f in zip(weights, fractions):
                        assert (k * w).__floor__() - k * w.__floor__() == (k * f).__floor__()
                    count += 1
    print("Exact floor/index and boundary-weight checks:", count)
    assert count == 37673


def check_trace():
    count = 0
    for n in (3, 5, 7, 11):
        for u, v in [(2, -1), (8, -7), (81, -80), (1, -1), (-3, 4)]:
            # The trace Gram matrix is a monomial matrix: compute its exact
            # determinant using the unique nonzero entry per row.
            ij = [(i, j) for i in range(n) for j in range(n)]
            idx = {a: k for k, a in enumerate(ij)}
            perm = [idx[(-i % n, -j % n)] for i, j in ij]
            inversions = sum(
                perm[k] > perm[l]
                for k in range(len(perm))
                for l in range(k + 1, len(perm))
            )
            det = (-1) ** inversions
            for (i, j), q in zip(ij, perm):
                a, b = ij[q]
                det *= n * n * u ** ((i + a) // n) * v ** ((j + b) // n)
            assert abs(det) == abs(n ** (2 * n * n) * u ** (n * (n - 1)) * v ** (n * (n - 1)))
            count += 1
    print("Exact trace determinants:", count)
    assert count == 20


if __name__ == "__main__":
    check_floors()
    check_trace()
