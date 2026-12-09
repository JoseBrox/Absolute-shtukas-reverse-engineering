"""Exact RA104 translated top Kummer valuations on the RA107 rational abscissa."""
from fractions import Fraction
from math import gcd, prod


PARAMETER = Fraction(96, 215)
ROOTS = (Fraction(0), Fraction(1), PARAMETER)
B = Fraction(2127096823966848556207895865601, 2127096823462554944807040595200)
# Combining m and -m in the fifth difference of the fourth moments.
WEIGHTS = (15 * 4**4, -6 * 8**4, 12**4)


def valuation(value, prime):
    value = Fraction(value)
    if not value:
        raise ValueError('zero has infinite valuation')
    order = 0
    for part, sign in ((abs(value.numerator), 1), (value.denominator, -1)):
        while part % prime == 0:
            part //= prime
            order += sign
    return order


def ordinate_squared(x):
    return prod(x - root for root in ROOTS)


def psi_three(x):
    return 3*x**4 - 4*(1+PARAMETER)*x**3 + 6*PARAMETER*x**2 - PARAMETER**2


def four_factor(x):
    a, b = -(1 + PARAMETER), PARAMETER
    return 2*x**6 + 4*a*x**5 + 10*b*x**4 - 10*b**2*x**2 - 4*a*b**2*x - 2*b**3


def psi_five(x):
    return 16*ordinate_squared(x)**2*four_factor(x) - psi_three(x)**3


def multiples(x):
    # The tangent-and-chord formula for doubling and division formula for tripling.
    tangent_numerator = 3*x*x - 2*(1+PARAMETER)*x + PARAMETER
    return (x,
            tangent_numerator**2/(4*ordinate_squared(x)) + 1+PARAMETER - 2*x,
            x - 4*ordinate_squared(x)*four_factor(x)/psi_three(x)**2)


def ratios():
    rows = []
    for root in ROOTS:
        derivative = prod(root - other for other in ROOTS if other != root)
        translated = (root + derivative/(x-root) for x in multiples(B**2))
        rows.append(tuple(psi_five(root)/psi_five(x) for x in translated))
    return rows


def valuation_vector(rows, prime):
    return tuple(sum(weight*valuation(value,prime) for weight,value in zip(WEIGHTS,row))
                 for row in rows)


def principal_unit_orders(rows, prime):
    modulus = prime**64
    orders = []
    for row in rows:
        residue = 1
        for weight, value in zip(WEIGHTS, row):
            assert valuation(value, prime) == 0
            reduced = value.numerator * pow(value.denominator, -1, modulus) % modulus
            residue = residue * pow(reduced, weight, modulus) % modulus
        # All values here are nontrivial at precision 64. v(U-1) is exact.
        assert residue != 1
        orders.append(valuation(residue - 1, prime))
    return tuple(orders)


def trace_at(prime):
    parameter = PARAMETER.numerator * pow(PARAMETER.denominator, -1, prime) % prime
    squares = {y*y % prime for y in range(1, prime)}
    values = (x*(x-1)*(x-parameter) % prime for x in range(prime))
    return -sum(0 if v == 0 else (1 if v in squares else -1) for v in values)


def local_test_integer(prime):
    trace = trace_at(prime)
    power_two_sum = trace**2 - 2*prime
    power_four_sum = power_two_sum**2 - 2*prime**2

    def characteristic(value):
        pair_four = value**2 - prime*power_four_sum*value + prime**6
        pair_two = value**2 - prime**2*power_two_sum*value + prime**6
        return (value-prime**3)*pair_four*pair_two

    scaled_value, remainder = divmod(characteristic(prime), prime**5)
    assert remainder == 0
    return abs(prime*characteristic(1)*scaled_value)


def character_row(rows, prime, order, root):
    assert pow(root, order, prime) == 1 and root != 1
    character_logs = {pow(root, i, prime):i for i in range(order)}
    output = []
    for row in rows:
        value = 1
        for power, ratio in zip((5,-32,27), row):
            residue = ratio.numerator * pow(ratio.denominator, -1, prime) % prime
            assert residue
            value = value * pow(residue, power, prime) % prime
        output.append(character_logs[pow(value, (prime-1)//order, prime)])
    return tuple(output)


def determinant_three(rows):
    (a,b,c),(d,e,f),(g,h,i) = rows
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def incidence_rows(smoothing):
    # The prime-to-s part of E[6s] is (Z/6)^2; use Z=(1,0) on its s-part.
    directions = ((1,0),(0,1),(1,1))
    torsion_labels = [(3*a,3*b) for a,b in directions]
    for i, direction in enumerate(directions):
        for mark, expected_weight in ((torsion_labels[i], -32), (direction, -27)):
            orders = []
            for label in torsion_labels:
                value = 0
                for m, weight in enumerate((5,-32,27), 1):
                    if all((t + m*v)%6 == 0 for t,v in zip(label,mark)):
                        # mZ is nonzero s-torsion, so the smoothing divisor has order -1.
                        assert m%smoothing != 0
                        value -= weight
                orders.append(value)
            assert orders == [expected_weight*int(j == i) for j in range(3)]


if __name__ == '__main__':
    assert sum(WEIGHTS) == 0
    rows = ratios()
    auxiliary = {19:(497664,0,0), 23:(0,497664,0), 79:(0,0,497664),
                 31:(-589824,0,0), 11:(0,294912,0), 37:(0,0,24576)}
    original = {2:(50,45,50), 3:(7,6,7), 5:(10,10,9), 7:(5,6,6),
                17:(4,5,5), 43:(7,7,6)}
    for prime, expected in auxiliary.items():
        assert valuation_vector(rows, prime) == expected
    for prime, expected in original.items():
        assert valuation_vector(rows, prime) == (0,0,0)
        assert principal_unit_orders(rows, prime) == expected
    print('Verified two disjoint full-rank good-prime valuation triples.')
    print('Verified the three exact principal-unit orders at each of the six original primes.')
    finite_places = ((19,31,337), (13,199), (83,89,241))
    expected_gcd = (2**27*3**9, 2**19*3**7, 2**25*3**6)
    for i, places in enumerate(finite_places):
        common = 0
        for prime in places:
            vector = valuation_vector(rows, prime)
            assert all(value == 0 for j,value in enumerate(vector) if i != j)
            witness = abs(vector[i])
            assert witness > 0
            assert witness == 2**valuation(witness,2) * 3**valuation(witness,3)
            common = gcd(common, local_test_integer(prime))
        assert common == expected_gcd[i]
    print('Verified the three integral Frobenius gcds for all primes at least five.')
    assert tuple(q//768 for q in WEIGHTS) == (5,-32,27)
    assert all(q%768 == 0 for q in WEIGHTS)
    certificates = {
        2: ((29,28,(1,1,1)), (41,40,(0,1,1)), (73,72,(0,0,1))),
        3: ((61,47,(1,2,0)), (67,37,(0,2,1)), (103,56,(2,1,2)))
    }
    for ell, probes in certificates.items():
        matrix = []
        for prime, root, expected in probes:
            assert ell != 2 or prime%4 == 1
            observed = character_row(rows, prime, ell, root)
            assert observed == expected
            matrix.append(observed)
        assert determinant_three(matrix)%ell != 0
    print('Verified the global unit-lattice Smith factors 768, 768, 768.')
    for smoothing in (5,7,11,25,35):
        incidence_rows(smoothing)
    assert -11*(-32) + 13*(-27) == 1
    print('Verified the two geometric valuation rows and their integral retraction.')
