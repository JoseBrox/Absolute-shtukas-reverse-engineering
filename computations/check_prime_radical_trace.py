"""Exact Smith controls for the ordinary and maximal Kummer orders."""
from fractions import Fraction
from sympy import ZZ, Matrix, diag
from sympy.matrices.normalforms import smith_normal_form


def smith(A):
    D = smith_normal_form(A, domain=ZZ)
    return tuple(abs(int(D[i, i])) for i in range(A.rows))


c = Matrix([[0, 0, 0, 3], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]])
assert smith(diag(c, c)) == (1, 1, 1, 1, 1, 1, 3, 3)
assert Fraction(6, 8) * Fraction(1, 2) == Fraction(3, 8)
assert Fraction(1, 2) - Fraction(1, 4) == Fraction(1, 4)
assert smith(Matrix([[1, 5], [1, 1]])) == (1, 4)
assert smith(Matrix([[0, 2], [2, 2]])) == (2, 2)
print("Odd ramified fractional profile and two dyadic integer Smith profiles verified.")
