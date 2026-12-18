#!/usr/bin/env python3
"""Exact Artin trace, Frobenius power, and finite S3 realization controls."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd


def s3_compose(a, b):
    return tuple(a[b[i]] for i in range(3))


def s3_std(p):
    return sum(i == p[i] for i in range(3))-1


def parity(p):
    return (-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))


identity = tuple(range(3))
s3_checks = 0
for p in permutations(range(3)):
    power = identity
    traces = []
    for j in range(13):
        traces.append(s3_std(power))
        power = s3_compose(p, power)
    assert traces[2] == 1-parity(p)+traces[1]
    for j in range(2, 13):
        assert traces[j] == traces[1]*traces[j-1]-parity(p)*traces[j-2]
        s3_checks += 1
assert sum(s3_std(s3_compose(p, p)) for p in permutations(range(3))) == 6


def q_mult(a, b):
    # ±1, ±i, ±j, ±k labelled ±1..±4.
    tab = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
    return (1 if a*b > 0 else -1)*tab[abs(a)-1][abs(b)-1]


def q_trace(a):
    return 2*a if abs(a) == 1 else 0


q_checks = 0
for q in range(-4, 5):
    if not q:
        continue
    traces, power = [], 1
    for j in range(13):
        traces.append(q_trace(power))
        power = q_mult(q, power)
    for j in range(2, 13):
        assert traces[j] == traces[1]*traces[j-1]-traces[j-2]
        q_checks += 1
assert sum(q_trace(q_mult(q, q)) for q in range(-4, 5) if q) == -8


# Exact algebra for Serre's radicand in Q(sqrt(5), sqrt(41)).
one, u, v = (F(1), F(0), F(0), F(0)), (F(0), F(1), F(0), F(0)), (F(0), F(0), F(1), F(0))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(a, c):
    return tuple(c*x for x in a)


def mul(a, b):
    out = [F(0)]*4
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            common = i & j
            out[i ^ j] += x*y*(5 if common & 1 else 1)*(41 if common & 2 else 1)
    return tuple(out)


def act(a, k):
    return tuple(v*(-1)**((i & k).bit_count()) for i, v in enumerate(a))


z = mul(u, v)
A = scale(mul(add(scale(one, 5), u), add(scale(one, 41), z)), F(1, 4))
# Simplifications of 2u/(5+u) and 6v/(41+uv).
S0 = scale(add(u, scale(one, -1)), F(1, 2))
T = scale(add(scale(v, 41), scale(u, -41)), F(1, 246))
S = mul(S0, T)
minusone = scale(one, -1)
assert mul(mul(S, S), A) == act(A, 1)
assert mul(mul(T, T), A) == act(A, 2)
assert mul(S, act(S, 1)) == mul(T, act(T, 2)) == minusone
assert mul(act(T, 1), S) == scale(mul(act(S, 2), T), -1)
poly = [one]
for k in range(4):
    B = act(A, k)
    out = [scale(one, 0)]*(len(poly)+2)
    for j, v0 in enumerate(poly):
        out[j] = add(out[j], scale(mul(v0, B), -1))
        out[j+2] = add(out[j+2], v0)
    poly = out
expected = (3404025, 0, -378225, 0, 13940, 0, -205, 0, 1)
assert all(a == scale(one, b) for a, b in zip(poly, expected))


def discriminant(b, c):
    return -4*b**3-27*c**2


def find_residue(p, nroots):
    for b in range(p):
        for c in range(p):
            if discriminant(b, c) % p and sum((x**3+b*x+c) % p == 0 for x in range(p)) == nroots:
                return b, c
    raise ValueError((p, nroots))


def crt(constraints):
    a, m = 0, 1
    for p, r in constraints:
        assert gcd(m, p) == 1
        a += m*((r-a)*pow(m, -1, p) % p)
        m *= p
    return a or m


P = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
types = (3, 1, 1, 1, 0, 0)*2
eisenstein, transposition = 47, 53
B, C = [(4, 0), (27, 0), (eisenstein**2, 0)], [(4, -2), (27, -2), (eisenstein**2, eisenstein)]
for p, r in (*zip(P, types), (transposition, 1)):
    b, c = find_residue(p, r)
    B.append((p, b))
    C.append((p, c))
b, c = crt(B), crt(C)
assert b > 0 and discriminant(b, c) < 0
assert b % 108 == 0 and (c+2) % 108 == 0
assert b % eisenstein == 0 and c % eisenstein**2 == eisenstein
actual_types = tuple(sum((x**3+b*x+c) % p == 0 for x in range(p)) for p in P+(transposition,))
assert actual_types == types+(1,)
assert all(discriminant(b, c) % p for p in P+(transposition,))
trace = {3: 2, 1: 0, 0: -1}
square = {3: 2, 1: 2, 0: -1}
assert sum(trace[t] for t in types) == 0
assert sum(square[t] for t in types) == len(types)
print("exact S3 and Q8 power recurrences:", s3_checks, q_checks)
print("Serre Q8 lift relations and norm polynomial:", expected)
print("S3 CRT cubic coefficients:", b, c)
print("unramified local root counts:", actual_types, "and exact compulsory Hensel congruences at 2,3")
