"""Exact finite checks of AP-007.30c, equations (5), (14) and (15).

Run with Python 3 and SymPy. The checks use ordinary integer matrices and
constant scores. They do not model arbitrary physical flags.
"""
from itertools import combinations, product
from math import comb

from sympy import Matrix, diag, eye, kronecker_product, zeros


def loss(matrix, scores, prime):
    """Geometric minus local volume, using the minor formula at constant scores."""
    g = f = None
    for basis in combinations(range(matrix.cols), matrix.rows):
        d = abs(int(matrix[:, list(basis)].det()))
        if d == 0:
            continue
        s = t = sum(scores[i] for i in basis)
        while d % prime == 0:
            d //= prime
            t -= 1
        g = s if g is None else max(g, s)
        f = t if f is None else max(f, t)
    return g - f


def check(block, n, j, scores=None):
    m, c = block.shape
    size = m + c
    p = eye(size)
    p[:m, m:] = block
    base = p[:m, :]
    d = p - eye(size)
    full = kronecker_product(*([p] * n))
    raising = zeros(size**n)
    for i in range(n):
        raising += kronecker_product(eye(size**i), d, eye(size ** (n - 1 - i)))
    words = list(product(range(size), repeat=n))
    level = [sum(x < m for x in word) for word in words]
    top = [a for a, v in enumerate(level) if v >= j]
    rest = [a for a, v in enumerate(level) if v < j]
    selected = full[top, :]
    reduced = selected[:, top].inv() * selected[:, rest]
    coefficient = n * comb(n - 1, j - 1) * m ** (j - 1) * c ** (n - j)
    assert (selected * selected.T).det() == (base * base.T).det() ** coefficient
    for i, a in enumerate(top):
        for h, b in enumerate(rest):
            scale = (-1) ** (level[a] - j) * comb(level[a] - level[b] - 1, level[a] - j)
            assert reduced[i, h] == scale * full[a, b]
    difference = (diag(*(level[a] for a in top)) * reduced
                  - reduced * diag(*(level[b] for b in rest)))
    assert difference == (full[top, top].inv() * raising[top, rest] * full[rest, rest])
    if (m, c, n, j) == (1, 1, 4, 2):
        assert (reduced.rank(), difference.rank()) == (5, 4)
    if scores is not None:
        sums = [sum(scores[x] for x in w) for w in words]
        for prime in (2, 7):
            original = loss(base, scores, prime)
            assert original > 0
            assert loss(selected, sums, prime) == coefficient * original


if __name__ == "__main__":
    for threshold in (1, 2):
        check(Matrix([[14, 28]]), 2, threshold, [0, 3, 5])
        check(Matrix([[14], [-28]]), 2, threshold, [0, 1, 6])
    for threshold in (1, 2, 3, 4):
        check(Matrix([[1]]), 4, threshold)
    for threshold in (1, 2):
        check(Matrix([[1, 2], [-3, 5]]), 2, threshold)
    print("All checks passed.")
