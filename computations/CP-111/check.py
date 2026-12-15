"""Exact finite tests for CP-111. Run with Python 3.12 and SymPy 1.14."""
from fractions import Fraction as F
from itertools import combinations
from math import floor, prod
from random import Random

from sympy import Matrix, ZZ, eye, zeros
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

rng = Random(111)


def smith(A):
    if not A.rows or not A.cols:
        return [], eye(A.rows), eye(A.cols)
    D, U, V = [x.to_Matrix() for x in smith_normal_decomp(
        DomainMatrix.from_Matrix(A).convert_to(ZZ))]
    assert U*A*V == D and abs(U.det()) == abs(V.det()) == 1
    return [abs(int(x)) for x in D.diagonal() if x], U, V


def primitive(A):
    d, U, _ = smith(A)
    return U.inv()[:, :len(d)]


def kernel(A):
    d, _, V = smith(A)
    return V[:, len(d):]


def order(A):
    return prod(smith(A)[0])


def random_matrix(n, m):
    return Matrix(n, m, lambda i, j: rng.randrange(-4, 5))


def add(S, col):
    L = S.row_join(col)
    return primitive(L), order(L)


def graph_cuts():
    strict, positive, noninjective = 0, 0, 0
    for _ in range(72):
        n = rng.randrange(2, 6)
        k = rng.randrange(1, n)
        m = rng.randrange(1, 4)
        S = primitive(random_matrix(n, rng.randrange(1, n+1)))
        g = random_matrix(m, n)
        if rng.randrange(2):
            g[0, :] *= 6
        noninjective += int((g*S).rank() < S.cols)
        T = S.col_join(zeros(m, S.cols))
        loss = 1
        graph = eye(n).col_join(g)
        for i in range(n):
            T, q = add(T, graph[:, i])
            loss *= q
        expected = order(g*S)
        assert loss >= expected and loss % expected == 0
        strict += int(loss > expected)
        assert T.cols == n + (g*S).rank()
        # Staggered cut including an independent context.
        R = primitive(random_matrix(2, 1))
        T = Matrix.diag(R, S)
        X = k + 2
        K = T[:X, :]*kernel(T[X:, :])
        initial = order(T[X:, :])
        positive += int(initial > 1)
        whole, part = 1, 1
        cols = random_matrix(X, 2).row_join(eye(X))
        for i in range(cols.cols):
            v = cols[:, i]
            old = order(T[X:, :])
            T, a = add(T, v.col_join(zeros(n-k, 1)))
            K, b = add(K, v)
            assert a*order(T[X:, :]) == b*old
            whole *= a
            part *= b
        assert whole == initial * part
    print("72 graph and contextual cut tests;", strict, "strict graph bounds;",
          positive, "nonunit cut indices;", noninjective, "maps with kernel")


def val(x, p):
    assert x
    a = 0
    while x % p == 0:
        a += 1
        x //= p
    return a


def rays():
    count = upper = lower = nontrivial = 0
    for u in (0, 1, 2, 4, 6, 8, 24):
        # One primitive line per output, b = 2.
        top = Matrix.diag(Matrix([1, 0]), Matrix([1, u]))
        for s, t in ((1, 1), (2, 3), (3, 2), (8, 8), (9, 0)):
            V = (s*eye(2)).col_join(t*eye(2))
            A = top.row_join(V).row_join(eye(4))
            orders = smith(top.row_join(V))[0]
            minors = []
            for I in combinations(range(8), 4):
                z = abs(int(A[:, I].det()))
                if z:
                    minors.append((sum((2, 2, 1, 1, 0, 0, 0, 0)[i]
                                       for i in I), z))
            if u in (2, 8):
                base = A.row_join(Matrix.diag(Matrix([0, 1]), Matrix([0, 1])))
                rawminors = [(I, abs(int(base[:, I].det())))
                             for I in combinations(range(10), 4)]
            for p in (2, 3, 5):
                a = [val(x, p) for x in orders]
                for k in range(1, 6):
                    J = max(k*i for i, z in minors)
                    D = max(k*i-val(z, p) for i, z in minors)
                    B = sum(min(k, x) for x in a)
                    hi = B + k*sum(x >= k for x in a)
                    assert B <= J-D <= hi
                    if k > max(a):
                        assert J-D == sum(a)
                    if u in (2, 8):
                        # Original scores outside the band, including lower inputs.
                        scores = [7*k, 9*k, k, k, 0, 0, 0, 0, -3*k, -5*k]
                        raw = [(sum(scores[i] for i in I), z)
                               for I, z in rawminors if z]
                        assert max(x for x, z in raw)-max(
                            x-val(z, p) for x, z in raw) == J-D
                    count += 1
                    nontrivial += int(J-D > 0)
                    lower += int(J-D > B)
                    upper += int(J-D < hi)
    print(count, "priority minor enumerations;", nontrivial,
          "positive gaps;", lower, "strict lower and", upper, "strict upper bounds")


def multiple_stages():
    count = lower = upper = 0
    # In width one both starting steps are zero. The first column can
    # overflow its k digits. The second can recover that loss or fail to.
    for a in (1, 2, 4, 8, 9, 24):
        for c in (0, 1, 3):
            for d in (1, 4, 9):
                A = Matrix([[a, c, 1, 0], [0, d, 0, 1]])
                for p in (2, 3):
                    for k in (1, 2, 3):
                        cols = [2*k, k, 0, 0]
                        gap = 3*k - max(sum(cols[i] for i in I) - val(z, p)
                                        for I in combinations(range(4), 2)
                                        if (z := int(A[:, I].det())))
                        exps = (val(a, p), val(d, p))
                        lo = sum(min(k, j) for j in exps)
                        hi = lo + 2*k*sum(j >= k for j in exps)
                        assert lo <= gap <= hi
                        lower += int(gap > lo)
                        upper += int(gap < hi)
                        count += 1
    assert lower and upper
    print(count, "two-column priority tests;", lower, "strict lower and",
          upper, "strict upper bounds")


def lexicographic():
    checks = 0
    for n in range(1, 10):
        d = 2**n
        running = 0
        for j in range(1, d+1):
            running += n - 2*(j-1).bit_count()
            # L(j/d) log 2 <= H(j/d), clearing d and exponentiating.
            assert running >= 0
            assert 2**running * j**j * (d-j)**(d-j) <= d**d
            checks += 1
    assert 4**125 < 3**125 * 2**52  # log(4/3)/(4 log 2) < 13/125
    print(checks, "lexicographic prefixes through width 9")


def refinement():
    H = [F(0)]
    for j in range(1, 129):
        H.append(H[-1]+F(1, j))
    count = 0
    for n in (1, 2, 5, 23, 64, 128):
        for m in range(1, 10):
            weights = [rng.randrange(1, 16) for _ in range(m)]
            c = [F(i, sum(weights)) for i in weights]
            y = sorted((x/j for j in range(1, n+1) for x in c), reverse=True)
            assert all(y[j-1] <= F(1, j) for j in range(1, n+1))
            assert sum(y[n:]) <= sum(x*(H[n]-H[floor(n*x)]) for x in c)
            assert sum(y) == H[n]
            count += 1
    print(count, "rational squared-weight refinements")


if __name__ == "__main__":
    assert __debug__
    graph_cuts()
    rays()
    multiple_stages()
    lexicographic()
    refinement()
