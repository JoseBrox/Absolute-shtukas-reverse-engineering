#!/usr/bin/env python3
"""Bounded exact arithmetic for the sparse left-tag extension.

Run with python3 -I -B check.py. Takes no source or external inputs.
This checks coefficient matrices and arithmetic; it does not realize a native Gram.
"""
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

def subsets(m, k):
    return [s for q in range(k + 1) for s in combinations(range(m), q)]

def words(m, k):
    rows = []
    for S in subsets(m, k):
        for choices in product((1, 7), repeat=len(S)):
            v = [0]*m
            for i, t in zip(S, choices):
                v[i] = t
            rows.append(tuple(v))
    return rows

def eval_row(v, S):
    return prod(v[i] for i in S)

def solve(G, y):
    A = [[F(x) for x in row] + [F(t)] for row, t in zip(G, y)]
    n = len(y)
    for i in range(n):
        j = next(j for j in range(i, n) if A[j][i])
        A[i], A[j] = A[j], A[i]
        p = A[i][i]
        A[i] = [x/p for x in A[i]]
        for j in range(n):
            if j != i and A[j][i]:
                w = A[j][i]
                A[j] = [a-w*b for a, b in zip(A[j], A[i])]
    return [r[-1] for r in A]

def D(m, k):
    return sum(comb(m, q)*F(18, 25)**q for q in range(k + 1))

def direct(m, k):
    # Synthesis matrix from all actual output bitstrings; independent of phi.
    V = words(m, k)
    A = [[eval_row(v, S) for v in V] for S in subsets(m, k)]
    G = [[sum(a*b for a, b in zip(u, v)) for v in A] for u in A]
    return solve(G, [1]+[0]*(len(A)-1))[0]

def min_orbit(V, m, k):
    # On a symmetric target the unique Gram dual is constant per support-size orbit.
    # G(i,j) is the Gram row of one i-site set summed over all j-site sets.
    G = [[0 for _ in range(k+1)] for _ in range(k+1)]
    for v in V:
        ele = [1]+[0]*k
        for t in v:
            for j in range(k, 0, -1):
                ele[j] += t*ele[j-1]
        for i in range(k+1):
            for j in range(k+1):
                G[i][j] += prod(v[:i])*ele[j]
    return G, solve(G, [1]+[0]*k)[0]

def main():
    if sys.argv[1:]:
        raise SystemExit("this standalone checker takes no argument")
    # Direct substitution in the public three signed equations. This is a
    # coefficient check only; it supplies no physical source or mark.
    for x,z,p in product(range(-2,3), repeat=3):
        q = x-p
        A,B,C,Dslot,E,Fslot = 3*q,z-p,-6*q,0,-z+2*q,3*z
        assert (A+B+C+E,2*A+C+Dslot,C+3*E+Fslot) == (-x,0,0)
    print("125 substitutions in the three rooted signed rows matched")
    controls = 0
    for m in range(1, 5):
        for k in range(m+1):
            var = direct(m, k)
            assert var == min_orbit(words(m, k), m, k)[1] == 1/D(m, k)
            controls += 1
    print(f"{controls} independent full-Gram/orbit/formula controls matched")
    N = 20
    m, k = N-2, N//7
    V = words(m,k)
    G, var = min_orbit(V,m,k)
    assert G == [[649,5040,9792],[280,2838,6800],[64,800,2500]]
    assert len(V) == 649 and var == F(625, 58297) == 1/D(m,k)
    print(f"N={N} m={m} k={k}: {len(V)} exterior words; orbit Gram {G}; minimum={var}")
    # Separate direct synthesis of all output coefficients of the explicit minimizer.
    phi = {0:F(1), 1:F(21,25), 7:F(-3,25)}
    coeffs = [prod(phi[t] for t in v)*var for v in V]
    for S in subsets(m,k):
        assert sum(a*eval_row(v,S) for a,v in zip(coeffs,V)) == int(not S)
    assert sum(a*a for a in coeffs) == var and sum(coeffs) == 1
    for a,v in zip(coeffs,V):
        n = len([x for x in v if x])
        assert a.denominator % 3 and a.numerator % 3**n == 0
        # F=3h: a changed coefficient annihilates its paid read at mod 9.
        assert (3*a.numerator) % 9 == 0 if n else (a.numerator-a.denominator)%9 == 0
    assert 3-F(33,5)/7 == F(72,35) > 2
    print(f"{len(subsets(m,k))} full coefficient rows, exact norm, original collapse, mod-9 paid-read checks; no native Gram measured")

if __name__ == "__main__":
    main()
