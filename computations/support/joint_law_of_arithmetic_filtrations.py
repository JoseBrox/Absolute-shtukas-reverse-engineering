#!/usr/bin/env python3
"""Finite checks for The joint law of arithmetic filtrations, AP-007.34x8j20.

All checks use integers, sets and rational numbers. The character modules
in this test are the ordinary ones. The tests do not model infinite rank,
prove convergence of laws, or assume a joint distribution on three lines.
Run with Python 3.10 or later.
"""
from fractions import Fraction as Q
from itertools import product


def length(size, p):
    """Length of a group of known prime power order."""
    result = 0
    assert size > 0
    while size % p == 0:
        result += 1
        size //= p
    assert size == 1
    return result


def line(p, n, d, first, second):
    """The dual of a depth d reading on two residues of depth n."""
    a = p ** (n - d)
    modulus = p**n
    return {((j * a * first) % modulus, (j * a * second) % modulus)
            for j in range(p**d)}


def join(L, M, modulus):
    return {((x + a) % modulus, (y + b) % modulus)
            for x, y in L for a, b in M}


def shear_check(p, n, d, z):
    """The actual change of origin, including the last point."""
    modulus = p**n
    last = p ** (d - 1)
    x = line(p, n, d, 1, z)
    moved = line(p, n, d, 1, z + last)
    y = line(p, n, n, 0, 1)
    h = line(p, n, d - 1, 1, z)
    w = line(p, n, 1, 0, 1)
    assert x != moved and x & moved == h
    assert join(x, moved, modulus) == join(x, w, modulus)
    assert join(x, y, modulus) == join(moved, y, modulus)
    # The join of two rows has a second layer equal to their intersection
    # in the sum of their indicators. Check both layers of C.
    assert join(moved, w, modulus) == join(x, w, modulus)
    assert h <= x and h <= moved
    # Conditional Gram per unit scale, from intersection lengths.
    assert length(len(x & moved), p) == d - 1
    assert length(len(x & y), p) == length(len(moved & y), p) == 0
    for other in range(modulus):
        gap = (other - z) % (p**d)
        r = 0
        while r < d and gap % p == 0:
            gap //= p
            r += 1
        assert length(len(x & line(p, n, d, 1, other)), p) == r


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def rectangle_check(n, d):
    """Use independent increment coordinates of the first flat only."""
    x = [1] * d + [0] * n
    t = [1] * (d + n)
    c = [2] * (d - 1) + [1, 1] + [0] * (n - 1)
    residual = [u - Q(v, 2) for u, v in zip(x, c, strict=True)]
    assert dot(residual, c) == dot(residual, t) == 0
    assert dot(residual, residual) == Q(1, 2)
    a, b, f = dot(t, t), dot(t, c), dot(c, c)
    assert (a, b, f) == (d + n, 2 * d, 4 * d - 2)
    det = a * f - b * b
    if n == 1:
        assert c == t and det == 0
        return
    assert d * n <= det <= 4 * d * n
    assert Q(4*d, 10**4) + Q(4*d, 100) + d + n < Q(22, 10) * d * n


def corner_check(q):
    """The two exact grid indices work for either parity."""
    e = Q(1, 2**30)
    width = Q(1, 8*q)
    i, j = q*q//2, (q*q - 4*q)//2
    assert 0 <= j < i < q*q
    c, cp = ((2*l - q*q)*e / q for l in (i, j))
    assert -e/q <= c <= 0 and cp == c - 4*e
    assert c + cp + width < 2*c - 2*e
    assert c - e - width >= c - 2*e
    assert width**2 / 4096 == Q(1, 2**18 * q*q)


def check_monodromy():
    """Signed turns, including negative start and end coordinates."""
    count = 0
    for u, jump, extra in product(range(13), range(-28, 29), range(-17, 18)):
        start = Q(u, 13)
        s, t = Q(jump, 11), Q(extra, 7)
        l1, v = divmod(start + s, 1)
        l2, w = divmod(v + t, 1)
        assert divmod(start + s + t, 1) == (l1 + l2, w)
        # On Teichmuller generators over degree e the exponents x -> x^(p^j)
        # compose by addition modulo e. This check also includes inverse turns.
        for e in (1, 2, 5):
            n, p = 3, 3
            a = p ** ((n + l1) % e)
            b = p ** (l2 % e)
            c = p ** ((n + l1 + l2) % e)
            assert (a * b - c) % (p**e - 1) == 0
        count += 1
    return count


if __name__ == "__main__":
    total = 0
    for p, n in [(2, 1), (2, 2), (2, 4), (3, 3), (5, 2), (7, 2)]:
        for d in range(1, n + 1):
            for z in range(p**d):
                shear_check(p, n, d, z)
                total += 1
    for n in range(1, 81):
        for d in range(1, n + 1):
            rectangle_check(n, d)
    for q in (2**32, 2**32 + 1, 2**113, 2**113 + 1, 10**80 - 1):
        corner_check(q)
    print(total, "marked shears checked, including all last points")
    print("3240 covariance calculations and 5 grid choices checked")
    print(check_monodromy(), "compositions of signed turns checked")
