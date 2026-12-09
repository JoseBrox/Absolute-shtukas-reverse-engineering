"""Exact checks for the two Euler products and the shallow tame unit tests in RA125."""

from fractions import Fraction
from math import comb, gcd


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def sigma5(n):
    return sum(d**5 for d in divisors(n))


def multiply_factor(series, step, exponent, sign):
    """Multiply by (1 + sign * z**step)**exponent, truncated to input length."""
    out = series.copy()
    coeff = 1
    for power in range(1, (len(series) - 1) // step + 1):
        coeff = coeff * (exponent - power + 1) // power
        weight = coeff * sign**power
        for i in range(len(series) - step * power):
            out[i + step * power] += weight * series[i]
    return out


def log_coefficients(series):
    # z*A' = A*(z*log(A)'); use the integral series directly.
    deriv = [0] * len(series)
    for i in range(1, len(series)):
        deriv[i] = i * series[i] - sum(deriv[j] * series[i - j] for j in range(1, i))
    return [Fraction(deriv[i], i) for i in range(1, len(series))]


def check_products(n):
    first = [1] + [0] * n
    second = first.copy()
    for a in range(1, n + 1):
        if a % 2:
            first = multiply_factor(first, a, 8 * a**4, -1)
            first = multiply_factor(first, a, -8 * a**4, 1)
        second = multiply_factor(second, 2 * a, -384 * a**4, -1)
        second = multiply_factor(second, 4 * a, 192 * a**4, -1)
    for i, (f, g) in enumerate(zip(log_coefficients(first), log_coefficients(second)), 1):
        assert f == (Fraction(-16 * sigma5(i), i) if i % 2 else 0)
        if i % 2:
            assert g == 0
        else:
            j = i // 2
            two = j & -j
            assert g == Fraction(384 * two**5 * sigma5(j // two), j)
    assert first[1] == -16 and second[1:3] == [0, 384]
    return first, second


def power_series(series, exponent, prime):
    result = [1, 0, 0]
    base = series[:3]
    def mul(left, right):
        return [sum(left[j] * right[n - j] for j in range(n + 1)) % prime for n in range(3)]
    while exponent:
        if exponent % 2:
            result = mul(result, base)
        base = mul(base, base)
        exponent //= 2
    return result


def chord(series, zeta, p):
    num = [series[i] * pow(zeta, 2 * i, p) % p for i in range(3)]
    den = [series[i] * pow(zeta, i, p) % p for i in range(3)]
    ratio = [1, 0, 0]
    for n in (1, 2):
        ratio[n] = (num[n] - sum(den[j] * ratio[n - j] for j in range(1, n + 1))) % p
    return ratio


def check_chords(first, second):
    p, hecke = 421, 7
    zeta = next(x for x in range(2, p) if pow(x, hecke, p) == 1)
    fx, gz = chord(first, zeta, p), chord(second, zeta, p)
    assert fx[1] and gz[1] == 0 and gz[2]
    checks = 0
    for x in (0, 1, 3, p - 1, p, p + 1, 2 * p):
        for y in (0, 1, 4, p - 1, p, 2 * p + 3):
            if not (x % p or y % p):
                continue
            a, b = power_series(fx, x, p), power_series(gz, y, p)
            ab = [(a[1] + b[1]) % p, (a[2] + a[1] * b[1] + b[2]) % p]
            assert (1 if ab[0] else 2 if ab[1] else 3) == (1 if x % p else 2)
            checks += 1
    return checks


def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def check_filtration():
    checks = 0
    for p in (5, 7, 11, 17, 47):
        coeff_orders = [vp(comb(p, i), p) for i in range(1, p + 1)]
        for e in (p - 1, 2 * (p - 1), 8 * p + 1, p * p + 1):
            assert gcd(e, p) == 1
            for depth in range(1, e + 1):
                orders = [e * v + i * depth for i, v in enumerate(coeff_orders, 1)]
                minimum = min(orders)
                if minimum < e:
                    assert minimum == p * depth and orders.count(minimum) == 1
                    if e % (p - 1) == 0:
                        assert minimum != e // (p - 1)
                checks += 1
    return checks


if __name__ == '__main__':
    degree = 64
    f, g = check_products(degree)
    print(f'Euler product/log coefficients: {2 * degree}; primitive chord reductions: {check_chords(f, g)}')
    print(f'Tame binomial depth checks: {check_filtration()}')


def check_three_coefficients(degree=64):
    """Check RA128's third integral product and the first four terms of unit chords."""
    coefficients = [1] + [0] * degree
    for n in range(1, degree // 4 + 1):
        coefficients = multiply_factor(coefficients, 4 * n, 126 * n**4, -1)
    for i, logarithm in enumerate(log_coefficients(coefficients), 1):
        expected = Fraction(-126 * sigma5(i // 4), i // 4) if i % 4 == 0 else 0
        assert logarithm == expected
    p, hecke = 421, 7
    zeta = next(x for x in range(2, p) if pow(x, hecke, p) == 1)
    first, second = check_products(4)
    third = coefficients[:5]

    def product(left, right):
        return [sum(left[j] * right[n - j] for j in range(n + 1)) % p for n in range(5)]

    def power(base, exponent):
        result = [1, 0, 0, 0, 0]
        while exponent:
            if exponent % 2:
                result = product(result, base)
            base = product(base, base)
            exponent //= 2
        return result

    # Chord ratios U(zeta*x)/U(x), computed by series division.
    def ratio(base):
        out = [1]
        for n in range(1, 5):
            out.append((base[n] * pow(zeta, n, p)
                        - sum(out[j] * base[n-j] for j in range(n))) % p)
        return out

    bases = [ratio(col) for col in (first, second, third)]
    exponents = [0, 1, 2, p-1, p, p+1, 2*p]
    from itertools import product as choices
    checked = 0
    for choice in choices(exponents, repeat=3):
        if all(x % p == 0 for x in choice):
            continue
        result = [1, 0, 0, 0, 0]
        for base, x in zip(bases, choice):
            result = product(result, power(base, x))
        order = next(n for n in range(1, 5) if result[n])
        assert order == next(n for n, x in zip((1, 2, 4), choice) if x % p)
        checked += 1
    return checked


if __name__ == '__main__':
    print(f'RA128 third log coefficients: 64; primitive three-column chords: {check_three_coefficients()}')
