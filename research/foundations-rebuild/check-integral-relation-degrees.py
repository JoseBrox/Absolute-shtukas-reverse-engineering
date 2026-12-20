"""Exact finite checks for AP-007.12a. Tested with Python 3.12 and SymPy 1.14."""

from math import comb, gcd
from random import Random

from sympy import Matrix, diag, eye, kronecker_product
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def check_graph_elimination():
    rng = Random(5659)
    slopes = [(2, 4), (1, 1)]
    slopes.extend((rng.randrange(1, 100), rng.randrange(1, 150)) for _ in range(75))
    for a, b in slopes:
        graph_a, graph_b = 1 + a * a, 1 + b * b
        image_index = gcd(a, b)
        kernel = Matrix([b, a * b, a * b, a]) / image_index
        outside = Matrix([b, a]) / image_index
        matching = Matrix([[a, -b]])
        jacobian_d = (matching * diag(graph_a, graph_b).inv() * matching.T)[0]
        jacobian_e = outside.dot(outside) / kernel.dot(kernel)
        determinant = graph_a * graph_b * jacobian_d * jacobian_e / image_index**2
        assert determinant == outside.dot(outside)


def check_derived_torsion_counts():
    for k in range(1, 20):
        corrections = [
            sum(comb(k, s) * 4 ** (k - s) * comb(s - 1, j) for s in range(j + 1, k + 1))
            for j in range(1, k)
        ]
        euler_torsion = 5**k - 4**k
        euler_torsion += sum((-1) ** j * count for j, count in enumerate(corrections, 1))
        assert euler_torsion == k * 4 ** (k - 1)


def check_dyadic_quartet():
    basis = eye(8)
    e = basis[:, 0]
    a = basis[:, 2] + basis[:, 3]
    b = basis[:, 4] + basis[:, 5]
    c = basis[:, 6] + basis[:, 7]
    saturation = Matrix.hstack(e, a, b, c)
    lattice = Matrix.hstack(e, e - a - c, e - a - b, e - b - c)
    for i, columns in enumerate((saturation, lattice)):
        assert (columns.T * columns).det() == 2 ** (3 + 2 * i)
        join = hermite_normal_form(
            kronecker_product(columns, basis).row_join(kronecker_product(basis, columns))
        )
        assert (join.T * join).det() == 2 ** (24 + 18 * i)
        smith = [abs(pivot) for pivot in smith_normal_form(join).diagonal()]
        assert smith == [1] * (48 - 9 * i) + [2] * (9 * i)


if __name__ == "__main__":
    check_graph_elimination()
    check_derived_torsion_counts()
    check_dyadic_quartet()
    print("Graph elimination, derived torsion counts, and the dyadic quartet passed.")
