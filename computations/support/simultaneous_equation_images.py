"""Exact finite checks for AP-007.34x8j8.

Run with Python 3 and SymPy, with assertions enabled. The scalar test uses
the values 0, 1, 2 and infinity at each of the seven nonempty subsets of
three groups. The plane obstruction, subspace calculation, and integer
images use the actual matrices below. No numerical rank threshold is used.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd

from sympy import Matrix, Rational as Q, eye, zeros


def subsets(indices):
    return [s for n in range(1, len(indices) + 1)
            for s in combinations(indices, n)]


def affine_models():
    """For every passing scalar table construct the weighted indicator model."""
    inf = 3  # label for an excluded unit output
    masks = range(8)
    comparable = [(a, b) for a in masks for b in masks if a & b == a]
    monotone = passing = 0
    for values in product(range(4), repeat=7):
        r = (0,) + values
        if any(r[a] > r[b] for a, b in comparable):
            continue
        monotone += 1
        if any(r[a & b] == r[a] == r[b] < inf and r[a | b] != r[a]
               for a, b in combinations(masks, 2)):
            continue
        passing += 1
        finite = [a for a in masks if r[a] < inf]
        # Close up a set by adjoining every element that does not change it.
        largest = {}
        for a in finite:
            m = a
            for b in finite:
                if a & b == a and r[b] == r[a]:
                    m |= b
            assert r[m] == r[a]
            largest[a] = m
        pos = sorted({largest[a] for a in finite if r[a] > 0})
        edges = [(largest[a], largest[b]) for a, b in comparable
                 if 0 < r[a] <= r[b] < inf]
        assert all(largest[a] == largest[b] for a, b in comparable
                   if r[a] == r[b] < inf)
        upper = [frozenset(s) for s in [()] + subsets(pos)
                 if all(a not in s or b in s for a, b in edges)]
        # Work in squared lengths of total mass three. Reserve 1/4 of
        # a unit in equal positive shares for all upper sets.
        tiny = Fraction(1, 4 * len(upper))
        weights = dict.fromkeys(upper, tiny)
        residual = {a: r[a] - tiny * sum(a in s for s in upper) for a in pos}
        levels = sorted({0, *residual.values(), Fraction(11, 4)})
        for left, right in zip(levels, levels[1:]):
            weights[frozenset(a for a in pos if residual[a] >= right)] += right - left
        assert sum(weights.values()) == 3 and min(weights.values()) > 0
        # Check independence via the principal upper sets in increasing order.
        order = sorted(pos, key=r.__getitem__)
        for i, a in enumerate(order):
            principal = set.intersection(*(set(s) for s in upper if a in s))
            assert principal in upper and not principal.intersection(order[:i])
        # Include the origin class. Check the actual common affine hull
        # and the inner products against every point that survives.
        for a in range(1, 8):
            common = {m for m in largest.values() if a & m == a}
            assert bool(common) == (r[a] < inf)
            if common:
                assert largest[a] in common
                for m in common:
                    assert sum(w for s, w in weights.items()
                               if largest[a] in s and m in s) == r[a]
    return monotone, passing


def intersection_test():
    """Recover prescribed planes and a line from three groups on Q^3."""
    e, f, g = (eye(3).col(i) for i in range(3))
    V = {(i,): eye(3) for i in range(3)}
    V.update({(0, 1): e.row_join(f), (0, 2): (e - g).row_join(f),
              (1, 2): f.row_join(g), (0, 1, 2): f})
    # In each domain choose a non-diagonal metric via a fixed injective map.
    T = Matrix([[1, 1, 0], [1, 0, 1], [1, -1, 3]])
    maps = {}
    for I in V:
        maps[I] = Matrix.vstack(*[(T * V[I] if set(J) <= set(I)
                                   else zeros(3, V[I].cols)) for J in V])
    r = sum(v.cols for v in V.values())
    assert Matrix.hstack(*maps.values()).rank() == r
    n = maps[0,].rows
    groups = []
    for i in range(3):
        directions = Matrix.hstack(*[maps[J] - maps[i,] * V[J] for J in V if i in J])
        normals = Matrix.hstack(*directions.T.nullspace()).T
        groups.append(normals.row_join(-normals * maps[i,]))
    for I, Y in maps.items():
        equations = Matrix.vstack(*(groups[i] for i in I))
        rows = equations[:, :n]
        # Elimination gives the codimension of the output space.
        assert equations.rank() - rows.rank() == 3 - V[I].cols
        assert (equations * Y.col_join(V[I])).is_zero_matrix
        assert rows.col_join(Y.T).rank() == rows.rank()
    return r


def plane_test():
    delta = Q(1, 100)
    v = [eye(2).col(i) for i in range(2)]
    v.append(v[0] + v[1])
    s = [w / w.dot(w) for w in v]
    G = Matrix([[1, -Q(3, 4)], [-Q(3, 4), 1]])
    R = {(i,): w * w.T + delta * eye(2) for i, w in enumerate(v)}
    R[()] = zeros(2)
    R[0, 1, 2] = (16 + 3 * delta) * eye(2)
    c = Q(7, 4)
    t = 3 * sum(s[i].dot(R[i,] * s[i]) for i in range(3))
    for i, j in combinations(range(3), 2):
        A = v[i].row_join(v[j])
        R[i, j] = A * G.inv() * A.T + 2 * delta * eye(2)
        w = A.T.inv() * Matrix([1, -1])
        t -= 2 * c * (s[i].dot(R[i,] * w) - s[j].dot(R[j,] * w))
        t += c ** 2 * w.dot(R[i, j] * w)
    for I in R:
        for J in R:
            if set(I) < set(J):
                B = R[J] - R[I]
                assert B[0, 0] > 0 and B.det() > 0
    assert t == -Q(173, 200)
    return t


def index(A):
    """Index of the column image in the full row lattice for full row rank."""
    r, n = A.shape
    d = gcd(*(int(A[:, cols].det()) for cols in combinations(range(n), r)))
    assert d > 0
    return d


def images(A, y, least):
    # For A w = y x, the index on x is the order of y modulo A Z^n.
    assert A * least == y
    answer = []
    for I in subsets(range(A.rows)):
        B = A[list(I), :]
        C = B.row_join(y[list(I), :])
        answer.append(index(B) // index(C))
    return answer


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    first = Matrix([[0, 1, 0], [0, 0, 1], [2, 1, 1]])
    y = Matrix([0, 0, 1])
    least = Matrix([Q(1, 2), 0, 0])
    assert images(first, y, least) == [1, 1, 1, 1, 1, 1, 2]
    first[2, 1] = first[2, 2] = 2
    assert images(first, y, least) == [1, 1, 2, 1, 2, 2, 2]
    A = Matrix([[0, 1, 0], [42, 1, 2], [-42, 1, 35]])
    indices = images(A, Matrix([0, 1, -1]), Matrix([Q(1, 42), 0, 0]))
    assert indices == [1, 1, 1, 2, 7, 3, 42]
    print("Three-prime example, indices on singletons, pairs and triple:", indices)
    print("Plane certificate, value forced for a sum of squares:", plane_test())
    print("Varying domains, joint rank of the minimum vectors:", intersection_test())
    counts = affine_models()
    assert counts == (719, 368)
    print("Scalar tables among 16384, monotone and exactly realized:", counts)


if __name__ == "__main__":
    main()
