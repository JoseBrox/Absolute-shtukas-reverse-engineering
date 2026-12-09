"""Dyadic squareclasses and explicit good ordinary models for rational Legendre parameters."""
from fractions import Fraction
from math import gcd


def split_two(n):
    v = (abs(n) & -abs(n)).bit_length() - 1
    return v, n // (1 << v)


def local(value):
    a, odd_a = split_two(value.numerator)
    b, odd_b = split_two(value.denominator)
    return a-b, odd_a * pow(odd_b, -1, 8) % 8


def j_invariant(x):
    return 256*(1-x+x*x)**3/(x*x*(1-x)**2)


def good_ordinary_c(j, n=24):
    target = j.denominator * pow(j.numerator, -1, 1 << n) % (1 << n)
    c = 1
    for bit in range(1, n):
        if (c*(1+432*c)+target) % (1 << (bit+1)):
            c += 1 << bit
    assert (c*(1+432*c)+target) % (1 << n) == 0
    return c


def check():
    counts = [0]*3
    for a in range(-95, 96):
        for b in range(1, 96):
            if a in (0, b) or gcd(a,b) != 1:
                continue
            x = Fraction(a,b)
            j = j_invariant(x)
            valuation, _ = local(j)
            vx, _ = local(x)
            v1, _ = local(1-x)
            cusp_depth = max(vx, v1, -vx)
            assert valuation == 8-2*cusp_depth
            if valuation:
                continue
            c = good_ordinary_c(j)
            c4 = 16*(1-x+x*x)
            c6 = 32*(1+x)*(2*x-1)*(x-2)
            v, unit = local(c6/(c4*(-1-864*c)))
            assert v % 2 == 0
            if vx == 4:
                case, expected = 0, 7
            elif v1 == 4:
                case, expected = 1, 1
            else:
                assert vx == -4
                case, expected = 2, local(-x)[1]
            assert unit == expected
            counts[case] += 1
    assert j_invariant(Fraction(2,3)) == Fraction(21952,9)
    assert local(j_invariant(Fraction(96,215)))[0] == -2
    return counts


if __name__ == "__main__":
    print("Ordinary models and twist squareclasses for the three cusps:", check())
