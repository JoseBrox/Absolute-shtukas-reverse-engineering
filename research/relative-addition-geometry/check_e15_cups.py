"""Exact witnesses for the translated global cup products on E_(96/215).

Run next to the CP-E14 example_point.py (standard library only).
"""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import permutations
from math import comb, prod

import example_point as ex


MARK = Fraction(2127096823966848556207895865601, 2127096823462554944807040595200)
STAMPS = (19, 23, 79)
WEIGHTS = (15 * 4**4, -6 * 8**4, 12**4)
K = 12**4 * (5**2 - 1)


def normalized_units(precision):
    modulus = 2**precision
    values = []
    for label in ex.ROOTS:
        value = 1
        valuation = 0
        for m, weight in enumerate(WEIGHTS, start=1):
            x_m = ex.mul_x(MARK**2, m)
            factor = ex.psi5(ex.add_torsion_x(x_m, label))
            order = ex.val(factor, 2)
            valuation -= weight * order
            unit = factor / Fraction(2)**order
            value *= pow(ex.mod(unit, modulus), -weight, modulus)
            value %= modulus
        # On the normalized 1+4 unit, v2(log(u)) equals v2(u-1).
        near_one = value if value % 4 == 1 else -value
        residue = (near_one - 1) % modulus
        assert residue != 0
        values.append((valuation, value % (2**64), ex.val(residue, 2) - 2))
    return values


def six_det(matrix):
    entries = []
    for perm in permutations(range(3)):
        inversions = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
        entries.append((-1)**inversions * matrix[0][perm[0]] * matrix[1][perm[1]] * matrix[2][perm[2]])
    return sum(entries)


def check_difference():
    for seed in range(17):
        a = [[seed*(j+1) + i*i-j for j in range(3)] for i in range(3)]
        d = [[(seed+i+1) if i == j else 0 for j in range(3)] for i in range(3)]
        dets = [six_det([[a[i][j]+t*d[i][j] for j in range(3)] for i in range(3)]) for t in range(4)]
        assert sum((-1)**(3-t)*comb(3,t)*dets[t] for t in range(4)) == 6*six_det(d)


def frobenius_saturation_orders(prime, q, traces):
    orders = []
    for t in traces:
        factors = (1-q, 1-q*t+q**3, 1-q*q, 1-q*(t*t-2*q)+q**4,
                   1-q*(t**3-3*q*t)+q**5, 1-q*q*t+q**5)
        orders.append(ex.val(abs(prod(factors)), prime))
    return orders


def main():
    with redirect_stdout(StringIO()):
        stamped = ex.run()
    assert stamped == [[K if i==j else 0 for j in range(3)] for i in range(3)]
    aux_orders = [ex.val(K,2) + ex.val(r+1,2)-2 for r in STAMPS]
    assert aux_orders == [11,12,13] and sum(aux_orders)==36
    expected = [(0,6826331135186829313,48), (0,4426581036868042753,43),
                (0,18357797981068984321,48)]
    for precision in (64,128,192):
        assert normalized_units(precision) == expected
    assert all(ex.val((1-3**2)*(1-3*(t*t-6)+3**4), 2) == 5 for t in (0, 4, -4))
    assert frobenius_saturation_orders(2, 3, (0, 4, -4)) == [12, 19, 15]
    assert frobenius_saturation_orders(3, 5, (2, -2, 6, -6)) == [1, 1, 4, 5]
    check_difference()
    print('Stamp invariant orders:', aux_orders, 'determinant valuation:', sum(aux_orders))
    print('Dyadic normalized cup orders:', [row[2] for row in expected], 'saturation valuation:', min(row[2] for row in expected))
    print('3 residue precisions and 17 cubic finite-difference tests passed.')


if __name__ == '__main__':
    main()
