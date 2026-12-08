"""Exact finite checks for Chapter 18; Python standard library only."""
from fractions import Fraction
from math import gcd, prod
from functools import reduce


def factors(n):
    ans = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] = ans.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        ans[n] = 1
    return ans


def data(n):
    f = factors(n)
    r = prod(f)
    q = n // r
    d = reduce(gcd, (e * (r // p) for p, e in f.items()), 0)
    return r, q, d, q * d, prod(f.values())


def check(a, b):
    c = a + b
    ra, qa, da, A, ea = data(a)
    rb, qb, db, B, eb = data(b)
    rc, qc, dc, C, ec = data(c)
    R = ra * rb * rc
    G = gcd(A, B, C)
    J = gcd(c * A * B, b * A * C, a * B * C)
    w = J // G
    assert J % G == 0 and w > 0
    assert w % (a * b * c // R) == 0
    eta = w // (a * b * c // R)
    assert 1 <= eta <= prod(d for d in (da, db, dc) if d)
    assert prod(d for d in (da, db, dc) if d) <= ea * eb * ec
    if a > 1 and b > 1:
        s = a * a + b * b + c * c
        assert Fraction(2, c * c) - Fraction((a-b)**2, c*c*s) == Fraction(3,s)
    # Independent residue enumeration of the relaxed kernel for small modulus.
    if qc <= 32:
        count = 0
        for u in range(qc):
            for v in range(qc):
                left = (qa*u + qb*v) % qc == 0
                right = (ra*v-rb*u) % qc == 0
                assert left == right
                count += int(left)
        assert count == qc
        return 1
    return 0


def main():
    triples = congruences = 0
    for c in range(3, 151):
        for a in range(1, c):
            b = c - a
            if gcd(a, b) == 1:
                congruences += check(a, b)
                triples += 1
    print(f"Checked {triples} primitive triples; enumerated {congruences} congruence kernels.")


if __name__ == "__main__":
    main()
