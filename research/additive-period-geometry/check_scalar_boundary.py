"""Finite arithmetic checks for the AP107-108 boundary. Python standard library."""

from itertools import product
from math import isqrt


def valuation(integer):
    assert integer != 0
    return (abs(integer) & -abs(integer)).bit_length() - 1


def multiply(x, y, polynomial):
    size = 1 << (polynomial.bit_length() - 1)
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & size:
            x ^= polynomial
    return result


def elliptic_point_counts(polynomial):
    size = 1 << (polynomial.bit_length() - 1)
    # Check that the selected modulus defines a field independently of the curves.
    assert all(any(multiply(x, z, polynomial) == 1 for z in range(1, size))
               for x in range(1, size))
    counts = [1, 1, 1]
    for x in range(size):
        square = multiply(x, x, polynomial)
        cube = multiply(square, x, polynomial)
        for y in range(size):
            square_y = multiply(y, y, polynomial)
            left = square_y ^ multiply(x, y, polynomial)
            counts[0] += left == (cube ^ 1)
            counts[1] += left == (cube ^ square ^ 1)
            counts[2] += (square_y ^ y) == cube
    return counts


def unit_root(trace, q, digits):
    alpha = 1
    for bit in range(1, digits):
        if (alpha * alpha - trace * alpha + q) % (1 << (bit + 1)):
            alpha += 1 << bit
    assert (alpha * alpha - trace * alpha + q) % (1 << digits) == 0
    return alpha


def good_field_bound():
    # A residue Frobenius lifts to GL_2(F_3) and has even residue degree.
    identity = (1, 0, 0, 1)
    orders = []
    for a, b, c, d in product(range(3), repeat=4):
        if (a * d - b * c) % 3 == 0:
            continue
        x, y, z, w = identity
        for exponent in range(1, 49):
            x, y, z, w = ((a*x + b*z) % 3, (a*y + b*w) % 3,
                          (c*x + d*z) % 3, (c*y + d*w) % 3)
            if (x, y, z, w) == identity:
                orders.append(exponent)
                break
    assert len(orders) == 48 and set(orders) == {1, 2, 3, 4, 6, 8}
    candidates = []
    for residue_degree in (2, 4, 6, 8):
        q = 2**residue_degree
        bound = isqrt(4*q)
        for t in range(-bound, bound + 1):
            if t % 2 and (q + 1 - t) % 9 == 0:
                candidates.append((residue_degree, t, valuation((q+1)**2-t*t)))
    assert candidates == [(4, -1, 5), (6, -7, 4), (6, 11, 3),
                          (8, -31, 6), (8, -13, 3), (8, 5, 3), (8, 23, 4)]
    print("All 48 matrix orders and the seven necessary ordinary Hasse candidates checked")


def main():
    # y^2+xy=x^3+1, its quadratic twist, and y^2+y=x^3 over F_2.
    polynomials = [0b11, 0b111, 0b1011, 0b10011, 0b100101, 0b1000011,
                   0b10000011, 0b100011011]
    counts_by_degree = [elliptic_point_counts(poly) for poly in polynomials]
    traces = [3 - count for count in counts_by_degree[0]]
    assert traces == [-1, 1, 0]
    for index, trace in enumerate(traces):
        previous, current = 2, trace
        for degree, counts in enumerate(counts_by_degree, start=1):
            assert counts[index] == (1 << degree) + 1 - current
            previous, current = current, trace * current - 2 * previous
    checks = 0
    for degree in range(1, 9):
        q = 2**degree
        for trace in range(-2 * isqrt(q) - 2, 2 * isqrt(q) + 3):
            if trace % 2 == 0 or trace * trace > 4 * q:
                continue
            alpha = unit_root(trace, q, 32)
            first = valuation(q + 1 - trace)
            second = valuation((q + 1)**2 - trace**2)
            previous, current = 2, trace
            for s in range(1, 65):
                expected = first if s % 2 else second + valuation(s) - 1
                assert expected < 32
                assert valuation(q**s + 1 - current) == expected
                assert valuation((pow(alpha, s, 2**32) - 1) % 2**32) == expected
                previous, current = current, trace * current - q * previous
                checks += 1
    print(f"24 direct curve point counts; {checks} exact unit-root and exponent comparisons")


if __name__ == "__main__":
    good_field_bound()
    main()
