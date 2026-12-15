"""Exact CP-113 arithmetic checks. Python 3.12.16 and SymPy 1.14.0."""
from collections import Counter
from itertools import product, combinations
from math import gcd, prod
from random import Random

from sympy import Matrix, ZZ, diag, eye, zeros, kronecker_product
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

rng = Random(113)
moduli = (2, 4, 6, 8, 27, 35, 210, 307, 5040)


def smith(A):
    if not A.rows or not A.cols:
        return [], eye(A.rows), eye(A.cols)
    D, U, V = [x.to_Matrix() for x in smith_normal_decomp(
        DomainMatrix.from_Matrix(A).convert_to(ZZ))]
    assert U*A*V == D and abs(U.det()) == abs(V.det()) == 1
    return [abs(int(x)) for x in D.diagonal() if x], U, V


def perp(A):
    d, _, V = smith(A.T)
    return V[:, len(d):]


def reading(marks, colors, B):
    b = marks[0].rows
    S = diag(*(marks[i] for i in colors))
    values, increments = [], []
    for v in (B[:, i] for i in range(B.cols)):
        A = S.row_join(kronecker_product(v, eye(b)))
        d, U, _ = smith(A)
        increments.append(len(d)-S.cols)
        S = U.inv()[:, :len(d)]
        values += [x for x in d if x > 1]
    assert S.rows == S.cols
    return values, increments


def count(colors, B, high):
    n = len(colors)
    flags = []
    for j in range(3):
        slots = [i for i in range(n) if (colors[i] == j) != high]
        flags.append(eye(n)[:, slots])
    k = 0
    for i in range(n):
        old = [W.rank() for W in flags]
        flags = [W.row_join(B[:, i]) for W in flags]
        k += all(W.rank()-a == int(high) for W, a in zip(flags, old))
    assert k <= min(colors.count(j) for j in range(3))
    return k


def check(colors, B, low, split):
    assert B.det()
    assert all(prod(smith(x.row_join(y))[0]) == 1 and
               x.row_join(y).rank() == x.cols+y.cols
               for x, y in combinations(low, 2))
    t = smith(Matrix.hstack(*low))[0]
    for high in (False, True):
        marks, model = (list(map(perp, low)), list(map(perp, split))) if high else (low, split)
        k = count(colors, B, high)
        x, d = reading(marks, colors, B)
        y, f = reading(model, colors, B)
        assert d == f and prod(x) == prod(y)*prod(t)**k
        stats[("high" if high else "low", k)] += 1
        if high or len(colors) == 3 or not k:
            for M in moduli:
                def trunc(a):
                    return prod(gcd(i, M) for i in a)
                assert trunc(x) <= prod(y)*trunc(t)**k
                if high:
                    assert trunc(x) <= trunc(y)*trunc(t)**k


def simple(D):
    E = eye(3)
    return [E[:, 0], E[:, 1], Matrix([1, 1, D])], [E[:, i] for i in range(3)]


def random_basis(n):
    while True:
        B = Matrix(n, n, lambda i, j: rng.choice((-12, -3, -1, 0, 0, 2, 6, 15)))
        if B.det():
            return B


def packet():
    # The actual incidence example in CP112-M section 4.
    weights = (1, 1, 1, 1, 2)
    words = range(32)
    def score(i):
        return sum(w*(1-2*((i >> j) & 1)) for j, w in enumerate(weights))
    middle = [i for i in words if score(i) == 0]
    top = [j for j in words if score(j) >= 1]
    A = Matrix([[int(i & j == j) for j in top] for i in middle])
    d = smith(A)[0]
    assert d == [1]*7+[2]
    print("weighted packet", A.shape, "nonzero Smith entries", d)


def chain():
    # Two nontrivial planes and four lines. Obscure the basis by integral shears.
    n = 8
    E = eye(n)
    for _ in range(13):
        i, j = rng.sample(range(n), 2)
        E[:, i] += rng.choice((-1, 1))*E[:, j]
    q, p, r, s, a, b, c, d = (E[:, i] for i in range(n))
    A = [Matrix.hstack(q, r, a, b, c), Matrix.hstack(q, r, a, b, c, p)]
    B = [Matrix.hstack(p, s, d), Matrix.hstack(p, s, d, a)]
    C = [q+p, Matrix.hstack(q+p, r+s, b)]
    assert prod(smith(A[0].row_join(B[0]))[0]) == 1
    assert A[0].row_join(B[0]).rank() == n
    assert B[1].row_join(C[1]).rank() == B[1].cols+C[1].cols
    assert prod(smith(B[1].row_join(C[1]))[0]) == 1
    assert all(prod(smith(x.row_join(y))[0]) == 1 for x, y in product(A, C))
    assert [[x.row_join(y).rank()-x.cols for y in C] for x in A] == [[1, 2], [0, 1]]
    marks = A+B+C
    for _ in range(12):
        colors = [rng.randrange(6) for _ in range(3)]
        V = random_basis(3)
        costs, inc = reading(marks, colors, V)
        prices = [rng.randrange(1, 11) for _ in range(3)]
        left = prod(costs)*prod(a**d for a, d in zip(prices, inc))
        right = prod(sum(abs(V[j, i])*prices[i] for i in range(3))**(n-marks[k].cols)
                     for j, k in enumerate(colors))
        assert left <= right
    print("two moving planes in rank eight, 12 exact price checks")


if __name__ == "__main__":
    assert __debug__
    stats = Counter()
    packet()
    chain()
    for D in (2, 6, 25, 72):
        for B in (eye(3), Matrix([[1, 0, 0], [0, 1, 0], [1, 1, 1]]),
                  Matrix([[1, 0, 0], [1, 1, 0], [1, 0, 1]]),
                  Matrix([[6, 0, 0], [3, 10, 0], [9, 15, 25]])):
            check([0, 1, 2], B, *simple(D))
        for n in (3, 4, 5):
            for _ in range(5):
                check([i % 3 for i in range(n)], random_basis(n), *simple(D))
    # Two simultaneous occurrences of the same extra group.
    for B in (Matrix([[1, 0, 0], [0, 1, 0], [1, 1, 1]]),
              Matrix([[1, 0, 0], [1, 1, 0], [1, 0, 1]])):
        check([0, 1, 2]*2, diag(B, B), *simple(12))
    # Include a relation plane as well as a nontrivial lattice extension.
    plane = [Matrix([1, 0]), Matrix([0, 1]), Matrix([1, 1])]
    low, split = simple(6)
    for _ in range(4):
        check([0, 1, 2], random_basis(3),
              [diag(u, v) for u, v in zip(low, plane)],
              [diag(u, v) for u, v in zip(split, plane)])
    assert stats["low", 2] and stats["high", 2]
    print("full index comparisons by case and multiplicity", sorted(stats.items()))
    print("truncations in the stated cases", moduli)
