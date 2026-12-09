"""Exact GT32 checks of real determinant formulas. Requires Python 3 and SymPy."""
from itertools import combinations
from math import comb, factorial, prod

import sympy as sp


def exponents(dim, degree):
    if dim == 1:
        return [(degree,)]
    return [(n,) + t for n in range(degree + 1)
            for t in exponents(dim - 1, degree - n)]


def power_matrix(matrix, degree):
    """Ordinary symmetric-power matrix on the unnormalized monomial lattices."""
    dim, rank = matrix.shape
    src = exponents(rank, degree)
    tgt = exponents(dim, degree)
    columns = []
    for alpha in src:
        poly = {(0,) * dim: 1}
        for col, exponent in enumerate(alpha):
            for _ in range(exponent):
                new = {}
                for powers, coeff in poly.items():
                    for row in range(dim):
                        if matrix[row, col]:
                            p = list(powers)
                            p[row] += 1
                            mon = tuple(p)
                            new[mon] = new.get(mon, 0) + matrix[row, col] * coeff
                poly = new
        columns.append(sp.Matrix([poly.get(mon, 0) for mon in tgt]))
    return sp.Matrix.hstack(*columns)


def symmetric_gram(gram, k):
    basis = exponents(gram.rows, k)
    norms = [sp.Rational(prod(factorial(n) for n in b), factorial(k)) for b in basis]
    return sp.diag(*norms) * power_matrix(gram, k)


def check(k, Y, S):
    # Keep a nonrectangular elliptic basis, with the actual zero section at S=0.
    X, T = sp.Rational(2, 7), (sp.Rational(-1, 3) if S else sp.Integer(0))
    Y, S = sp.Rational(Y), sp.Rational(S)
    indices = list(range(-2, k))
    node_gram = sp.zeros(comb(k + 2, 2))
    period = sp.Matrix([[1, X, T], [0, Y, S], [0, 0, 1]])
    target = symmetric_gram(period.T * sp.diag(1 / Y, 1 / Y, 1) * period, k)
    sym_constant = prod(sp.Rational(prod(factorial(n) for n in b), factorial(k))
                        for b in exponents(3, k))
    assert target.det() == sym_constant
    r = [(Y + m * S) / Y for m in indices]
    b = [m / v for m, v in zip(indices, r)]
    assert min(r) > 0
    for m in indices:
        Xm, Ym = X + m * T, Y + m * S
        raw_gram = sp.Matrix([[1, Xm], [Xm, Xm**2 + Ym**2]]) / Ym
        gram = symmetric_gram(raw_gram, k)
        p = power_matrix(sp.Matrix([[1, 0], [0, 1], [0, m]]), k)
        node_gram += p * gram.inv() * p.T
    predicted = sp.Integer(1)
    for j in range(k + 1):
        weights = 0
        for subset in combinations(range(len(indices)), j + 1):
            weights += prod(r[h]**k for h in subset) * prod(
                (b[v] - b[u])**2 for u, v in combinations(subset, 2))
        predicted *= prod(comb(j, l) for l in range(j + 1)) * weights
    predicted /= Y**comb(k + 2, 3)
    assert node_gram.det() * target.det() == predicted


if __name__ == "__main__":
    for k in (2, 3, 4):
        for Y, S in ((2, 0), (3, sp.Rational(1, 3)), (4, sp.Rational(-1, 2))):
            check(k, Y, S)
    print("9 exact Betti lattice determinants and 9 independent full node determinants")
