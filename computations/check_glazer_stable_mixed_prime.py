#!/usr/bin/env python3
"""Exact finite modular audit of two mixed-prime Kummer examples.

Uses elementary quadratic signs for 3 and 5, then brute-force translations
in the three augmented phase coordinates. Tests projections at fixed larger
characters separately from projections that forget the larger character.
"""
from functools import lru_cache
from itertools import product
from math import gcd

def sign3(x):
    return int(x % 12 in (5, 7))

def sign5(x):
    return int(x % 5 in (2, 3))

def signs(n, x, relative):
    a = sign3(x) if n % 12 == 0 else None
    b = sign5(x) if n % 5 == 0 else None
    if relative:
        if a is not None and b is not None and a != b:
            return None
        t = a if a is not None else b
        return (t, t, 0)
    return (a, b, (a ^ b) if a is not None and b is not None else None)

def depth(n):
    return (n & -n).bit_length() - 1

@lru_cache(None)
def fibre(k, m, relative, signature, retain=0):
    """Brute augmented Galois phase table; retain optionally lowers depth."""
    assert signature is not None
    a, b, c = signature
    n = 1 << k
    out = 1 << (retain or k)
    factor = 1 << m
    result = set()
    for u3, u5, up in product(range(n), repeat=3):
        if a is not None and u3 % 2 != a:
            continue
        if b is not None and u5 % 2 != b:
            continue
        if c is not None and (u3+u5) % 2 != c:
            continue
        v2 = u5-up
        v1 = factor * ((u3+u5-up) if relative else (u3+2*u5-up))
        result.add((v1 % out, v2 % out))
    return frozenset(result)

def direct(k, m, active_sign):
    q, f = 1 << k, 1 << m
    if k <= m:
        return {(0, v) for v in range(q)}
    return {((f*(u+v)) % q, v) for v in range(q)
            for u in range(q//f) if active_sign is None or u % 2 == active_sign}

def wanted(n, x, relative):
    if relative:
        return sign3(x) if n % 12 == 0 else (
            sign5(x) if n % 5 == 0 else None)
    return sign3(x)^sign5(x) if n % 60 == 0 else None

def main():
    moduli = [2**k*a for k in range(1, 5) for a in (1,3,5,15)]
    n_fibre = n_fixed = n_forget = 0
    for relative, m in product((False, True), range(1, 5)):
        for n in moduli:
            k = depth(n)
            for x in range(1, n):
                if gcd(n, x) != 1:
                    continue
                sig = signs(n, x, relative)
                if sig is None:
                    continue
                forced = wanted(n, x, relative)
                assert fibre(k, m, relative, sig) == direct(k, m, forced)
                n_fibre += 1
            for big in moduli:
                if big % n or big == n:
                    continue
                j = depth(big)
                union = {}
                for y in range(1, big):
                    if gcd(big, y) != 1:
                        continue
                    sig = signs(big, y, relative)
                    if sig is None:
                        continue
                    x = y % n
                    forced = wanted(big, y, relative)
                    proj = fibre(j, m, relative, sig, k)
                    assert proj == direct(k, m, forced)
                    n_fixed += 1
                    union.setdefault(x, set()).update(proj)
                expected = {x: fibre(k, m, relative, signs(n, x, relative))
                            for x in range(1, n) if gcd(n, x) == 1
                            and signs(n, x, relative) is not None}
                assert expected == union
                n_forget += len(expected)
    print(f"{n_fibre} finite fibres, {n_fixed} fixed-character reductions, "
          f"{n_forget} forgetful reductions")

if __name__ == "__main__":
    main()
