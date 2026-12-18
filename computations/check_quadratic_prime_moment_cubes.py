#!/usr/bin/env python3
"""Exact finite controls: linked quadratic fields, 4-wise signs and moments."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod


P, q, markers = (5, 7, 11, 13, 17, 19), 23, (29, 31, 37, 41, 43, 47)
private_product = prod(markers)
band_product = prod(P)


def leg(a, p):
    return {0: 0, 1: 1, p-1: -1}[pow(a, (p-1)//2, p)]


def row(i):
    ell = markers[i]
    wanted = tuple(-1 if i and j in (i-1, 5) else 1 for j in range(len(P)))
    base = pow(ell, -1, 8*q)
    for n in range(1, 100000):
        a = base + 8*q*n
        if gcd(a, private_product*band_product) == 1:
            d = ell*a
            if tuple(leg(d, p) for p in P) == wanted:
                return d
    raise RuntimeError("failed finite search")


def squarefree_part(n):
    out = 1
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e ^= 1
        if e:
            out *= p
        p += 1
    return out*n


d = tuple(row(i) for i in range(len(markers)))
sf = tuple(squarefree_part(di) for di in d)
assert all(di % (8*q) == 1 for di in d)
assert all(gcd(di, private_product) == markers[i] for i, di in enumerate(d))
fields, outcomes = set(), []
for bits in product((0, 1), repeat=5):
    squareclass = set()
    # Each small representative can be factored, without factoring their product.
    for i, bit in enumerate((1, *bits)):
        if not bit:
            continue
        n = sf[i]
        for p in range(2, isqrt(n)+1):
            if n % p == 0:
                squareclass.symmetric_difference_update((p,))
                n //= p
        if n > 1:
            squareclass.symmetric_difference_update((n,))
    D = prod(squareclass)
    assert D not in fields and D > 1 and D % 8 == 1 and leg(D, q) == 1
    fields.add(D)
    signs = tuple(leg(D, p) for p in P)
    for p, sign in zip((*P, q, 2), (*signs, 1, 1)):
        constant = (1-D)//4
        roots = sum((z*z-z+constant) % p == 0 for z in range(p))
        assert roots == (2 if sign == 1 else 0)
    outcomes.append(signs)

subset_checks = 0
for size in range(1, 5):
    for S in combinations(range(len(P)), size):
        assert sum(prod(signs[j] for j in S) for signs in outcomes) == 0
        subset_checks += 1

# Test exact coefficients with unrelated deterministic integer numerators.
a = tuple(F((p*p+3*p+5) % 31, p*p) for p in P)
moments = {}
for j in range(1, 5):
    empirical = sum(sum(c*s for c, s in zip(a, row))**j for row in outcomes)/len(outcomes)
    independent = sum(sum(c*s for c, s in zip(a, row))**j
                      for row in product((-1, 1), repeat=len(P)))/2**len(P)
    assert empirical == independent
    moments[j] = empirical
V = sum(v*v for v in a)
assert moments[2] == V and moments[4] == 3*V*V - 2*sum(v**4 for v in a)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


Z = 23
target = tuple(p for p in range(3, Z+1) if prime(p))
seen = {}
for ell in range(Z+1, 100000):
    if not prime(ell):
        continue
    signature = (ell % 8, tuple(leg(ell, p) for p in target))
    if signature in seen:
        a0, a1 = seen[signature], ell
        break
    seen[signature] = ell
else:
    raise RuntimeError("no finite signature collision found")
assert a0 != a1 and a0*a1 % 8 == 1
assert all(leg(a0*a1, p) == 1 for p in target)
print("generators:", d)
print("actual quadratic fields:", len(fields), "exact local root counts:", 8*len(fields))
print("exact zero sign moments:", subset_checks, "exact scalar moments:", tuple(moments))
print("matching Legendre signatures beyond", Z, ":", a0, a1, "discriminant", a0*a1)


def crt(residues):
    a, m = 0, 1
    for p, r in residues:
        a += m*((r-a)*pow(m, -1, p) % p)
        m *= p
    return a, m


def is_split(D, p):
    parity = 0
    while D % p == 0:
        D //= p
        parity ^= 1
    return int(not parity and leg(D, p) == 1)


planted, Y = (11, 13), 10007
means = []
for sign in (1, -1):
    residues = [(8, 1), (q, 1), (29, next(a for a in range(1, 29) if leg(a, 29) == -1))]
    residues += [(p, next(a for a in range(1, p) if leg(a, p) == sign)) for p in planted]
    d0, modulus = crt(residues)
    split_count = dict.fromkeys(P, 0)
    for u in range(1, Y+1):
        D = d0 + modulus*u
        assert D % 8 == 1 and is_split(D, q) and leg(D, 29) == -1
        for p in P:
            split_count[p] += is_split(D, p)
    mean = {p: F(split_count[p], Y)-F(1, 2) for p in P}
    for p in P:
        if p in planted:
            assert mean[p] == F(sign, 2)
        else:
            assert abs(mean[p]) <= F(p, 2*Y)+F(1, p)+F(1, Y)
    means.append(sum(mean.values()))
assert means[0] > F(1, 2) and means[1] < -F(1, 2)
print("planted signs on 11,13, remaining empirical centered totals:", *means)
