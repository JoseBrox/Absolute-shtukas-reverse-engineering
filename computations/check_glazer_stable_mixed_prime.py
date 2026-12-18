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


def general_projection_controls():
    """Four independently projected Smith charts; include erased axes."""
    matrices = (
        ((1,0,0),(0,1,0),(0,0,1)),
        ((1,0,0),(1,1,0),(0,-1,1)),
        ((1,1,0),(0,1,0),(1,1,1)),
        ((1,1,0),(1,2,0),(0,1,1)),
    )
    nr = 0
    for u, k, e0, e1 in product(matrices, range(1,4), range(4), range(4)):
        n = 1<<k
        steps = (1<<e0,1<<e1)
        visible = [j for j in range(2) if steps[j] < n]
        sigs = set()
        for a, relative in product((1,3,5,15),(False,True)):
            for x in range(1,n*a):
                if gcd(x,n*a)==1:
                    sig = signs(n*a,x,relative)
                    if sig is not None:
                        sigs.add(sig)
        spaces = [set() for _ in range(len(sigs))]
        for idx, sig in enumerate(sorted(sigs,key=str)):
            code = {(0,0,0):0}
            for c,t in zip(((1,0,0),(0,1,0),(1,1,0)),sig):
                if t is not None:
                    code[c]=t
            expect=set()
            for row in product(*(range(0,n,min(n,d)) for d in steps)):
                ok=True
                for choice in product((0,1),repeat=len(visible)):
                    c=tuple(sum(u[i][j]*b for j,b in zip(visible,choice))%2
                            for i in range(3))
                    if c in code and sum((row[j]//steps[j])*b
                                          for j,b in zip(visible,choice))%2!=code[c]:
                        ok=False
                        break
                if ok:
                    expect.add(row)
            for src in product(range(n),repeat=3):
                if any(sum(v*b for v,b in zip(src,c))%2!=t
                       for c,t in code.items()):
                    continue
                row=tuple(steps[j]*sum(src[i]*u[i][j] for i in range(3))%n
                          for j in range(2))
                spaces[idx].add(row)
            assert expect == spaces[idx]
            nr+=1
    return nr

def quartic_control():
    """Character pairs in the dual C4 x C12 of units mod 65."""
    theta, legendre_13, phi = (1,0), (0,6), (1,6)
    kc = {(j,0) for j in range(4)}
    ec = {(j,6*j%12) for j in range(4)}
    joint = {((a+c)%4,(b+d)%12) for a,b in ec for c,d in kc}
    assert theta in kc and phi in ec
    assert legendre_13 in joint and legendre_13 not in ec|kc
    assert not any((a+c)%4==0 and (b+d)%12==6
                   for a,b in ec for c,d in kc if a%2==c%2==0)
    assert [(-1)**(t//2) for t in (0,2)] == [1,-1]


if __name__ == "__main__":
    main()
    print(f"{general_projection_controls()} independent Smith projections")
    quartic_control()
