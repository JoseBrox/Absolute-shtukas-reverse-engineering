"""Verify finite Bernoulli interpolation against CB53's direct alternating measure."""

from fractions import Fraction
from functools import cache
from math import comb, factorial


def order(value, prime):
    assert value
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


@cache
def bernoulli(n):
    if n == 0:
        return Fraction(1)
    if n > 1 and n % 2:
        return Fraction(0)
    return -sum(comb(n + 1, i) * bernoulli(i) for i in range(n)) / (n + 1)


def residue(rational, modulus):
    return (rational.numerator * pow(rational.denominator, -1, modulus)) % modulus


def interpolate(p, k, r):
    start = k // (p - 1) + 1
    end = start + r - 1
    precision = r + order(factorial(end) // factorial(start - 1), p)
    g = (1 + p) ** (p - 1)
    powers = {j: g**j for j in range(start, end + 1)}
    answer = Fraction(0)
    for j in powers:
        weight = Fraction(1)
        for i in powers:
            if i != j:
                weight *= Fraction(1 - powers[i], powers[j] - powers[i])
        assert order(weight.numerator, p) - order(weight.denominator, p) == order(
            comb(end, j) * comb(j - 1, start - 1), p
        )
        index = j * (p - 1) - k
        anchor = (1 - p ** (index - 1)) * bernoulli(index) / index
        answer += weight * anchor
    return precision, residue(answer, p**precision)


def direct(p, k, precision):
    # F = (1 - 2^{-k}) G from the integral smoothing identity.
    smooth = 2**k - 1
    e = order(smooth, p)
    modulus = p ** (precision + e)
    numerator = sum(
        (-1 if a % 2 else 1) * pow(a, -k - 1, modulus)
        for a in range(1, modulus) if a % p
    )
    f = numerator * pow(2, -1, modulus) % modulus
    assert f % p**e == 0
    target = p**precision
    return (f // p**e * 2**k * pow(smooth // p**e, -1, target)) % target


def main():
    cases = gains = nonunit_smoothing = nonunit_results = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 31, 37):
        for k in (2, 4, 6, 8, 10, 12, 14, 16, 20, 28, 36, 44, 50):
            if k % (p - 1) == 0:
                continue
            for r in range(1, 7):
                start = k // (p - 1) + 1
                e = order(2**k - 1, p)
                expected = r + sum(order(j, p) for j in range(start, start + r))
                if p ** (expected + e) > 40000:
                    continue
                precision, answer = interpolate(p, k, r)
                assert precision == expected
                assert answer == direct(p, k, precision), (p, k, r)
                cases += 1
                gains += precision > r
                nonunit_smoothing += e > 0
                nonunit_results += answer % p == 0
    print(f"{cases} exact value checks; {gains} gain precision; "
          f"{nonunit_smoothing} use nonunit smoothing; "
          f"{nonunit_results} give a nonunit intrinsic value.")


if __name__ == "__main__":
    main()
