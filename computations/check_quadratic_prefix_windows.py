#!/usr/bin/env python3
"""Exact finite controls: prescribed local classes and same-signature prime pairs."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt


def primes(n):
    a = bytearray(b"\1") * (n+1)
    a[0] = a[1] = 0
    for p in range(2, isqrt(n)+1):
        if a[p]:
            a[p*p:n+1:p] = bytes(1+(n-p*p)//p)
    return [p for p, flag in enumerate(a) if flag]


def leg(a, p):
    return {0: 0, 1: 1, p-1: -1}[pow(a, (p-1)//2, p)]


def crt(constraints):
    a, m = 0, 1
    for p, b in constraints:
        a += m*((b-a)*pow(m, -1, p) % p)
        m *= p
    assert all(a % p == b for p, b in constraints)
    return a, m


def local(d, p):
    if p == 2:
        e = 0
        while d % 2 == 0:
            e += 1
            d //= 2
        return (e % 2, d % 8)
    e = 0
    while d % p == 0:
        e += 1
        d //= p
    return (e % 2, leg(d, p))


N = 150000
al = primes(N)
prefix, q = (2, 3, 5, 7), 11
conditions = [(3, 2), (5, pow(3, -1, 5)*2 % 5), (7, pow(3, -1, 7)), (8*q, pow(3, -1, 8*q))]
a, m = crt(conditions)
assert gcd(a, m) == 1
E_values = [a+m*n for n in range(1, 1235)]
targets = ((0, 1), (1, -1), (0, -1), (0, 1), (0, 1))
prog_count = 0
for E in E_values:
    if any(E % (p*p) == 0 for p in al if p*p <= E):
        continue
    assert gcd(E, 3) == 1
    assert tuple(local(3*E, p) for p in (*prefix, q)) == targets
    prog_count += 1
assert prog_count > 1000


d0, charge = 5, (13, 17)
assert leg(d0, q) == 1
buckets = {}
for r in al:
    if r <= 101:
        continue
    sig = (r % 8, *(leg(r, p) for p in (*prefix[1:], q, *charge)))
    buckets.setdefault(sig, []).append(r)
bucket = max(buckets.values(), key=len)
assert len(bucket) > 40
ref_count = 0
products = set()
for r, s in combinations(bucket, 2):
    D = r*s
    assert D not in products
    products.add(D)
    assert all(local(d0*D, p) == local(d0, p) for p in (*prefix, q))
    assert all(local(D, p) == (0, 1) for p in (*prefix, q, *charge))
    ref_count += len(prefix)+1


observed = (*charge, 19, 23, 29, 31, 37, 41)
means = {}
for p in observed:
    S = sum(leg(r, p) for r in bucket)
    actual = F(sum(leg(D, p) for D in products), len(products))
    formula = F(S*S-len(bucket), len(bucket)*(len(bucket)-1))
    assert actual == formula and actual >= -F(1, len(bucket)-1)
    means[p] = actual
assert all(means[p] == 1 for p in charge)
weights = {p: F(1, p) for p in observed}
average = sum(weights[p]*means[p] for p in observed)/2
assert average >= (sum(weights[p] for p in charge)
                   -sum(weights[p] for p in observed if p not in charge)/ (len(bucket)-1)) /2 > 0
print("ramified/unramified prescribed progression fields:", prog_count)
print("auxiliary primes in chosen bucket:", len(bucket), "distinct pair fields:", len(products))
print("exact reference local squareclasses:", ref_count, "conditioned sign averages:", len(means))
print("positive planted log-free weighted control:", average)
