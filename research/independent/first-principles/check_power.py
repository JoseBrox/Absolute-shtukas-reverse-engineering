#!/usr/bin/env python3
"""Exact finite checks for the power-ray identities in FP14–FP19."""

from fractions import Fraction
from math import gcd, isqrt, lcm

from check_cyclic import cyclotomic, divide_monic, multiply, normalizer, valuations


PAIRS = [(u, v) for u in range(1, 8) for v in range(-7, 8)
         if v and u != abs(v) and gcd(u, v) == 1]
PRIMES = [p for p in range(2, 98) if all(p % d for d in range(2, isqrt(p) + 1))]


def valuation(value, prime):
    assert value
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def order(value, modulus):
    power = value
    exponent = 1
    while power != 1:
        power = power * value % modulus
        exponent += 1
        assert exponent <= modulus
    return exponent


def homogeneous_cyclotomic(degree, left, right):
    poly = cyclotomic(degree)
    top = len(poly) - 1
    return sum(coefficient * left**i * right**(top - i)
               for i, coefficient in enumerate(poly))


def graph_bases():
    rank = 15
    products = images = 0
    for u, v in PAIRS:
        x = Fraction(v, u)
        sign = 1 if x > 0 else -1
        D = normalizer(u, v, 1, rank)
        for n in range(1, 4):
            size = n * rank
            for j in range(size):
                for k in range(size):
                    carry = D(j + k) / (D(j) * D(k))
                    assert carry.denominator == 1
                    assert all(exponent == 1 for exponent in valuations(carry.numerator).values())
                    wrap, index = divmod(j + k, size)
                    coefficient = x**(n * wrap) * D(index) / (D(j) * D(k))
                    assert coefficient == sign**(n * wrap) * carry
                    products += 1
            for m in range(1, 4):
                for j in range(m * size):
                    wrap, index = divmod(j, size)
                    assert x**(n * wrap) * D(index) / D(j) == sign**(n * wrap)
                    images += 1
    print(f'FP14 basis: {products} graded products, {images} power images')


def split_and_factor():
    sector_tests = radical_tests = 0
    for u, v in PAIRS:
        c1 = u + v
        d_u = 1
        for p, exponent in valuations(u).items():
            d_u *= p**((exponent + 14) // 15)
        d_v = 1
        for p, exponent in valuations(v).items():
            d_v *= p**((exponent + 14) // 15)
        factors = 1
        index = 1
        for m in range(1, 15):
            c_m = u**m - (-v)**m
            factors *= abs(homogeneous_cyclotomic(m, u, -v))
            index = lcm(index, abs(c_m))
            assert factors == index and gcd(index, d_u * d_v) == 1
            # This tests the CRT congruences for kappa=L_M.
            step = index * d_v
            t = step * (-index * pow(step, -1, d_u) % d_u) if d_u > 1 else 0
            assert t % index == t % d_v == (t + index) % d_u == 0
            sector_tests += 1
        for p in PRIMES:
            c_p = u**p - (-v)**p
            assert gcd(c1, c_p // c1) == gcd(c1, p)
            radical_tests += 1
    print(f'FP15–17: {sector_tests} CRT and cyclotomic index checks, {radical_tests} base radical contacts')


def bounded_contacts_and_excess():
    counts = lte = 0
    for u, v in PAIRS:
        sectors = [u**j - (-v)**j for j in range(1, 15)]
        index = 1
        for m, c_m in enumerate(sectors, 1):
            index = lcm(index, abs(c_m))
            direct = 1
            for n in range(1, m + 1):
                for step in range(1, m // n + 1):
                    direct *= gcd(sectors[n - 1], step)
            counted = 1
            for p in PRIMES:
                if p > m or u * v % p == 0:
                    continue
                q = p
                while q <= m:
                    f = order(-v * pow(u, -1, q) % q, q)
                    y = m // (q * f)
                    counted *= p**sum(y // r for r in range(1, y + 1))
                    q *= p
            assert counted == direct
            counts += 1
            for p in PRIMES:
                if u * v % p == 0:
                    expected = 0
                elif p == 2:
                    expected = valuation(u + v, 2)
                    if m >= 2:
                        expected = max(expected, valuation(u*u - v*v, 2) + m.bit_length() - 2)
                else:
                    f = order(-v * pow(u, -1, p) % p, p)
                    if f > m:
                        expected = 0
                    else:
                        excess = m // f
                        exponent = 0
                        while excess >= p:
                            excess //= p
                            exponent += 1
                        expected = valuation(u**(p - 1) - v**(p - 1), p) + exponent
                assert valuation(index, p) == expected
                lte += 1
    print(f'FP17–18: {counts} aggregate contact counts, {lte} local index valuations')


def inverse_sector():
    product = [1]
    ell = 1
    reductions = balanced = 0
    for m in range(1, 8):
        ell = lcm(ell, m)
        product = multiply(product, cyclotomic(m))
        degree = len(product) - 1
        assert degree == sum(len(cyclotomic(j)) - 1 for j in range(1, m + 1))
        polynomial = [-1] + [0] * (ell - 1) + [1]
        assert not any(divide_monic(polynomial, product)[1])
        for u, v in PAIRS:
            polynomial[0] = Fraction(v, u)
            remainder = divide_monic(polynomial, product)[1]
            assert remainder[0] == Fraction(u + v, u) and not any(remainder[1:])
            reductions += 1
            if v < 0 and -2*v <= u:
                index = lcm(*(abs(u**j - (-v)**j) for j in range(1, m + 1)))
                # On this ray rho<=1/2, FP16 gives the stronger error 2M*log(2).
                assert Fraction(1, 4**m) <= Fraction(index, u**degree) <= 4**m
                balanced += 1
    print(f'FP19: {reductions} inverse polynomial remainders, {balanced} balanced index bounds')


if __name__ == '__main__':
    print(f'Signed primitive pairs: {len(PAIRS)}')
    graph_bases()
    split_and_factor()
    bounded_contacts_and_excess()
    inverse_sector()
