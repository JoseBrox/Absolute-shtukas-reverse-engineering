#!/usr/bin/env python3
"""Exact arithmetic checks for the common crossed count-union witness.

This standard-library replay verifies rational margin reserves and the
coefficient part of the mod-p detector. It does not simulate Gaussian
admission, primitive physical graphs, or ordinary window intersections.
"""
from fractions import Fraction as F


def det3(columns):
    a, b, c = columns
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - b[0] * (a[1] * c[2] - a[2] * c[1])
            + c[0] * (a[1] * b[2] - a[2] * b[1]))


def margins():
    # Physical slope bounds (factors of sigma removed).
    sqrt_bound = F(13, 5)
    d0 = F(2, 480) * F(17, 8) * sqrt_bound
    v0 = F(14, 4800) * F(8, 7) * sqrt_bound
    gamma = F(27, 200) - (d0 + v0) / 3
    remainder = (d0**2 + v0**2) / 15
    assert (d0, v0) == (F(221, 9600), F(13, 1500))
    assert gamma == F(1991, 16000) and remainder == F(1394081, 34560000000)
    tests = [
        (F(2, 3), F(715365919, 34560000000), F(1, 50)),
        (F(501, 1000), F(2906479, 34560000000), F(1, 12000)),
    ]
    for theta, exact, bound in tests:
        reserve = (theta - F(1, 2)) * gamma - remainder
        assert reserve == exact and reserve > bound
        assert (2 * theta - 1) * F(27, 400) > reserve
        print(f"theta={theta}: crossed reserve {reserve} > {bound} (in units of sigma)")


def coefficient_detector():
    plus = ((1, 2, 0), (1, 1, 1), (1, 0, 3))
    minus = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    right = (plus, (minus[0], plus[1], plus[2]),
             (minus[0], minus[1], plus[2]), minus)
    determinants = tuple(det3(block) for block in right)
    assert determinants == (-1, 3, 3, 1)
    for p in (2, 7):
        assert all(d % p for d in determinants)
        q = next(q for q in (2, 7, 2) if q % p == 0)
        e1, e2, top4 = (1, 0), (0, 1), (1, q)
        assert e1[1] % p == top4[1] % p == 0
        assert e2[1] % p == 1
        print(f"p={p}: original right blocks are units; top 1/4 vanish "
              "in the second coefficient, literal middle label 2 does not.")


if __name__ == "__main__":
    margins()
    coefficient_detector()
