"""An exact certificate for (119/215) tensor 540 modulo four."""

from fractions import Fraction


MODULUS = 4
BASIS = (-1, 2, 3, 5, 7, 17, 43)
MU = Fraction(119, 215)
RIGHT = 540

# Zero-based indices, followed by the coefficient. X(i,j) is the sum of
# both orders of the pair. M(i) is E_i tensor E_0.
X_TERMS = ((1, 4, 2), (2, 4, 2), (2, 6, 2), (4, 6, 1))
M_TERMS = ()

# The argument a and the coefficient of a tensor (1-a), in that order.
STEINBERG_TERMS = (
    (Fraction(25, 43), 2),
    (Fraction(28, 43), 1),
    (Fraction(36, 43), 1),
    (Fraction(17, 20), -1),
)


def unit_vector(value):
    value = Fraction(value)
    if not value:
        raise ValueError("zero is not an S-unit")
    coordinates = [int(value < 0)]
    numerator, denominator = abs(value.numerator), value.denominator
    for prime in BASIS[1:]:
        exponent = 0
        while numerator % prime == 0:
            numerator //= prime
            exponent += 1
        while denominator % prime == 0:
            denominator //= prime
            exponent -= 1
        coordinates.append(exponent)
    if numerator != 1 or denominator != 1:
        raise ValueError(f"not an S-unit in BASIS: {value}")
    return tuple(coordinates)


def verify():
    size = len(BASIS)
    result = [[0] * size for _ in BASIS]
    for i, j, coefficient in X_TERMS:
        result[i][j] += coefficient
        result[j][i] += coefficient
    for i, coefficient in M_TERMS:
        result[i][0] += coefficient
    for a, coefficient in STEINBERG_TERMS:
        left, right = unit_vector(a), unit_vector(1 - a)
        for i, x in enumerate(left):
            for j, y in enumerate(right):
                result[i][j] += coefficient * x * y

    left, right = unit_vector(MU), unit_vector(RIGHT)
    actual = tuple(tuple(value % MODULUS for value in row) for row in result)
    expected = tuple(tuple(x * y % MODULUS for y in right) for x in left)
    if actual != expected:
        raise AssertionError((actual, expected))
    return actual


if __name__ == "__main__":
    verify()
    print("Matched all 49 ordered tensor coordinates modulo 4.")
