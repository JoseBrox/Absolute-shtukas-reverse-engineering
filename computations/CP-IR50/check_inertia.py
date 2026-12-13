"""Exact local checks for IR50 §§5–6, using the Python standard library."""

from fractions import Fraction
from itertools import product
from math import gcd


def blowup(vector):
    """Valuations on a chart selected by a smallest positive entry."""
    index = min((value, i) for i, value in enumerate(vector) if value > 0)[1]
    return [
        value - vector[index] if value and i != index else value
        for i, value in enumerate(vector)
    ]


def check_subdivisions():
    seen = 0
    for rank in range(1, 6):
        for vector in product(range(7), repeat=rank):
            if not any(vector):
                continue
            row = list(vector)
            while sum(value > 0 for value in row) > 1:
                new_row = blowup(row)
                assert min(new_row) >= 0
                assert sum(new_row) < sum(row)
                assert gcd(*new_row) == gcd(*row)
                row = new_row
            assert sum(row) == gcd(*vector)
            seen += 1
    print("contact vectors", seen)


def orbit_lengths(length, contact):
    """Explicit orbits of a power of one cycle, including every label."""
    unseen = set(range(length))
    while unseen:
        start = min(unseen)
        j = start
        n = 0
        while j in unseen:
            unseen.remove(j)
            j = (j + contact) % length
            n += 1
        assert j == start
        yield n


def check_specializations():
    n = 0
    strict = 0
    for e in range(1, 27):
        data = {}
        for order in range(1, 56):
            cycles = list(orbit_lengths(e, order))
            assert all(length * gcd(e, order) == e for length in cycles)
            different = sum(length - 1 for length in cycles)
            assert different + len(cycles) == e
            assert different >= max(0, e - order)
            data[order] = different
            n += 1
        # At a single component combine three contact orders. Measure counts
        # in integer units, use weights 1, 2, 4 and double the last height
        # in a second test to include an excess over the finite contacts.
        for ks in product(range(1, 12), repeat=3):
            weights = (1, 2, 4)
            b = sum(weights)
            total = sum(k * w for k, w in zip(ks, weights))
            arith = Fraction(sum(data[k] * w for k, w in zip(ks, weights)), e)
            for a in (total, total + 4 * ks[-1]):
                cost = max(0, b - Fraction(a, e))
                assert cost <= arith <= b
                strict += cost < arith
    print("inertia cycles", n, "strict aggregated comparisons", strict)


if __name__ == "__main__":
    check_subdivisions()
    check_specializations()
