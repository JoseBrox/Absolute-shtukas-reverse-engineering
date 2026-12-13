#!/usr/bin/env python3
"""Exact finite checks for FP1–FP5. Python 3.9 or later, standard library only."""

from fractions import Fraction
from functools import cache
from math import gcd, prod


def valuations(integer):
    value = abs(integer)
    factors = {}
    p = 2
    while p * p <= value:
        while value % p == 0:
            factors[p] = factors.get(p, 0) + 1
            value //= p
        p += 1
    if value > 1:
        factors[value] = 1
    return factors


def normalizer(a, b, sector, rank):
    values = valuations(b)
    for p, exponent in valuations(a).items():
        values[p] = values.get(p, 0) - exponent

    @cache
    def at(j):
        return prod((Fraction(p) ** (j * sector * value // rank)
                     for p, value in values.items()), start=Fraction(1))

    return at


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def divide_monic(polynomial, divisor):
    remainder = list(polynomial)
    quotient = [0] * max(0, len(polynomial) - len(divisor) + 1)
    for k in reversed(range(len(quotient))):
        coefficient = remainder[k + len(divisor) - 1]
        quotient[k] = coefficient
        for j, value in enumerate(divisor):
            remainder[k + j] -= coefficient * value
    return quotient, remainder[:len(divisor) - 1]


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@cache
def cyclotomic(n):
    coefficients = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n)[:-1]:
        coefficients, remainder = divide_monic(coefficients, cyclotomic(d))
        assert not any(remainder)
    return tuple(coefficients)


def determinant(columns):
    matrix = [list(map(Fraction, row)) for row in zip(*columns)]
    result = 1
    for k in range(len(matrix)):
        pivot = next((i for i in range(k, len(matrix)) if matrix[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
            result = -result
        row = matrix[k]
        result *= row[k]
        for below in matrix[k + 1:]:
            if below[k]:
                scale = below[k] / row[k]
                for j in range(k + 1, len(matrix)):
                    below[j] -= scale * row[j]
    return result


def rank_mod(columns, p):
    pivots = {}
    for column in columns:
        row = [int(value) % p for value in column]
        for k in range(len(row)):
            value = row[k]
            if not value:
                continue
            if k not in pivots:
                inverse = pow(value, -1, p)
                pivots[k] = [entry * inverse % p for entry in row]
                break
            row = [(x - value * y) % p for x, y in zip(row, pivots[k])]
    return len(pivots)


def check_chain(a, b, n):
    c = a + b
    primes = valuations(a * b)
    d = normalizer(a, b, 1, n)
    da = normalizer(a, 1, 1, n)
    modulus = cyclotomic(n)
    degree = len(modulus) - 1
    powers = []
    for j in range(n):
        _, residue = divide_monic([0] * j + [1], modulus)
        powers.append(residue + [0] * (degree - len(residue)))

    for i in range(n):
        for j in range(n):
            carry = d(i + j) / (d(i) * d(j))
            assert carry.denominator == 1 and prod(primes) % carry == 0
    trace_product = prod(n * d(n) / (d(j) * d(n - j)) for j in range(n))
    assert trace_product == n**n * prod(p ** (n - gcd(n, count)) for p, count in primes.items())

    def columns(indices, left, right, left_phase=0, right_phase=0):
        phases = [[0]]
        for index in indices:
            phases.append([])
            for k in reversed(range(1, len(phases))):
                phases[k] += [index + phase for phase in phases[k - 1]]
        result = []
        for source in range(n):
            for q_power in range(degree):
                column = [0] * (n * degree)
                for shift, terms in enumerate(phases):
                    target = (source + shift) % n
                    scale = left[target] * right[source] * d(source + shift) / d(source)
                    offset = q_power + left_phase * target + right_phase * source
                    for term in terms:
                        for k, value in enumerate(powers[(term + offset) % n]):
                            column[target * degree + k] += scale * value
                assert all(Fraction(value).denominator == 1 for value in column)
                result.append(column)
        return result

    ones = [1] * n
    for k in range(n + 1):
        multipliers = [da(j) / da(j - k) for j in range(n)]
        assert prod(multipliers) == Fraction(1, a**k)
        inverse = [1 / value for value in multipliers]
        quotient = columns(range(k), inverse, ones, left_phase=-k)
        assert abs(determinant(quotient)) == c ** (k * degree)
        for p in valuations(c):
            assert rank_mod(quotient, p) == (n - k) * degree
        # Complementary product gives c times the asserted basis; integrality kills the quotient.
        columns(range(k, n), ones, [a * value for value in multipliers], right_phase=k)
        for i in range(1, k + 1):
            # Coordinates of U^i L in the asserted basis are integral.
            columns(range(i, k), inverse, ones, left_phase=-k, right_phase=i)


def check_distortion():
    norms = {1: 2, 5: 5, 7: 7, 35: 17, 3: 3, 15: 7, 21: 9, 105: 35}
    assert {d: sum(map(abs, cyclotomic(d))) for d in norms} == norms
    for m in (1, 2):
        n = 35 * 3**m
        factors = [[1, 1]] + [[(-1)**j * value for j, value in enumerate(cyclotomic(d))]
                              for d in divisors(n)[1:]]
        polynomial = [1]
        sums = {0}
        for factor in factors:
            polynomial = multiply(polynomial, factor)
            sums |= {total + len(factor) - 1 for total in sums}
        assert polynomial == [1] + [0] * (n - 1) + [1]
        assert sums == set(range(n + 1))
        assert prod(sum(map(abs, factor)) for factor in factors) == 1190 * 6615**m <= n**9

    for m in range(1, 5):
        n = 3**m
        reversal = [sum((k // 3**j % 3) * 3**(m - 1 - j) for j in range(m))
                    for k in range(n)]
        assert sorted(reversal) == list(range(n))
        for k in range(n + 1):
            for start, stop in ((0, k), (k, n)):
                position, cosets = start, 0
                while position < stop:
                    size = max(3**j for j in range(m + 1)
                               if position % 3**j == 0 and position + 3**j <= stop)
                    coset = reversal[position:position + size]
                    assert len({index % (n // size) for index in coset}) == 1
                    cosets += 1
                    position += size
                assert cosets <= 2 * m + 1


def check_contact(a, b, n, m, rank):
    x = Fraction(-b, a)
    modulus = abs(a**n - (-b)**n)
    d = normalizer(a, b, n, rank)
    da = normalizer(a, 1, n, rank)
    source = normalizer(a, b, n * m, rank)
    assert all(source(j) == d(m * j) for j in range(rank))
    evaluations = [pow(d(j).numerator, -1, modulus) * d(j).denominator % modulus
                   for j in range(rank)]

    def ideal_columns(polynomial):
        power = len(polynomial) - 1
        columns = []
        for j in range(rank):
            column = [0] * rank
            multiplier = da(j) / da(j + power)
            for shift, coefficient in enumerate(polynomial):
                wraps, index = divmod(j + shift, rank)
                sign = -1 if x < 0 and n * wraps % 2 else 1
                column[index] += coefficient * multiplier * d(j + shift) / d(j) * sign
            assert all(value == int(value) for value in column)
            columns.append(column)
        return columns

    def evaluate(column):
        return sum(int(value) * image for value, image in zip(column, evaluations)) % modulus

    old_leg = ideal_columns([1, -1])
    assert abs(determinant(old_leg)) == modulus
    assert not any(map(evaluate, old_leg))
    residual = ideal_columns([1] * m)
    g = gcd(m, rank)
    short_c = a ** (n * m // g) - (-b) ** (n * m // g)
    assert abs(determinant(residual)) * modulus == abs(short_c) ** g
    assert gcd(modulus, *map(evaluate, residual)) == gcd(modulus, m)
    for order in divisors(m)[1:]:
        prime_factors = valuations(order)
        contact = next(iter(prime_factors)) if len(prime_factors) == 1 else 1
        polynomial = cyclotomic(order)
        assert sum(polynomial) == contact
        assert gcd(modulus, *map(evaluate, ideal_columns(polynomial))) == gcd(modulus, contact)


def check_obstruction():
    for s in range(1, 31):
        m = 1
        while 3**m < 4**s:
            m += 1
        c = 2**s
        assert c*c <= 3**m < 3*c*c
        assert 0 < 4 * 3**m - c*c < 4 * 3**m
        assert [x for x in range(3) if (x*x - c*x + 3**m) % 3 == 0] == sorted([0, c % 3])
        n = 105
        for j in range(n):
            for k in range(n + 1):
                value = ((k - j) * m // n) + (j * m // n)
                assert k * m - 2*n < n * value <= k * m


def check_dual(a, b, n):
    c, k = a + b, n - 2
    d = normalizer(a, b, 1, n)
    da = normalizer(a, 1, 1, n)
    q = [((-1)**(j // 3) if j % 3 != 2 else 0) for j in range(k + 1)]
    assert multiply(q, [1, -1, 1]) == [1] + [0] * (n - 1) + [1]
    s = Fraction(b, a)
    rad_ab = prod(valuations(a * b))
    j = n - 1
    # Raise the weighted row estimates to the Nth power to stay in Q.
    h = da(j) / da(j - k)
    weight_to_n = (h / d(j))**n * s**j
    assert weight_to_n >= Fraction(rad_ab, a)**n / s
    for shift, coefficient in enumerate(q):
        bound_to_n = abs(coefficient)**n * s**shift / weight_to_n
        assert bound_to_n <= Fraction(max(a, b), rad_ab)**n
    assert max(1, s)**2 <= Fraction(c, a)**2
    for parameter in range(25):
        assert Fraction(2, 6 * parameter + 9) <= Fraction(1, 2 * (parameter + 2))


if __name__ == "__main__":
    for a, b, rank in ((1, 1, 3), (4, 5, 3), (9, 16, 5), (8, 1, 9)):
        check_chain(a, b, rank)
    print("FP1: exact lattice inclusions, quotient orders and ranks, and trace determinants")
    check_distortion()
    print("FP2: ternary cosets, cyclotomic norms, and all rational factor degrees")
    for example in ((1, 2, 1, 3, 3), (4, 5, 1, 9, 3), (7, -9, 2, 6, 9),
                    (-9, 2, 3, 10, 5), (1, 1, 1, 2, 3), (-1, -1, 1, 6, 3)):
        check_contact(*example)
    print("FP3: exact signed residual determinants, contacts, and primitive factors")
    check_obstruction()
    print("FP4: integral quadratic discriminant, splitting, and line-degree inputs")
    for example in ((1, 1, 3), (4, 5, 9), (16, 27, 15), (25, 8, 21)):
        check_dual(*example)
    print("FP5: exact trinomial complement, weighted dual row, and parameter comparison")
