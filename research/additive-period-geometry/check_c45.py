#!/usr/bin/env python3
"""Exact diagnostics for AP210; not a computation of syntomic cohomology."""
from fractions import Fraction as Q
from math import ceil, gcd

p = 5

def det(a):
    a = [[Q(x) for x in row] for row in a]
    d = Q(1)
    for i in range(len(a)):
        k = next((k for k in range(i, len(a)) if a[k][i]), None)
        if k is None:
            return Q(0)
        if k != i:
            a[i], a[k] = a[k], a[i]
            d = -d
        x = a[i][i]
        d *= x
        for k in range(i+1, len(a)):
            c = a[k][i] / x
            for j in range(i+1, len(a)):
                a[k][j] -= c * a[i][j]
            a[k][i] = 0
    return d

def norm_matrix(m, a, b, e):
    # Multiplication by 1 - b Y^e in Q[Y]/(Y^m-a), including e<0.
    a, b = Q(a), Q(b)
    H = [[Q(i == j) for j in range(m)] for i in range(m)]
    for j in range(m):
        q, i = divmod(j+e, m)
        H[i][j] -= b * a**q
    return det(H)

norms = 0
for m in (5,25):
    for a in (Q(2), Q(-3), Q(5,7)):
        for b in (Q(1,2), Q(3,5), Q(-2)):
            for e in (1,-1,13,-13):
                assert gcd(e,m) == 1
                assert norm_matrix(m,a,b,e) == 1-b**m*a**e
                norms += 1

# Independent direct checks of the exact analytic depths at every stage.
schedules = 0
for n in range(2, 10):
    M = 5**n
    for N in range(1,n):
        L = 5**N
        g = M//L
        # All near-threshold depths plus three actual contacts and high indices.
        for w in set(range(max(1,5*L//4-3),5*L//4+9)) | {1,2,5,M-2,M+2,2*M-1}:
            x = Q(w,L)
            if x <= Q(5,4):
                continue
            for t in range(N):
                depth = 5**t*x-t
                assert depth-1 > Q(1,4)
                if t+1 < N:
                    assert 5**(t+1)*x-(t+1) > depth
                schedules += 1
        # Nonzero true phase projection at matching contact forces w>M.
        # Any forward factor not excluded by AP210 has w/M<=1/4.
        assert Q(5*L//4,M) <= Q(1,4)
        assert ceil(Q(5*L//4,M)) == 1

M,N1,N2,d,ell = 15625,5,1,1,15627
L=5**N1; g=M//L; G=M//5**N2; v=d*ell
assert (g,G,L)==(5,3125,3125)
assert M<v<=Q(M*N1,2)
assert v<=Q(L)*(N1+Q(1,4))
assert ell%5 != 0
assert min(N1-N2,ceil(Q(v,M)))-N2 == 1
x=Q(v,L)
assert x-4>Q(1,4) and x-5<Q(1,4)
assert Q(v,5)-5>Q(1,4)
ls=13*ell%(2*M)
contacts=(ell,2*M-ell,ls,2*M-ls)
assert all(Q(w,L)>Q(5,4) for w in contacts)
print('exact rational determinant norms:',norms)
print('exact depth-stage checks:',schedules)
print('candidate first norm depth:',x)
print('candidate divided unit depth:',x-4)
print('candidate final root logarithm depth:',Q(v,5)-5)
print('candidate four basic contact exponents:',contacts)
print('true mixed coefficient order: 5; integrated forward factor: excluded by AP210')
