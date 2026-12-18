#!/usr/bin/env python3
"""Exact arithmetic controls, not a prime-band evaluation or zero certificate."""
from fractions import Fraction as F
from itertools import product
from math import ceil, factorial


def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def scale(a, z):
    return a * z[0], a * z[1]


def norm2(z):
    return z[0] ** 2 + z[1] ** 2


def dot(z, w):
    return z[0] * w[0] + z[1] * w[1]


def root_gap_gt(x, y, b):
    """Whether sqrt(x)-sqrt(y)>b for nonnegative rational x,y,b."""
    k = x - y - b**2
    return k > 0 and k**2 > 4 * b**2 * y


def threshold_order(z, w):
    x, y = norm2(z), norm2(w)
    if root_gap_gt(x, y, F(1, 24)):
        return 1
    if root_gap_gt(y, x, F(1, 24)):
        return -1
    return 0


def sign(x):
    return (x > 0) - (x < 0)


def chi5(p):
    return {0: 0, 1: 1, 2: -1, 3: -1, 4: 1}[p % 5]


def check_quadratic():
    for p, local_type in ((2, -1), (3, -1), (5, 0), (11, 1), (19, 1)):
        assert chi5(p) == local_type
        for j in range(1, 13):
            nj, dj = 1 + chi5(p)**j, 1 - chi5(p)**j
            expected = (1, 1) if p == 5 else ((2, 0) if local_type**j == 1 else (0, 2))
            assert (nj, dj) == expected
    # From the actual parity chi5(-1)=+1 and the known trivial-factor poles.
    assert chi5(-1) == 1
    zeta_boundary, chi_boundary = (1 - 1, -1), (1 - 0, 0)
    assert add(zeta_boundary, chi_boundary) == (1, -1)
    assert add(zeta_boundary, scale(-1, chi_boundary)) == (-1, -1)


OMEGA = ((1, 0), (0, 1), (-1, -1))  # 1, omega, omega^2, omega^2=-1-omega


def mul_omega(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c - b * d


def check_cubic():
    log_3 = {pow(3, a, 7): a for a in range(6)}
    assert len(log_3) == 6 and log_3[6] == 3   # order-three character is even
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for j in range(1, 10):
            if p == 7:
                # Both primitive nontrivial characters are ramified, so no invariant line.
                u = v = (0, 0)
            else:
                a = log_3[p % 7]
                u, v = OMEGA[j * a % 3], OMEGA[-j * a % 3]
            assert add(u, v)[1] == 0
            diff = add(u, scale(-1, v))
            assert diff[1] == 2 * diff[0]  # pure imaginary, not identically zero
    p, j = 2, 2
    u = OMEGA[j * log_3[p] % 3]
    assert mul_omega(u, OMEGA[j]) == (1, 0)  # formal phase p^(-it)=omega
    assert mul_omega(u, OMEGA[1]) != (1, 0)  # wrong: one twist for every power


def check_constants():
    assert F(11, 12)**8 < F(1, 2)
    assert sum(F(1, factorial(j)) for j in range(5)) + F(1, 100) < F(11, 4)
    assert sum(F(1, factorial(j)) for j in range(3)) == F(5, 2)
    assert F(5, 2)**5 > 96
    assert F(1, 10) * (1 - F(25, 80000)) * (1 - F(5, 192)) > F(1, 12)
    assert F(1, 250) < F(1, 24) < F(1, 12) - F(1, 250)
    assert 2 * F(12, 500) + F(12, 500)**2 < 1
    count = 0
    for K, g in product((1, 2, 37, 1500, 10**7, 10**30), (F(1), F(1, 25), F(1, 1000000))):
        target = 131072 * K
        L = (target - 1).bit_length()
        H = ceil(16 * L / g)
        m = g * H // 16
        assert 2**(L - 1) < target <= 2**L
        assert m >= L and H >= 16*L
        assert F(H, 4) + F(H, 2) + F(4*m, g) <= H
        assert F(g, 2*H) * (F(H, 4) + F(16*m, g*g)) <= F(5, 8)
        assert 32*K*(F(1, 2**m) + 2*F(1, 2**(2*L))) < F(1, 1000)
        count += 1
    return count


def check_decision():
    phases = [(F(1), F(0)), (F(-1), F(0)), (F(3, 5), F(4, 5)),
              (F(-5, 13), F(12, 13))]
    amplitudes = [F(1, 12), F(1, 10), F(1)]
    errors = [(F(0), F(0)), (F(1, 1000), F(-1, 1000)),
              (F(-1, 1100), F(1, 1400))]
    assert all(norm2(e) < F(1, 500)**2 for e in errors)
    count = 0
    for n, d, phase, amplitude, err_n, err_d in product(
            (0, 1, 2, 5, 12, 10**9), (-10**9, -9, -2, -1, 0, 1, 2, 9, 10**9),
            phases, amplitudes, errors, errors):
        if (n - d) % 2:
            continue
        ref = scale(-amplitude, phase)
        c_n, c_d = add(scale(n, ref), err_n), add(scale(d, ref), err_d)
        assert threshold_order(c_d, c_n) == sign(abs(d) - n)
        assert (norm2(c_n) > F(1, 24)**2) == bool(n)
        assert (norm2(c_d) > F(1, 24)**2) == bool(d)
        if n and d:
            assert sign(dot(c_n, c_d)) == sign(d)
        count += 1
    return count


if __name__ == "__main__":
    check_quadratic()
    check_cubic()
    print(f"PASS: genuine mod-5 and mod-7 trace controls, "
          f"{check_constants()} budget controls, {check_decision()} exact complex threshold controls")
