"""Exact finite checks for AP-007.11o and AP-007.11p, using Python 3."""

from math import comb


def check_crossing(prime):
    """Compare the original and restricted tensors in the primitive Hopf fibre."""
    for exponent in range(prime):
        for y_degree in range(prime):
            for alpha_degree in range(prime):
                out_degree = y_degree + exponent - alpha_degree
                original = [0] * prime
                restricted = [0] * prime
                if 0 <= out_degree < prime:
                    for i in range(y_degree + 1):
                        if alpha_degree <= exponent + i < prime:
                            original[out_degree] += (
                                (-1) ** i
                                * comb(y_degree, i)
                                * comb(exponent + i, alpha_degree)
                            )
                    j = alpha_degree - y_degree
                    if 0 <= j <= exponent:
                        restricted[out_degree] = (-1) ** y_degree * comb(exponent, j)
                assert all((a - b) % prime == 0 for a, b in zip(original, restricted))
                assert all(x % prime == 0 for x in restricted[exponent + 1 :])
                diagonal = (-1) ** y_degree if alpha_degree == y_degree else 0
                assert (restricted[exponent] - diagonal) % prime == 0


def binary_rank(equations):
    pivots = {}
    for row in equations:
        while row:
            lead = row.bit_length() - 1
            if lead not in pivots:
                pivots[lead] = row
                break
            row ^= pivots[lead]
    return len(pivots)


def incidence_equations(bits, group_reading):
    width = 1 << bits
    for direction in range(1, width):
        active = [i for i in range(bits) if (direction >> i) & 1]
        for output in range(width):
            if group_reading:
                inputs = (output, output ^ direction)
            else:
                inputs = [output ^ (1 << i) for i in active if (output >> i) & 1]
            row = 0
            for i in active:
                for input_index in inputs:
                    row ^= 1 << (i * width + input_index)
            yield row


def check_incidence(bits):
    variables = bits * (1 << bits)
    assert variables - binary_rank(incidence_equations(bits, False)) == (1 << bits) - 1
    assert variables - binary_rank(incidence_equations(bits, True)) == bits + comb(bits, 2)


if __name__ == "__main__":
    for prime in (2, 3, 5, 7, 11, 13, 17):
        check_crossing(prime)
    for bits in range(1, 8):
        check_incidence(bits)
    print("Primitive Hopf crossing checked through p=17; binary incidence ranks checked through b=7.")
