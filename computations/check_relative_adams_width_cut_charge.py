#!/usr/bin/env python3
"""Exact controls for the relative Adams repair and its marked width cut.

Python 3 and SymPy. All finite image tests use direct branch coordinates;
the annihilator image is enumerated in its original relation presentation.
"""
from itertools import product

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def add(x, y, modulus):
    return tuple((a + b) % modulus for a, b in zip(x, y))


def multiply_jets(x, y, modulus):
    a, e, b, f = x
    a1, e1, b1, f1 = y
    return (
        a * a1 % modulus,
        (a * e1 + e * a1) % modulus,
        b * b1 % modulus,
        (b * f1 + f * b1) % modulus,
    )


def span(generators, modulus):
    seen = {tuple(0 for _ in generators[0])}
    for v in generators:
        multiples = {tuple(i * a % modulus for a in v) for i in range(modulus)}
        seen = {add(x, y, modulus) for x in seen for y in multiples}
    return seen


def linked_image(modulus, delta, width):
    # S22 has direct branch coordinates (a, epsilon, b, eta); S21 has eta=0.
    unit = (1, 0, 1, 0)
    U = (0, 1, delta % modulus, int(width == 2))
    powers = [unit, U]
    while len(powers) < 2 + width:
        powers.append(multiply_jets(powers[-1], U, modulus))
    return span(powers, modulus), U


def valuation_2(n):
    n = abs(int(n))
    assert n != 0
    return (n & -n).bit_length() - 1


def hensel_center(s, n):
    """The unique principal root with a_s^(3^s)=3 mod 2^n."""
    root = 1
    for i in range(1, n):
        modulus = 2 ** (i + 1)
        lifts = [
            x for x in (root, root + 2**i)
            if pow(x, 3**s, modulus) == 3 % modulus
        ]
        assert len(lifts) == 1
        root = lifts[0]
    return root


def columns(*vectors):
    return Matrix.hstack(*(Matrix(v) for v in vectors))


def smith_orders(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [valuation_2(diagonal[j, j]) for j in range(matrix.cols)]


def check_native_centers_and_smith():
    modulus = 2**16
    for h in range(1, 21):
        a = hensel_center(h, 16)
        b = hensel_center(h - 1, 16)
        delta = b - a
        assert (a**3 - b) % modulus == 0
        assert valuation_2(delta) == 3
        for center in (a, b):
            c = pow(center, -1, modulus)
            assert c * center**2 % modulus == center
            assert 2 * c * center % modulus == 2

        # In direct branch coordinates (a, epsilon, b, eta).
        unit = (1, 0, 1, 0)
        C, N = (0, 0, delta, 0), (0, 1, 0, 1)
        U = (0, 1, delta, 1)
        D = (0, 0, 0, delta)
        U2, U3 = (0, 0, delta**2, 2 * delta), (0, 0, delta**3, 3 * delta**2)
        repair = columns(unit, C, N, D)
        linked = columns(unit, U, U2, U3)
        assert smith_orders(repair) == [0, 0, 3, 3]
        assert smith_orders(repair.inv() * linked) == [0, 0, 1, 5]
        assert smith_orders(linked) == [0, 0, 4, 8]
        assert max(valuation_2(c.q) for c in linked.inv() * Matrix(N)) == 5

        repair21, linked21 = repair[:3, :3], linked[:3, :3]
        assert smith_orders(repair21) == [0, 0, 3]
        assert smith_orders(repair21.inv() * linked21) == [0, 0, 3]
        assert smith_orders(linked21) == [0, 0, 6]
    print("Native centers and marked Smith profiles: 20 triadic heights.")


def check_layers():
    for n in range(1, 7):
        modulus = 2**n

        def phi(x):
            return (x[0], 2 * x[1] % modulus, x[2], 2 * x[3] % modulus)

        for delta in (8, 24):
            for width in (1, 2):
                linked, U = linked_image(modulus, delta, width)
                assert (phi(U) in linked) == (n <= 3)
                assert ({phi(x) for x in linked} <= linked) == (n <= 3)
                orders = (6,) if width == 1 else (4, 8)
                assert len(linked) == 2 ** (
                    (2 + width) * n - sum(min(n, k) for k in orders)
                )
                if n > 4:
                    continue

                unit = (1, 0, 1, 0)
                C, N = (0, 0, delta % modulus, 0), (0, 1, 0, int(width == 2))
                D = multiply_jets(C, N, modulus)
                repair = span([unit, C, N, D], modulus)
                assert linked <= repair and {phi(x) for x in repair} <= repair
                assert len(repair) == 2 ** ((2 + width) * n - min(n, 3) * width)
                if width == 1:
                    continue

                def cut(x):
                    return x[:3] + (0,)

                linked21, _ = linked_image(modulus, delta, 1)
                assert {cut(x) for x in linked} == linked21
                assert {cut(x) for x in repair} == span(
                    [unit, C, (0, 1, 0, 0)], modulus
                )
                if n <= 3:
                    assert C == D == (0, 0, 0, 0)
                    assert all(
                        phi(x) == multiply_jets(x, x, modulus) for x in repair
                    ) == (n == 1)
    print("Direct finite images: 24 cases at n=1..6; the marked cut through n=4.")


def check_abstract_collision():
    # For delta=0 the abstract model has its whole monomial basis.
    # The separated widths see only terms 0 and 1, so X^2 is invisible.
    for modulus in (2, 4, 8):
        def truncated_product(a, b, degree):
            coeffs = [0] * degree
            for i, j in product(range(degree), repeat=2):
                if i + j < degree:
                    coeffs[i + j] = (coeffs[i + j] + a[i] * b[j]) % modulus
            return tuple(coeffs)

        for degree in (3, 4):
            one = (1,) + (0,) * (degree - 1)
            X = (0, 1) + (0,) * (degree - 2)
            X2 = truncated_product(X, X, degree)
            assert any(X2) and X2[:2] == (0, 0)
            twice_X = tuple(2 * x % modulus for x in X)
            for substitute in (twice_X, add(twice_X, X2, modulus)):
                power = one
                for _ in range(degree):
                    power = truncated_product(power, substitute, degree)
                assert not any(power)
                assert substitute[:2] == (0, 2 % modulus)
    print("Abstract X^2 is nonzero and invisible in both separated widths at n=1..3.")


def check_quotient():
    # Enumerate original relation cosets modulo the exponent 32.
    # This avoids using a Smith transform to compute the marked cut map.
    modulus = 32
    relations = span([(8, 2), (0, 8)], modulus)
    remaining = set(product(range(modulus), repeat=2))
    reps = []
    while remaining:
        x = min(remaining)
        reps.append(x)
        remaining -= {add(x, k, modulus) for k in relations}
    assert len(reps) == 64
    assert (16, 0) not in relations  # [C] has exact order 32.

    def annihilated(n):
        multiple = 2**n
        return {(y, z) for y, z in reps
                if (multiple * y % modulus, multiple * z % modulus) in relations}

    assert [len(annihilated(n)) for n in range(1, 6)] == [4, 8, 16, 32, 64]
    actual = []
    for n in range(1, 7):
        source_image = {y % 8 for y, _ in annihilated(n)}
        target = {y for y in range(8) if 2**n * y % 8 == 0}
        assert source_image <= target
        actual.append((sorted(source_image), len(target) // len(source_image)))
    assert actual == [
        ([0, 4], 1),
        ([0, 4], 2),
        ([0, 4], 4),
        ([0, 2, 4, 6], 2),
        (list(range(8)), 1),
        (list(range(8)), 1),
    ]
    print("Original relation coset enumeration (image sets and indices):", actual)


if __name__ == "__main__":
    check_native_centers_and_smith()
    check_layers()
    check_abstract_collision()
    check_quotient()
