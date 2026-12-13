"""Check IR2c's tensor certificate and finite cochain identities."""

from fractions import Fraction
from itertools import product


BASIS = (-1, 2, 3, 5, 7, 17, 43, "u", "z")
SIZE = len(BASIS)
E = tuple(tuple(int(i == j) for j in range(SIZE)) for i in range(SIZE))
X_TERMS = (
    (2, 1, 6), (3, 1, 6), (4, 1, 6), (4, 2, 4), (4, 3, 6),
    (5, 1, 2), (5, 3, 6), (7, 1, 1), (7, 2, 5), (7, 4, 7),
    (7, 5, 7), (8, 0, 7),
)
M_TERMS = ((2, 4), (7, 4), (8, 1))
# Coefficients of S, I, J for each argument a.
STEINBERG_TERMS = (
    ("u", (5, 4, 0)), ("r", (1, 0, 4)),
    (Fraction(1, 2), (2, 0, 0)), (Fraction(1, 3), (6, 4, 0)),
    (Fraction(1, 5), (6, 0, 0)), (Fraction(2, 5), (2, 0, 0)),
    (Fraction(1, 7), (4, 0, 0)), (Fraction(2, 7), (2, 0, 0)),
    (Fraction(3, 7), (2, 0, 0)), (Fraction(2, 17), (2, 0, 0)),
    (Fraction(5, 17), (6, 0, 0)), (Fraction(3, 43), (2, 0, 0)),
    (Fraction(8, 43), (2, 0, 0)),
)


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def scale(scalar, vector):
    return tuple(scalar * entry for entry in vector)


def rational_vector(value):
    """Factor a rational S-unit and replace 43 by 96/(5u^2)."""
    value = Fraction(value)
    exponents = [int(value < 0)] + [0] * (SIZE - 1)
    remainder = abs(value)
    assert remainder
    for i, prime in enumerate(BASIS[1:7], 1):
        while remainder.numerator % prime == 0:
            exponents[i] += 1
            remainder /= prime
        while remainder.denominator % prime == 0:
            exponents[i] -= 1
            remainder *= prime
    assert remainder == 1, value
    rel_43 = (0, 5, 1, -1, 0, 0, -1, -2, 0)
    return add(exponents, scale(exponents[6], rel_43))


def add_tensor(matrix, coefficient, left, right):
    for i, first in enumerate(left):
        for j, second in enumerate(right):
            matrix[i][j] += coefficient * first * second


def check_tensor():
    relation = [[0] * SIZE for _ in BASIS]
    for i, j, coefficient in X_TERMS:
        add_tensor(relation, coefficient, E[i], E[j])
        add_tensor(relation, coefficient, E[j], E[i])
    for i, coefficient in M_TERMS:
        add_tensor(relation, coefficient, E[i], add(E[0], scale(4, E[1])))

    mu = rational_vector(Fraction(119, 215))
    assert mu == (0, -5, -1, 0, 1, 1, 0, 2, 0)
    minus_one, two = E[:2]
    u, z = E[7:]
    for argument, (s, i, j) in STEINBERG_TERMS:
        if argument == "u":
            a, b = u, add(mu, scale(-1, z))
        elif argument == "r":
            a, b = add(minus_one, u), z
        else:
            a, b = rational_vector(argument), rational_vector(1 - argument)
        add_tensor(relation, s, a, b)
        add_tensor(relation, i, scale(-1, a), add(minus_one, b, scale(-1, a)))
        add_tensor(relation, j, scale(-1, b), add(minus_one, a, scale(-1, b)))

    target = [[0] * SIZE for _ in BASIS]
    nu = add(scale(6, two), scale(4, E[3]), scale(-1, u))
    add_tensor(target, 1, add(mu, scale(4, z)), nu)
    add_tensor(target, 4, u, rational_vector(42))
    add_tensor(target, 4, z, add(two, z))
    assert all((actual - expected) % 8 == 0 for row, other in zip(relation, target)
               for actual, expected in zip(row, other))
    term_count = len(X_TERMS) + len(M_TERMS) + sum(
        int(coefficient != 0) for _, weights in STEINBERG_TERMS for coefficient in weights
    )
    assert term_count == 31
    print(f"Tensor: {term_count} terms, {SIZE**2} matching coefficients modulo 8")


def check_group_identities():
    units8 = tuple(range(1, 8, 2))
    assert all(unit**2 % 8 == 1 for unit in units8)

    # This coefficient multiplies the arbitrary value kappa_{i,16}(g).
    for g, h in product(range(1, 32, 2), repeat=2):
        chi_two = int(h % 8 in (3, 5))
        lhs = 2 * pow(g, -1, 32) * (1 - pow(h, -1, 32))
        rhs = -4 * g * ((h - 1) // 2 + 4 * chi_two)
        assert (lhs - rhs) % 32 == 0, (g, h)

    # Compare the label after h then g with the label using the Kummer law.
    for g, h, phase_g, phase_h, j in product(units8, units8, range(8), range(8), range(8)):
        nested_label = g * ((h * j + phase_h) % 8) + phase_g
        assert (nested_label - (g * h * j + phase_g + g * phase_h)) % 8 == 0

    # Weight a single t_k(g) by the unique j mapping to k. Linearity then
    # gives the relabelling formula for any t(g), including its sum kappa_b(g).
    for h, phase, k in product(units8, range(8), range(8)):
        permutation = [(h * j + phase) % 8 for j in range(8)]
        assert sorted(permutation) == list(range(8))
        weight = permutation.index(k)
        assert (h * weight - (k - phase)) % 8 == 0
    print("Cochains: 4 odd squares, 256 M congruences, 8192 label compositions, 256 weighted relabellings")


if __name__ == "__main__":
    check_tensor()
    check_group_identities()
