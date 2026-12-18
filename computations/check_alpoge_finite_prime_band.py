#!/usr/bin/env python3
"""Exact arithmetic controls for the source-kernel prime band; no Lean/PNT replay."""

from fractions import Fraction as F
from math import isqrt


def factor(n):
    out = {}
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def primes(N):
    return [n for n in range(2, N + 1) if factor(n) == {n: 1}]


def times_linear(a, r):
    b = [F(0)] * (len(a) + 1)
    for i, w in enumerate(a):
        b[i] -= r*w
        b[i+1] += w
    return b


Q = [F(1)]
for root in (2, 4, 8, F(1, 2), F(1, 2)):
    Q = times_linear(Q, root)


def get_profile(T):
    out = {}
    for i, c in enumerate(Q):
        for t, z in ((2**(i+1)*T, c), (3*2**i*T, c), (2**i*T, -2*c)):
            out[t] = out.get(t, F(0)) + z
    return {t: z for t, z in out.items() if z}


# A formal sum in 1 and the symbols log(l) for primes l, all exact.
def acc(a, b, c):
    for key, val in b.items():
        a[key] = a.get(key, F(0)) + c*val


def K(t, p):
    v = F(t, p)
    if v <= 1:
        return {0: (4*v-3*v*v+F(4, 3)*v**3-F(1, 4)*v**4)/t}
    out = {0: F(25, 12*t)}
    acc(out, factor(t), F(1, t))
    acc(out, factor(p), -F(1, t))
    return out


def band_value(profile, p):
    out = {}
    for t, c in profile.items():
        acc(out, K(t, p), c)
    return {key: val for key, val in out.items() if val}


compact_checks = 0
for T in (2, 5, 10, 25, 97):
    profile = get_profile(T)
    assert min(profile) == T and max(profile) == 96*T
    for j in range(4):
        assert sum(c*t**j for t, c in profile.items()) == 0
    assert sum(c/F(t) for t, c in profile.items()) == 0
    log_t = {}
    for t, c in profile.items():
        acc(log_t, factor(t), c/F(t))
    assert not any(log_t.values())
    for p in list(range(2, T+1))+list(range(96*T, 103*T+11)):
        assert not band_value(profile, p), (T, p)
        compact_checks += 1
    for pt in (T+1, 5*T, 50*T, 96*T-1):
        assert band_value(profile, pt), (T, pt)

pair_checks = 0
for x in range(1, 15):
    for X in range(x, 24):
        for p in range(X, 2*X+1):
            if p < 2:
                continue
            actual = K(x, p)[0]-K(X, p)[0]
            expected = F(3*(X-x), p*p)-F(4*(X*X-x*x), 3*p**3)+F(X**3-x**3, 4*p**4)
            assert actual == expected
            assert F(13*(X-x), 12*p**2) <= actual <= F(3*(X-x), p**2)
            pair_checks += 1


def crt(prescription):
    a, m = 0, 1
    for n, b in prescription:
        a += m * ((b-a)*pow(m, -1, n) % n)
        m *= n
    assert 0 < a < m
    assert all(a % n == b for n, b in prescription)
    return a


def leg(a, p):
    return {1: 1, p-1: -1, 0: 0}[pow(a, (p-1)//2, p)]


def nonresidue(p):
    return next(a for a in range(2, p) if leg(a, p) == -1)


Z, R, r, q = 35, 79, 83, 7
split_D, inert_D = [
    crt([(8, 1)] + [(p, (1 if p <= Z or upper_is_split else nonresidue(p)))
                         for p in primes(R) if p > 2] + [(r, nonresidue(r))])
    for upper_is_split in (True, False)
]
for D in (split_D, inert_D):
    assert isqrt(D)**2 != D and D % 8 == 1 and leg(D, r) == -1
    assert leg(D, q) == 1
    assert all(leg(D, p) == 1 for p in primes(Z) if p > 2)
assert all((leg(split_D, p), leg(inert_D, p)) == (1, -1)
           for p in primes(R) if p > Z)
print("exact tail pairs:", pair_checks)
print("exact compact zero controls:", compact_checks)
print("Q coefficients (ascending):", ", ".join(map(str, Q)))
print("matching prefix <=35, opposite (35,79], q=7 split in both:")
print("  D(split) =", split_D)
print("  D(inert) =", inert_D)
