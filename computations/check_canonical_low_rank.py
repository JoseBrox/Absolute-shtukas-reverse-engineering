#!/usr/bin/env python3
"""Finite exact tests of explicit cyclotomic normalization and rank-one selection."""
from fractions import Fraction as Q
from math import gcd, isqrt


def factors(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                k += 1
                n //= p
            yield p, k
        p += 1
    if n > 1:
        yield n, 1


def check_floors():
    triples = tame = wild = 0
    for a in range(1, 26):
        for b in range(1, 26):
            if gcd(a, b) != 1 or a+b == 2:
                continue
            c = a+b
            triples += 1
            for ell in (5, 7, 11, 13, 17):
                for p, k in factors(a*b*c):
                    side = 0 if a % p == 0 else 1 if b % p == 0 else 2
                    base_e = ell-1 if p == ell else 1
                    ku = k*(int(side == 0)-int(side == 2))
                    kv = k*(int(side == 1)-int(side == 2))
                    for i, j, negative in ((-1, 0, 0), (0, -1, 1), (1, 1, 2)):
                        s = Q(base_e*(i*ku+j*kv), ell)
                        m = -s.__floor__()
                        assert 0 <= s+m < 1
                        if p != ell:
                            # Fractional-character cost: at most one at the
                            # negative boundary, and k/ell at the other nonzero boundaries.
                            rhs = int(side == negative) + Q(k, ell)*int(side != negative)
                            assert s+m <= rhs
                            tame += 1
                        else:
                            q, r = divmod(m, ell-1)
                            assert q*(ell-1)+r == m and 0 <= r < ell-1
                            # All locally possible e, and a tame lower bound or larger different.
                            for e in (1, ell, ell*ell):
                                if (e*s).denominator != 1:
                                    continue
                                for delta in (e-1, 2*e-1, 3*e-1):
                                    a0 = -(s+Q(delta, e)).__floor__()
                                    q0, r0 = divmod(a0, ell-1)
                                    assert q0*(ell-1)+r0 == a0
                                    assert -a0-s >= 0
                                    assert e*(s+a0) >= -delta
                                    assert e*(s+a0-1) < -delta
                                    wild += 1
    print('primitive triples:', triples, 'tame floors:', tame, 'wild normalization checks:', wild)


def check_split_rank():
    checks = 0
    for ell, P in ((5, 101), (7, 113), (11, 331), (13, 53), (17, 103)):
        zeta = next(z for z in range(2, P) if pow(z, ell, P) == 1)
        N = ell*ell
        points = [(i,j) for i in range(ell) for j in range(ell)]
        for A, B, C in ((1,1,1), (2,3,5), (P-1,2,7)):
            Z = [(1+A*pow(zeta, -i, P)+B*pow(zeta, -j, P)+C*pow(zeta, i+j, P)) % P
                 for i,j in points]
            assert sum(Z) % P == N % P
            assert any(Z)
            # The rank-one operation w -> (sum Z*w) * 1 has nonzero trace.
            assert N*sum(Z) % P != 0
            for h,k in ((-1,0),(0,-1),(1,1)):
                # Nontrivial input characters test the three selected directions.
                value = sum(z*pow(zeta, -h*i-k*j, P) for z,(i,j) in zip(Z,points)) % P
                expected = {(-1,0): A, (0,-1): B, (1,1): C}[(h,k)]
                assert value == N*expected % P
                checks += 1
    print('split three-character rank-one checks:', checks)


if __name__ == '__main__':
    check_floors()
    check_split_rank()
