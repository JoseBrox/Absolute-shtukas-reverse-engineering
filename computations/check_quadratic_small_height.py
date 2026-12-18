#!/usr/bin/env python3
"""Exact squarefree progression / twisted Jacobi controls; not an asymptotic test."""
from itertools import combinations
from math import gcd, isqrt, prod


q, H = 23, 4096
P = (5, 7, 11, 13, 17)
D = [1+8*q*n for n in range(1, H+1)]
cutoff = isqrt(D[-1])


def mobius(d):
    a, n = 1, d
    for p in range(2, isqrt(d)+1):
        if n % p == 0:
            a, n = -a, n//p
            if n % p == 0:
                return 0
    return -a if n > 1 else a


def leg(a, p):
    return {0: 0, 1: 1, p-1: -1}[pow(a, (p-1)//2, p)]


divisible = {}
for d in range(1, cutoff+1):
    if gcd(8*q, d) == 1:
        dd = d*d
        n0 = (-pow(8*q, -1, dd)) % dd if dd > 1 else 0
        divisible[d] = list(range(n0+dd*(n0 == 0)-1, H, dd))
        assert all(D[i] % dd == 0 for i in divisible[d])

mu = {d: mobius(d) for d in divisible}
sfset = set(range(H))
for d, s in divisible.items():
    if d != 1:
        sfset.difference_update(s)
assert sum(mu[d]*len(s) for d, s in divisible.items()) == len(sfset)
assert all(D[i] % 8 == 1 and leg(D[i], q) == 1 for i in sfset)


def subsets(seq, minsize, maxsize):
    for r in range(minsize, min(maxsize, len(seq))+1):
        yield from combinations(seq, r)


values = {p: [leg(d, p) for d in D] for p in P}
joint_checks, nonunit_checks = 0, 0
for S in subsets(P, 1, 3):
    for E in subsets(tuple(p for p in P if p not in S), 0, 3-len(S)):
        coeff = [
            prod(values[p][i] for p in S) * prod(values[p][i]**2 for p in E)
            for i in range(H)
        ]
        direct = sum(coeff[i] for i in sfset)
        full = sum(mu[d]*sum(coeff[i] for i in s) for d, s in divisible.items())
        assert full == direct
        for R in (5, 20, 50):
            low = sum(mu[d]*sum(coeff[i] for i in s) for d, s in divisible.items() if d <= R)
            assert abs(low-direct) <= sum(len(s) for d, s in divisible.items() if d > R)
        joint_checks += 1
        nonunit_checks += bool(E)

ramified_checks, root_checks = 0, 0
for i in sfset:
    for p in (*P, q, 2):
        # Integral quadratic presentation z^2-z+(1-D)/4.
        nroot = sum((z*z-z+(1-D[i])//4) % p == 0 for z in range(p))
        expected = 1+values[p][i] if p in P else 2
        assert nroot == expected
        if p > 2:
            # At ramification root count is one, but the split indicator is zero.
            ell = leg(D[i], p)
            assert 2*int(nroot == 2)-1 == ell-int(D[i] % p == 0)
            ramified_checks += int(D[i] % p == 0)
        root_checks += 1
assert nonunit_checks and ramified_checks
print("squarefree fields:", len(sfset), "of", H, "split parameter q =", q)
print("mixed Jacobi/unit correlations:", joint_checks, "with even-power factors:", nonunit_checks)
print("exact quadratic local root counts:", root_checks, "ramified corrections:", ramified_checks)
