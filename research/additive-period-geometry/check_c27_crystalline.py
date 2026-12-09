"""Finite exact checks for the original-chart boundary obstruction at 2."""
from math import factorial
from random import Random


def v2(value):
    return (value & -value).bit_length() - 1


def divided_exponent(order):
    return order + v2(factorial(order))


def denominator(weight):
    order = weight // 24
    return (1 << order) * factorial(order)


def multiply_coefficient(i, j):
    numerator = denominator(i + j)
    divisor = denominator(i) * denominator(j)
    quotient, remainder = divmod(numerator, divisor)
    assert remainder == 0
    return quotient


def test_prisms():
    # A finite truncation discards every product with weight exceeding its top.
    products = 0
    for i in range(193):
        frobenius = denominator(2*i) // denominator(i)
        square = multiply_coefficient(i, i)
        assert frobenius % 2 == square % 2
        for j in range(193):
            coefficient = multiply_coefficient(i, j)
            lhs = coefficient * denominator(2*(i+j)) // denominator(i+j)
            rhs = (denominator(2*i) // denominator(i)) * (denominator(2*j) // denominator(j))
            assert lhs == rhs * multiply_coefficient(2*i, 2*j)
            products += 1
    for a in range(1, 257):
        assert divided_exponent(a) - v2(denominator(12*a)) == a
        assert v2(factorial(a)) == a - a.bit_count()
    for precision in range(1, 257):
        bound = max(a for a in range(precision + 1) if divided_exponent(a) <= precision)
        best = max(min(precision, divided_exponent(a)) - v2(denominator(12*a))
                   for a in range(precision + 2))
        assert best == bound and bound >= (precision+1)//2
    return products


def test_divided_power_scalars():
    # Compute delta on one homogeneous integral basis element via (phi-x^2)/2.
    # This independent target calculation only uses the torsion-free finite prism.
    def delta(coefficient, weight):
        frobenius = coefficient * denominator(2*weight) // denominator(weight)
        square = coefficient**2 * multiply_coefficient(weight, weight)
        result, remainder = divmod(frobenius - square, 2)
        assert remainder == 0
        return result

    for width in range(10):
        order = 2**width - 1
        top_weight = 12 * (2*order + 1)
        product, product_weight = 1, 12  # The X^12 factor.
        derivative, weight = 1, 24       # Y = X^24/2 = e_24.
        odd_scalar, source_scalar = 1, 1
        # The source partial product initially represents X^12 = 2 alpha.
        source_v2, source_degree = 1, 1
        error_exponent = 1
        for index in range(width):
            power = 2**index
            assert derivative == odd_scalar * factorial(power) // 2**(power-1)
            assert derivative % 2 and source_scalar % 2
            # delta^index(Y) differs from its explicit alpha-monomial by
            # 2^(index+1)-torsion. The prefix supplies the full annihilator.
            assert source_v2 >= error_exponent
            source_v2 += 1
            source_degree += 2*power
            error_exponent += 1
            product *= derivative * multiply_coefficient(product_weight, weight)
            product_weight += weight
            derivative = delta(derivative, weight)
            weight *= 2
            odd_scalar *= 2**(2*power-1) - odd_scalar
            # Source identity for delta(2c alpha^r), where r=2*power.
            source_scalar *= 2**(2*power-1) - source_scalar
        assert product_weight == top_weight and product % 2
        assert source_degree == 2*order+1
        assert source_v2 + v2(factorial(source_degree)) == 2**(width+1)-1

    for n in range(1, 513):
        # The smallest width giving source vanish mod 2^n, for a target
        # scalar of valuation zero in the primitive top basis.
        width = n.bit_length() - 1
        assert 2**width - 1 < n <= 2**(width+1) - 1
        degree = 2**(width+1) - 1
        assert width + 1 + v2(factorial(degree)) >= n
    return 512


def truncated_product(a, b, degree):
    product = 0
    while b:
        if b & 1:
            product ^= a
        a <<= 1
        b >>= 1
    return product & ((1 << degree)-1)


def binary_rank(columns):
    pivots = {}
    for value in columns:
        while value:
            pivot = value.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def test_eval_ideal():
    rng = Random(87)
    count = 0
    for degree in (8, 24, 31):
        for d in (2, 4, 8, 16, 32, 64):
            for _ in range(32):
                u = ((1 | (rng.getrandbits(degree) << 1)) << d) & ((1 << degree)-1)
                powers = [1]
                for _ in range(degree-1):
                    powers.append(truncated_product(powers[-1], u, degree))
                # Formula (3), evaluated on the coefficient functionals ell.
                values = [sum(((power >> i) & 1) << (degree-1-a)
                              for a, power in enumerate(powers)) for i in range(degree)]
                length = (degree+d-1)//d
                assert binary_rank(values) == length
                assert all(not (v & ((1 << (degree-length))-1)) for v in values)
                count += 1
    return count


if __name__ == "__main__":
    print(f"{test_prisms()} lattice products and Frobenius checks; 256 precision bounds")
    print(f"{test_eval_ideal()} independent graded image calculations")
    print(f"{test_divided_power_scalars()} independent finite vanishings and 10 primitive ordered delta products")
