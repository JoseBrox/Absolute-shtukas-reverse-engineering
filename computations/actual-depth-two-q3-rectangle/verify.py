#!/usr/bin/env python3
"""Exact two-clock and ordinary colon arithmetic for the fixed q=3 fixture.

Python standard library only. This checks rational strict clock laws
and their clipped exponents; it does not simulate the actual Gaussian
score cuts or replace the original right/left physical graph argument.
"""
from fractions import Fraction as F
from math import comb

R, L = F(1, 18), F(1, 3)


def convolution(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return tuple(out)


def binom(n, p):
    return tuple(comb(n, k) * p**k * (1-p)**(n-k) for k in range(n+1))


def cap(law, h, shift=0):
    return sum(weight * min(h, max(0, j-shift)) for j, weight in enumerate(law))


def cap_as_tail_sum(law, h, shift=0):
    return sum(sum(law[shift+j:]) for j in range(1, h+1))


def main():
    one_slot = convolution(binom(1, R), binom(1, L))
    assert one_slot == (F(17, 27), F(19, 54), F(1, 54))
    assert sum(i * p for i, p in enumerate(one_slot)) == F(7, 18)
    assert cap(one_slot, 1) == F(10, 27)
    assert cap(one_slot, 2) == F(7, 18)
    print("Strict one-slot probabilities at exponents 0,1,2:", *one_slot)
    print("Strict normalized one-slot caps at depths 1,2:", cap(one_slot, 1), cap(one_slot, 2))

    # First build literal product exponent weights, then independently compare
    # to the sum of the two binomials. Colon means subtract the conductor
    # exponent 2k before clipping, never a new equation modulo p^h.
    law = (F(1),)
    checked = 0
    for n in range(1, 9):
        law = convolution(law, one_slot)
        assert law == convolution(binom(n, R), binom(n, L))
        assert sum(law) == 1 and law[-1] > 0
        assert cap(law, 2*n) == n * F(7, 18)
        for h in range(2*n+2):
            for bad in range(n+1):
                shift = 2*bad
                observed = cap(law, h, shift)
                assert observed == cap_as_tail_sum(law, h, shift)
                assert 0 <= cap(law, h)-observed <= shift
                checked += 1
    print(checked, "exact finite depth/ordinary-colon clock comparisons")

    # Exact mesh and incidence arithmetic (times sigma for the physical
    # score changes, or sigma/N for a per-slot mean change).
    assert F(17, 8)*F(13, 5) < 6
    assert 6 + 2 < 24 and 12 + 9 < 24
    assert F(5, 6)*F(404, 480) == F(101, 144)
    assert F(2, 3)*F(1, 4800) == F(1, 7200)
    assert F(4, 480) == F(1, 120)
    print("Mesh tightening 24 sigma; label incidence 101/144; jump masses 1/7200 and 1/120.")


if __name__ == "__main__":
    main()
