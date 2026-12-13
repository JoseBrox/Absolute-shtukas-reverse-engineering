#!/usr/bin/env python3
"""Finite exact checks for transfer, defects, and cancellation in FP6–FP7."""

from collections import Counter
from math import gcd, prod

from check_cyclic import cyclotomic, divide_monic, divisors, multiply, valuations


def negative_argument(d):
    if d == 1:
        return [1, 1]
    return [(-1)**i * coefficient for i, coefficient in enumerate(cyclotomic(d))]


def polynomial_product(factors):
    result = [1]
    for factor in factors:
        result = multiply(result, factor)
    return result


def check_reductions():
    for n in (3, 5, 9, 15, 27, 45, 75, 105, 135):
        factors = [[1]]
        for d in divisors(n):
            factors += [multiply(factor, negative_argument(d)) for factor in factors]
        for p in (2, 3, 5, 7, 11, 13, 17):
            reductions = {tuple(coefficient % p for coefficient in factor) for factor in factors}
            assert len(reductions) == len(factors)

    n = 105
    relation = [1] + [0] * (n - 1) + [1]
    q = negative_argument(7)
    r = polynomial_product(map(negative_argument, (3, 5)))
    q_complement, q_remainder = divide_monic(relation, q)
    r_complement, r_remainder = divide_monic(relation, r)
    assert not any(q_remainder) and not any(r_remainder)
    assert gcd(*(a - b for a, b in zip(q_complement, r_complement))) == 1
    _, difference = divide_monic(q_complement, r_complement)
    for d in divisors(3**2 * 5**2 * 7):
        for scalar in range(-d, 2 * d + 1):
            assert all(scalar * coefficient % d == 0 for coefficient in difference) == (scalar % d == 0)

    for n in (105, 315, 525):
        relation = [1] + [0] * (n - 1) + [1]
        complement, remainder = divide_monic(relation, r)
        transfer = multiply(q, complement)
        assert not any(remainder) and len(transfer) == n + 1
        assert transfer[0] == transfer[-1] == 1


def check_shifted_branches():
    for k in range(1, 30):
        n = 4 * k + 1
        first = {sign * i % n for sign in (-1, 1) for i in range(1, k + 1)}
        second = {sign * i % n for sign in (-1, 1) for i in range(k + 1, 2 * k + 1)}
        assert sum(first) % n == sum(second) % n == 0
        numerator = Counter((i + 1) % n for i in first) + Counter(second)
        denominator = Counter((i + 1) % n for i in second) + Counter(first)
        assert sum((numerator - denominator).values()) <= 4
        assert sum((denominator - numerator).values()) <= 4


def primitive_value(x, y, d):
    polynomial = cyclotomic(d)
    degree = len(polynomial) - 1
    return sum(coefficient * (-x)**i * y**(degree - i)
               for i, coefficient in enumerate(polynomial))


def check_cancellation():
    for a in range(1, 16):
        for b in range(1, 16):
            if gcd(a, b) != 1 or a == b:
                continue
            c = a + b
            for x, y, z in ((a, b, -c), (b, -c, a), (-c, a, b)):
                values = {d: abs(primitive_value(x, y, d)) for d in range(1, 23)}
                assert values[1] == abs(z)
                for d, value in values.items():
                    if 4 * min(a, b, abs(a - b)) >= c:
                        degree = len(cyclotomic(d)) - 1
                        assert 4**degree * value >= c**degree
                    for i in range(1, d):
                        for p in valuations(gcd(values[i], value)):
                            ratio, remainder = divmod(d, i)
                            assert remainder == 0 and set(valuations(ratio)) == {p}

                num = prod(values[d] for d in (1, 3, 9, 15, 16))
                den = prod(values[d] for d in (2, 4, 5, 8, 18))
                assert gcd(num, den) <= 2 * prod((2, 3, 4, 5, 8, 9, 15, 16, 18))


if __name__ == "__main__":
    check_reductions()
    print("FP6: distinct reductions, exact scalar divisibility, and averaged numerator")
    check_shifted_branches()
    print("FP7: symmetric factors and bounded endpoint defects")
    check_cancellation()
    print("Cancellation: primitive valuation support and balanced factor bounds")
