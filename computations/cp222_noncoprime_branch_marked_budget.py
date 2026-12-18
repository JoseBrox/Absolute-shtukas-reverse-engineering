#!/usr/bin/env python3
"""Exact CP-222 noncoprime parity, branch and composite-refinement checks.

Python 3 + SymPy; source multiplication in the actual two-root monomial
basis, true integer kernel outputs by HNF, invariant factors by Smith.
"""
from itertools import product
from math import gcd, lcm
from sympy import Matrix, SparseMatrix, ZZ, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def smith(mat):
    S = smith_normal_form(mat, domain=ZZ)
    return sorted(abs(int(S[i, i])) for i in range(min(S.shape)) if S[i, i])


def koutput(readout, constraint):
    H = hermite_normal_form(Matrix.vstack(readout, constraint))
    piv = [max(i for i in range(H.rows) if H[i, j]) for j in range(H.cols)]
    assert piv == sorted(set(piv))
    return H[: readout.rows, [j for j, i in enumerate(piv) if i < readout.rows]]


def val(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


class Chart:
    def __init__(self, p, N, m, n, a):
        self.p, self.N, self.m, self.n, self.a = p, N, m, n, a
        self.d = gcd(m, n)
        self.M, self.L = m // self.d, n // self.d
        self.Q = N * lcm(m, n)
        self.D = self.M * self.L * min(a, self.d - a)
        self.g = (self.M - 1) * (self.L - 1) // 2
        self.B = list(product(range(N * m), range(n)))
        self.i = {word: i for i, word in enumerate(self.B)}
        self.r = len(self.B)
        # Enumerate the image BEFORE any theoretical conductor/Smith formula.
        # Every monomial in the branch image is an A-multiple of a reduced
        # Cartesian monomial, so this gives the true minimum in each class.
        self.ap = [None] * self.Q
        for i, j in self.B:
            wt = i * self.L + j * self.M
            b = wt % self.Q
            self.ap[b] = wt if self.ap[b] is None else min(wt, self.ap[b])
        assert all(i is not None for i in self.ap)

    def monomial(self, i, j):
        z, j = divmod(j, self.n)
        q, i = divmod(i + self.m * z, self.N * self.m)
        return self.i[i, j], self.p**q

    def mult(self, dx, dy):
        out = {}
        for s, (i, j) in enumerate(self.B):
            t, c = self.monomial(i + dx, j + dy)
            out[t, s] = c
        return SparseMatrix(self.r, self.r, out)

    def branch(self, normal=False):
        ap = list(range(self.Q)) if normal else self.ap
        out = {}
        for v, (i, j) in enumerate(self.B):
            w = i * self.L + j * self.M
            u = w % self.Q
            out[u, v] = self.p**((w - ap[u]) // self.Q)
        return SparseMatrix(self.Q, self.r, out)

    def branchpower(self, power, normal=False):
        source = self.ap
        target = list(range(self.Q)) if normal else self.ap
        out = {}
        for j, s in enumerate(source):
            i = (s + power) % self.Q
            out[i, j] = self.p**((s + power - target[i]) // self.Q)
        return SparseMatrix(self.Q, self.Q, out)

    def row(self):
        return SparseMatrix.hstack(self.mult(0, self.a * self.L),
                                   -self.mult(self.a * self.M, 0))

    def grade(self, i, word):
        x, y = self.B[i]
        return ((x - bool(word & 1) * self.a * self.M) % self.m,
                (y - bool(word & 2) * self.a * self.L) % self.n)


def elementary(p, r, k):
    return [1] * (r - k) + [p] * k


def parity(A):
    p, Q, D, g, r = A.p, A.Q, A.D, A.g, A.r
    row = A.row()
    assert all(A.grade(i, 3) == A.grade(j % r, 1 if j < r else 2)
               for (i, j), _ in row.todok().items())
    beta, betabar = A.branch(), A.branch(normal=True)
    assert smith(beta) == [1] * Q
    assert smith(betabar) == elementary(p, Q, g)
    u, o = A.branchpower(A.a*A.M*A.L), zeros(Q, r)
    # This is the *simultaneous* image of the actual graph. In diagonal
    # coordinates it is precisely the HNF of w^D T.
    R = SparseMatrix.vstack(SparseMatrix.hstack(beta, o),
                            SparseMatrix.hstack(o, beta))
    K = koutput(R, row)
    assert K.rows == 2*Q and K.cols == Q and K[:Q, :] == K[Q:, :]
    assert hermite_normal_form(K[:Q, :]) == hermite_normal_form(A.branchpower(D))
    assert smith(K[:Q, :]) == elementary(p, Q, D)
    assert smith(koutput(SparseMatrix.hstack(zeros(Q, Q), eye(Q)),
                          SparseMatrix.hstack(u, -u))) == [1] * Q
    norm = SparseMatrix.diag(*(p**(a//Q) for a in A.ap))
    assert norm * beta == betabar
    assert smith(norm * K[:Q, :]) == elementary(p, Q, D+g)
    # True primitive pullback with the other coordinate on the original
    # chart: s+c=0 and t=o, with no rational change of the named input.
    if r <= 24:
        Z, I = SparseMatrix.zeros(r, r), SparseMatrix.eye(r)
        raw = SparseMatrix.vstack(SparseMatrix.hstack(row, Z, Z),
                                  SparseMatrix.hstack(I, Z, I, Z),
                                  SparseMatrix.hstack(Z, I, Z, -I))
        read = SparseMatrix.hstack(o, o, o, beta)
        assert hermite_normal_form(koutput(read, raw)) == hermite_normal_form(K[:Q, :])
    return 1


def isolation(A):
    p, Q, d = A.p, A.Q, A.d
    bx, by = A.mult(A.M, 0), A.mult(0, A.L)
    # Compute the actually supported ideal as the kernel of Y-X and project.
    supported = koutput(A.branch(), by-bx)
    shift = (d-1)*A.M*A.L
    cand = d * A.branchpower(shift)
    assert hermite_normal_form(supported) == hermite_normal_form(cand)
    # The rational integer d is a p-adic unit times p^v; strip the unit
    # after Smith over Z, not by silently assuming d is a p-power.
    d0 = p**val(d, p)
    assert [p**val(x, p) for x in smith(supported)] == [
        i*d0 for i in elementary(p, Q, shift)]
    norm = SparseMatrix.diag(*(p**(a//Q) for a in A.ap))
    assert [p**val(x, p) for x in smith(norm*supported)] == [
        i*d0 for i in elementary(p, Q, shift+A.g)]
    return 1


def matrices(A, B):
    r, s = B.m//A.m, B.n//A.n
    assert r*A.m == B.m and s*A.n == B.n
    C = {}
    for j, (i, k) in enumerate(A.B):
        ii, v = B.monomial(r*i, s*k)
        C[ii, j] = v
    C = SparseMatrix(B.r, A.r, C)
    mul = B.Q//A.Q
    D, Dbar = {}, {}
    for j, src in enumerate(A.ap):
        w = mul*src
        i = w % B.Q
        D[i, j] = A.p**((w-B.ap[i])//B.Q)
        wbar = mul*j
        Dbar[wbar, j] = 1
    D = SparseMatrix(B.Q, A.Q, D)
    Dbar = SparseMatrix(B.Q, A.Q, Dbar)
    assert B.branch()*C == D*A.branch()
    assert B.branch(normal=True)*C == Dbar*A.branch(normal=True)
    assert B.row()*SparseMatrix.diag(C, C) == C*A.row()
    assert all(B.grade(i, word) == (r*A.grade(j, word)[0],s*A.grade(j, word)[1])
               for (i, j), _ in C.todok().items() for word in range(16))
    assert B.D*A.Q == A.D*B.Q
    return C, D, Dbar


def chain(p, N, charts):
    A, B, C = [Chart(p,N,*jet) for jet in charts]
    X, Y, Z = matrices(A,B), matrices(B,C), matrices(A,C)
    assert tuple(b*a for a,b in zip(X,Y)) == Z
    return 1



def unequal(p, k, d):
    A = Chart(p, 1, d*k, d*(k+1), 0)
    Q, g = A.Q, A.g
    X, Y = A.mult(1, 0), A.mult(0, 1)
    row = SparseMatrix.hstack(Y, -X)
    o, beta = SparseMatrix.zeros(Q, A.r), A.branch()
    old = koutput(SparseMatrix.hstack(o, beta), row)
    assert hermite_normal_form(old) == hermite_normal_form(A.branchpower(k))
    E = SparseMatrix.hstack(A.branchpower(k), A.branchpower(k*k-1))
    kept = koutput(SparseMatrix.hstack(zeros(Q,Q),eye(Q)),
                   SparseMatrix.hstack(A.branchpower(k),-A.branchpower(k+1)))
    assert hermite_normal_form(kept) == hermite_normal_form(E)
    assert smith(kept.inv()*old) == elementary(p,Q,1)
    assert smith(A.branch(normal=True)) == elementary(p,Q,g)
    if k == d == 2:
        B = Chart(p, 1, A.Q,A.Q,0)
        rt, st = k+1,k
        newrow = SparseMatrix.hstack(B.mult(0,st),-B.mult(rt,0))
        newoutput = koutput(SparseMatrix.hstack(zeros(B.Q,B.r),B.branch()),
                             newrow)
        assert hermite_normal_form(newoutput) == hermite_normal_form(B.branchpower(k))
        assert smith(newoutput) == elementary(p,B.Q,k)
        push = matrices(A,B)[0]
        assert newrow*SparseMatrix.diag(push,push) == push*row
    # Independent invariant-stage check, one coefficient basis vector for
    # each named word and the displayed parity relation in this basis.
    for word in range(16):
        r,s = bool(word & 1), bool(word & 2)
        inv = [(i,j) for i,j in A.B if (i-r)%A.m==0 and (j-s)%A.n==0]
        assert inv == [(r,s)]
    P = zeros(2*A.r,2)
    P[A.i[1,0],0] = P[A.r+A.i[0,1],1] = 1
    literal = row*P
    assert list(literal[A.i[1,1],:]) == [1,-1] and sum(abs(c) for c in literal) == 2
    return 1


def strict_unequal(p,N,k,d):
    ell = k+1
    A = Chart(p,N,d*k,d,0)
    B = Chart(p,N,d*k,d*ell,0)
    profiles = [(A,1,1,1,k), (B,1,ell,ell,k*ell)]
    if k == 2 and N == 1:
        C = Chart(p,N,d*k*ell,d*k*ell,0)
        profiles.append((C,ell,k*ell,ell,k*ell))
    for S,rx,sy,expected,yp in profiles:
        x,y = S.mult(rx,0),S.mult(0,sy)
        beta, o = S.branch(), zeros(S.Q,S.r)
        actual = koutput(SparseMatrix.hstack(beta,o), SparseMatrix.hstack(y,-x))
        assert hermite_normal_form(actual) == hermite_normal_form(S.branchpower(expected))
        X,Y = S.branchpower(expected),S.branchpower(yp)
        target = koutput(SparseMatrix.hstack(eye(S.Q),zeros(S.Q,S.Q)),
                         SparseMatrix.hstack(Y,-X))
        assert smith(target) == [1]*S.Q
        assert smith(actual) == elementary(p,S.Q,expected)
        assert expected*A.Q == S.Q
    for (U,r,s,_,_),(V,rr,ss,_,_) in zip(profiles,profiles[1:]):
        f = matrices(U,V)[0]
        u = SparseMatrix.hstack(U.mult(0,s),-U.mult(r,0))
        v = SparseMatrix.hstack(V.mult(0,ss),-V.mult(rr,0))
        assert v*SparseMatrix.diag(f,f) == f*u
    assert A.g == 0 and B.g == k*(k-1)//2
    return 1

if __name__ == "__main__":
    cases = [(m,n,a) for m,n in ((2,2),(3,3),(4,6),(6,9),(2,6),(4,10))
             for a in range(gcd(m,n))]
    print(sum(parity(Chart(p,N,m,n,a)) for p,N,(m,n,a) in
              product((2,3,5,7), (1,2), cases)),
          "literal rank-16 parity corner, true primitive and selected Smith checks")
    print(sum(isolation(Chart(p,N,m,n,1)) for p,N,(m,n) in
              product((2,3,5,7), (1,2), ((2,2),(3,3),(4,6),(6,9)))),
          "actual discarded-branch conductor Smith checks")
    print(sum(unequal(p,k,d) for p,k,d in product((2,3,5,7),(2,3,4),(2,3))),
          "actual unequal-grade parity, strict catch-up and inherited invariant checks")
    print(sum(strict_unequal(p,N,k,d) for p,N,k,d in
              product((2,3,5,7), (1,2), (2,3), (2,))),
          "strict inherited unequal-grade activation and persistent Tor checks")
    chains = (
        ((2,2,1),(4,6,1),(12,12,6)),
        ((2,4,1),(4,4,2),(4,8,2)),
        ((6,4,1),(6,12,3),(12,12,6)),
        ((2,3,0),(4,6,0),(12,12,0)),
    )
    print(sum(chain(p,N,c) for p,N,c in product((2,3,5,7),(1,2),chains)),
          "composed Cartesian, marked row and selected branch matrix chains")
