#!/usr/bin/env python3
"""Exact finite controls: tower labels, overlap realizations, and formal Euler squares."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def leg(a, p):
    return {0: 0, 1: 1, p-1: -1}[pow(a, (p-1)//2, p)]


def local(d, p):
    e = 0
    while d % p == 0:
        e += 1
        d //= p
    return (e % 2, d % 8 if p == 2 else leg(d, p))


def crt(constraints):
    a, m = 0, 1
    for p, b in constraints:
        a += m*((b-a)*pow(m, -1, p) % p)
        m *= p
    assert 0 < a < m and all(a % p == b for p, b in constraints)
    return a


def sqfree(d):
    a = 1
    for p in range(2, isqrt(d)+1):
        j = 0
        while d % p == 0:
            d //= p
            j ^= 1
        if j:
            a *= p
    return a*d


parent, prefix, q = 5, (2, 3, 5, 7), 11
buckets = {}
for r in range(31, 1000):
    if prime(r):
        sig = (r % 8, *(leg(r, p) for p in (*prefix[1:], q)))
        buckets.setdefault(sig, []).append(r)
r, s = next(tuple(bucket[:2]) for bucket in buckets.values() if len(bucket) >= 2)
d = r*s
assert local(parent, q) == local(d, q) == (0, 1)
for p in prefix:
    assert local(d, p) == (0, 1) and local(parent*d, p) == local(parent, p)

tower_checks = 0
for p in set(p for p in range(3, 600) if prime(p)) | {r, s}:
    f0, f1 = leg(parent, p), leg(d, p)
    for g, sig in product((-1, 1), repeat=2):
        lhs = int(f0 == g and f1 == sig) - F(int(f0 == g), 2)
        rhs = F(int(f0 == g), 2) * (sig*f1-int(p % r == 0 or p % s == 0))
        assert lhs == rhs
        tower_checks += 1


P = (7, 11, 13, 17, 19, 23)
w = dict(zip(P, (F(1, 19), F(5, 12), F(1, 15), F(1, 6), F(1, 12), F(1, 4))))
overlap_cases = 0
for j in range(len(P)+1):
    forced = set(P[:j]) | {11}
    remaining = set(P)-forced
    A = sum(w.values())
    P0 = sum(w[p] for p in forced)
    options = []
    for bits in product((False, True), repeat=len(remaining)):
        split = forced | {p for p, b in zip(sorted(remaining), bits) if b}
        options.append((sum(w[p] for p in split)-A/2, split))
    minimum_abs, split = min(options, key=lambda a: abs(a[0]))
    lower = max(F(0), P0-A/2)
    assert lower <= abs(minimum_abs) <= lower+max((w[p] for p in remaining), default=0)
    if lower:
        assert (minimum_abs, split) == (lower, forced)
    aux = 29
    prefix_unit = [(8, 1), (aux**2, aux)]
    prefix_unit += [(p, 1 if p in split else next(a for a in range(2, p) if leg(a, p) == -1))
                    for p in P]
    d0 = sqfree(crt(prefix_unit))
    assert d0 > 1 and d0 % aux == 0
    assert {p for p in P if local(d0, p) == (0, 1)} == split
    overlap_cases += 1


# Alternating prime signs stay bounded through ramified gaps.
R = {5, 29, 1009}
running, nextsign, vals = 0, 1, []
for p in range(2, 1800):
    if not prime(p):
        continue
    sign = 0 if p in R else nextsign
    if sign:
        nextsign *= -1
    running += sign
    assert 0 <= running <= 1
    vals.append((p, sign))

# Exact Abel on the rational upper-argument polynomial branch p >= t.
abel_checks = 0
for t in range(3, 30):
    row = [(p, a) for p, a in vals if p >= t]
    coeff = [4*F(1, p)-3*F(t, p*p)+F(4*t*t, 3*p**3)-F(t**3, 4*p**4) for p, _ in row]
    assert all(x >= y >= 0 for x, y in zip(coeff, coeff[1:]))
    S = 0
    abel = F(0)
    for j, (_, a) in enumerate(row):
        S += a
        abel += S*(coeff[j]-(coeff[j+1] if j+1 < len(coeff) else 0))
    assert abel == sum(a*c for (_, a), c in zip(row, coeff)) and abs(abel) <= coeff[0]
    abel_checks += 1

# Local logarithmic coefficient of the square. Dividing by the local
# zeta(2s) factor removes power two at every unramified prime.
euler_checks = 0
for p, a in vals:
    logs = tuple(F(2*a**j, j)-(F(2, j) if j % 2 == 0 else 0) for j in range(1, 13))
    assert logs[0] == 2*a and logs[1] == (0 if a else -1)
    assert all(logs[j-1] == 0 for j in (2, 4, 6, 8, 10, 12)) == bool(a)
    euler_checks += 1

print("relative tower label identities:", tower_checks, "fresh prime pair:", r, s)
print("sharp overlap cases with actual CRT realizations:", overlap_cases)
print("alternating exact Abel controls:", abel_checks, "Euler sign/square controls:", euler_checks)
