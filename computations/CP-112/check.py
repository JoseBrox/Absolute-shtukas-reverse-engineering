"""Exact finite checks for CP-112. Python 3.12.16 and SymPy 1.14.0."""
from collections import Counter
from itertools import combinations
from math import gcd, prod
from fractions import Fraction as F
from sympy import Matrix, ZZ, diag, eye, zeros, kronecker_product as kron
from sympy.matrices.normalforms import smith_normal_form


def alphabet():
    cells = set(range(16))
    E = set(range(4))
    F0 = {0, 4, 8, 12}
    D = E | F0 | {5}
    complement = sorted(cells-D)
    G, H = set(complement[:4]), set(complement[4:])
    assert len(E & F0) == 1
    assert len(D) == 8

    def transport(a, b):
        # Match corresponding cells of the contingency tables.
        assert Counter(a) == Counter(b)
        order = sorted(range(16), key=a.__getitem__)
        target = sorted(range(16), key=b.__getitem__)
        p = dict(zip(order, target))
        assert set(p.values()) == cells and all(a[i] == b[p[i]] for i in cells)

    def merged(S, U, V):
        return [(i in S, int(i in U)+2*int(i in V)) for i in range(16)]

    for X in (E, F0):
        transport(merged(E, set(range(8, 12)), set(range(12, 16))),
                  merged(X, G, H))
    for X, Y in combinations((E, F0, G, H), 2):
        if not X & Y:
            transport([(i//4 == 0, i//4 == 1) for i in range(16)],
                      [(i in X, i in Y) for i in range(16)])
    assert 32 > 27 and 4*F(11, 16)**2 > 1+F(11, 16)
    assert 3**9 > 2**14 and 2**13 > 3**8
    assert F(5, 6)**2/4 < F(3, 8)/2
    assert 4**125 < 3**125 * 2**52  # eta < 0.052
    print("7 explicit contingency transports; exact obstruction and repair constants")


def packet(weights, T):
    # No ties. All matrices in the original P,Q tensor word frame.
    d = 2**len(weights)
    score = [sum(w*(-1 if j >> i & 1 else 1)
                 for i, w in enumerate(weights)) for j in range(d)]
    assert not any(s in (0, T) for s in score)
    plus = [j for j, s in enumerate(score) if s > 0]
    minus = [j for j, s in enumerate(score) if s < 0]
    P = eye(d)[:, [j for j in range(d) if score[j] > T]]
    Q = eye(d)[:, [j for j in range(d) if score[j] < T]]
    R = Matrix(d, d//2, lambda i, j: int(int(i) & plus[int(j)] == plus[int(j)]))
    kept, other = (plus, minus) if T >= 0 else (minus, plus)
    U, V = R[kept, :], R[other, :]
    assert abs(U.det()) == abs(V.det()) == 1
    K = V*U.inv()
    B = eye(d)[:, kept].row_join(eye(d)[:, other]*K)
    assert abs(B.det()) == 1
    # Compare sublattices by integral coefficients inverse in both directions.
    A = eye(d)[:, [j for j, i in enumerate(kept) if abs(score[i]) > abs(T)]]
    rest = [j for j, i in enumerate(kept) if abs(score[i]) < abs(T)]
    C = eye(d)[:, d//2:].row_join(eye(d)[:, rest])
    low, high = (P, Q) if T >= 0 else (Q, P)
    assert B*A == low
    assert C*C.T*B.inv()*high == B.inv()*high
    assert abs((C.T*B.inv()*high).det()) == 1
    assert B*eye(d//2).col_join(eye(d//2))*U == R
    return P, Q, R, A.cols


def checks():
    cases = periods = bad = 0
    for weights in [(1,), (1, 2), (1, 1, 1), (2, 3, 4), (1, 2, 2, 4),
                    (1, 2, 2, 3, 5), (1, 1, 2, 2, 3, 4)]:
        for T in range(-sum(weights)-1, sum(weights)+2, 2):
            P, Q, R, k = packet(weights, T)
            cases += 1
            if len(weights) > 3 or abs(T) > 4:
                continue
            b = P.rows
            for n, a in [(1, 7), (2, 5), (3, 4)]:
                I = eye(n)
                S = Matrix(n, n, lambda i, j: int(i == (j+1) % n))
                X, Y, Z = (kron(I, U) for U in (P, Q, R))
                O, W, V = (zeros(U.rows, U.cols) for U in (X, Y, Z))
                block = Matrix.vstack(Matrix.hstack(O, O, Y, W, Z, a*Z),
                                      Matrix.hstack(X, O, W, W, Z, kron(S, R)),
                                      Matrix.hstack(O, X, W, Y, V, Z))
                sm = smith_normal_form(block, domain=ZZ)
                diagonal = [abs(int(x)) for x in sm.diagonal() if x]
                assert block.rows-len(diagonal) == n*(b//2-k)
                assert [z for z in diagonal if z != 1] == [a**n-1]*k
                for m in (6, 12, 30, 72):
                    size = prod(gcd(x, m) for x in diagonal)
                    assert size == gcd(a**n-1, m)**k
                    bad += size > 1
                periods += 1
    print(cases, "integral graph splittings;", periods, "original periodic Smith lists;",
          periods*4, "composite-modulus tests;", bad, "nontrivial")


def displaced():
    # Three lower arms, threshold one, weights (1,1,1,1,2).
    weights = [1, 1, 1, 1, 2]
    d = 32
    scores = [sum(w*(-1 if j >> i & 1 else 1)
                  for i, w in enumerate(weights)) for j in range(d)]
    top = [j for j in range(d) if scores[j] >= 1]
    bot = [j for j in range(d) if scores[j] <= -1]
    middle = [j for j in range(d) if scores[j] == 0]
    A = eye(d)[:, top]
    B = eye(d)[:, bot]
    C = Matrix(d, len(top), lambda i, j: int(int(i) & top[int(j)] == top[int(j)]))
    def invariants(M):
        return [abs(int(x)) for x in smith_normal_form(M, domain=ZZ).diagonal() if x]
    assert invariants(A.row_join(C)) == [1]*24
    assert invariants(C[middle, :]) == [1]*7+[2]
    assert invariants(A.row_join(B).row_join(C)) == [1]*31+[2]
    assert 5040**2*1440 < 2**36
    print("Three displaced cuts: last Smith order 2, checked before and after projection")


def prime_products():
    # Compute primitive and cyclotomic parts by gcd removal and exact division.
    checks = 0
    for a in range(2, 12):
        cyc, phi = {}, {}
        for n in range(1, 121):
            div = [k for k in range(1, n) if n % k == 0]
            m = a**n - 1
            cyc[n], rem = divmod(m, prod(cyc[k] for k in div))
            assert not rem
            phi[n] = sum(gcd(k, n) == 1 for k in range(1, n+1))
            if n < 3:
                continue
            for k in div:
                while (g := gcd(m, a**k - 1)) > 1:
                    m //= g
            P = max(k for k in range(2, n+1)
                    if n % k == 0 and all(k % j for j in range(2, k)))
            assert cyc[n] in (m, m*P)
            assert 4*P*m > a**phi[n] and m < 4*a**phi[n]
            assert (m == 1) == ((a, n) == (2, 6))
            checks += 1
    print(checks, "primitive products by independent gcd removal")


if __name__ == "__main__":
    assert __debug__
    alphabet()
    checks()
    displaced()
    prime_products()
