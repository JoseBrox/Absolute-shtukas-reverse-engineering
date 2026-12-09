"""Exact tame local residual lift tests for the CB72 Legendre fiber."""
from itertools import product
from math import comb

from sympy import Matrix, diag, eye
from sympy.matrices.normalforms import hermite_normal_form


def dual_inertia(n):
    def entry(i, j):
        if i > j:
            return 0
        return comb(4 - i, j - i) * (-n)**(j - i)
    return Matrix(5, 5, entry)


def relation(p):
    inertia_power = dual_inertia(2 * p)
    inertia_sum = sum((dual_inertia(2 * t) for t in range(p)), 0 * eye(5))
    scaled_frobenius = diag(*(p**(4 - j) for j in range(5)))
    return (p**4 * (inertia_power - eye(5))).row_join(
        p**4 * inertia_sum - scaled_frobenius
    )


def allowed(matrix, n):
    columns = 2 * matrix
    if n is not None:
        columns = columns.row_join(2**n * eye(5))
    inverse = hermite_normal_form(columns).inv()
    result = set()
    for bits in product(range(2), repeat=4):
        y1, y3, w1, w3 = bits
        residual = Matrix([0, y1, 0, y3, 0, 0, w1, 0, w3, 0])
        coordinates = inverse * matrix * residual
        if all(int(entry.q) % 2 for entry in coordinates):
            result.add(bits)
    return result


def nonresidue_bit(a, p):
    assert a % p
    return int(pow(a % p, (p - 1) // 2, p) != 1)


def expected(p, n, bits):
    y1, y3, _, _ = bits
    if p in (5, 17) and (n is None or n >= 3) and y3:
        return False
    if p == 17 and (n is None or n >= 4) and y1:
        return False
    return True


if __name__ == "__main__":
    total = 0
    for p in (3, 5, 7, 17, 43):
        matrix = relation(p)
        counts = []
        for n in (2, 3, 4, 8, None):
            got = allowed(matrix, n)
            wanted = {b for b in product(range(2), repeat=4) if expected(p, n, b)}
            assert got == wanted
            counts.append(len(got))
            total += 16
        print(f"p={p}: allowed at 4, 8, 16, 256, integral = {counts}")
    cols = []
    for a, b in ((1, 2), (3, 1), (1, 3)):
        cols.append([nonresidue_bit(a * b, 5), nonresidue_bit(a, 17),
                     nonresidue_bit(b, 17)])
    basis = (-1, 2, 3, 5, 7, 17, 43)
    expected_rows = [(0, 1, 1, 1, 1, 1, 1), (0, 0, 1, 1, 1, 0, 0)]
    for (p, unit), row in zip(((5, 3), (17, 4)), expected_rows):
        assert tuple(nonresidue_bit(unit if d == p else d, p) for d in basis) == row
    assert -7 % 8 == 129 % 8 == 1
    assert [(nonresidue_bit(d, 5), nonresidue_bit(d, 17)) for d in (-7, 129)] == [(1, 1), (0, 1)]
    assert int(Matrix(cols).det()) % 2 == 1
    assert (96, 119, 215) == (32 * 3, 7 * 17, 5 * 43)
    assert (-(96 + 2 * 119), 2 * 96 + 119, 119 - 96) == (-334, 311, 23)
    print(f"{total} exact parity-membership comparisons, "
          "three independent obstruction rows, and channel scalars verified")
