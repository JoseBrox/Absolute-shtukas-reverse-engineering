#!/usr/bin/env python3
"""AP215–217: exact monomial-conormal, coefficient and high-support diagnostics.
These are algebraic checks, not a computation of syntomic spectra.
"""
from hashlib import sha256
from itertools import combinations
from math import comb, factorial
from pathlib import Path

p = 5

def lcm(a, b):
    return tuple(max(x, y) for x, y in zip(a, b))

def div(a, b):
    return tuple(x-y for x, y in zip(a, b))

def survives_at_diagonal(a, v):
    # r^a[0] x^a[1] y^a[2] evaluated in E=F5[r]/r^v.
    return a[1] == a[2] == 0 and a[0] < v

def binom_mod5_lucas(n, m):
    c = 1
    while n or m:
        a, b = n % 5, m % 5
        if b > a:
            return 0
        c = c*comb(a, b) % 5
        n //= 5
        m //= 5
    return c

schedules = syzygy_tests = differential_tests = sector_tests = high_tests = 0
for n in range(3, 10):
    M = 5**n
    for N2 in range(1, n-1):
        L2 = 5**N2
        G = M//L2
        for N1 in range(N2+1, n):
            h = M//5**N1
            k = G//h
            assert k >= 5 and h >= 5 and k*h == G
            for v in (1, 2, 5):
                assert v <= L2 and v < M
                # I=(r^M,x^G,r^v x,y^M). Project q_T,q_V to
                # independent generators over E; kill q_r,q_cross.
                gens = [(M,0,0), (0,G,0), (v,1,0), (0,0,M)]
                for i, j in combinations(range(4), 2):
                    L = lcm(gens[i], gens[j])
                    for a in (i, j):
                        if a in (1, 3):
                            assert not survives_at_diagonal(div(L, gens[a]), v)
                        syzygy_tests += 1
                # All dr coefficients of the conormal differential vanish
                # after x=y=0 and r^v=0; dX,dY are projected away.
                for a in gens:
                    if a[0] and a[0] % 5:
                        assert not survives_at_diagonal((a[0]-1,a[1],a[2]), v)
                    differential_tests += 1
                # The actual red_5 torsion conormal coefficients are 4,4.
                assert binom_mod5_lucas(4*G, G) == 4
                assert binom_mod5_lucas(4*M, M) == 4
                for sign in (-1, 1):
                    a_bar = sign*3 % 5
                    assert pow(a_bar, M, 5) == a_bar
                    assert pow(3**2, M, 5) == 3**2 % 5
                    assert pow(a_bar, 4*M//5, 5) == pow(3**2, 2*M//5, 5) == 1
                    for j in range(1,5):
                        Cj = comb(4,j)*2**(4-j)
                        coeff = -Cj*j*factorial(j-1)*4**j*v*a_bar % 5
                        assert (coeff != 0) == (v in (1,2))
                        sector_tests += 1
                # H(Y,Z)=r^(v(2M-G))*u^2*Y^-1*Z^(G-1).
                # Its actual r-exponent after Z=r^v V is v(2M-1).
                assert v*(2*M-G)+v*(G-1) == v*(2*M-1) >= M
                assert M*v*(2*M-1) >= M  # high raw constant vanishes too
                assert M % k == 0       # fat Cartier trace kills coefficient k
                high_tests += 1
                schedules += 1

# Independent small direct binomial expansion, not Lucas, of the relation
# powers used for the torsion conormal in actual first strict examples.
expansion_tests = 0
for q in (25,125,625):
    c = 1
    for i in range(0, 4*q+1):
        assert c % 5 == (comb(4,i//q) % 5 if i % q == 0 else 0)
        expansion_tests += 1
        if i < 4*q:
            c = c*(4*q-i)//(i+1)

print('strict contact schedules:', schedules)
print('lcm syzygy coefficient tests:', syzygy_tests)
print('conormal differential tests:', differential_tests)
print('actual signed sector coefficient tests:', sector_tests)
print('high support/trace arithmetic tests:', high_tests)
print('independent binomial coefficient tests:', expansion_tests)
print('depth 1,2: nonzero detector; depth 5: zero in this detector')
print('script SHA256:', sha256(Path(__file__).read_bytes()).hexdigest())
