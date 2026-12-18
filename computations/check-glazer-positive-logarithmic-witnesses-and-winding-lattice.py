"""Exact arithmetic controls; no transcendental approximations."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def sign(x):
    return (x > 0) - (x < 0)


def check_signs():
    positive_pairs = [(a, b) for a, b in product(range(-3, 4), repeat=2) if a * b > 0]
    count = 0
    for pairs in product(positive_pairs, repeat=2):
        for powers in product(range(-2, 3), repeat=2):
            n, d, true_product = 1, 1, F(1)
            for (a, b), k in zip(pairs, powers):
                true_product *= F(a, b) ** k
                if k < 0:
                    a, b, k = b, a, -k
                n *= a**k
                d *= b**k
            assert sign((n - d) * d) == sign(true_product - 1)
            count += 1
    return count


def check_linked_root():
    w, u = F(2), F(3)
    assert w * w + u - 7 == 0 and u == w + 1
    jac = ((2 * w * w, u), (-w / (w + 1), F(1)))
    det = jac[0][0] * jac[1][1] - jac[0][1] * jac[1][0]
    assert det == 10 and (w + 1) * det == 30
    assert w * (w + 1) / (2 * u) == 1 and w**2 / u > 1


def check_gap_family():
    count = 0
    for base, degree in product(range(3, 16), range(2, 17)):
        scale = base**degree
        f = lambda x: x**degree - scale * x + scale
        lo, hi = 1 + F(1, scale), 1 + F(2, scale)
        assert f(lo) > 0 and f(hi) < 0
        assert hi < base and 2 * degree < scale
        assert degree * hi ** (degree - 1) - scale < 0
        count += 1
    return count


def multiply_columns(columns, n):
    return tuple(sum(x * c[i] for x, c in zip(n, columns))
                 for i in range(len(columns[0])))


def check_prime_chains():
    count = 0
    for rank, scale in product(range(1, 8), range(2, 15)):
        cols = tuple(tuple(scale * (i == j) + (i == j + 1) for i in range(rank))
                     for j in range(rank))
        cols += (tuple(int(i == 0) for i in range(rank)),)
        n = tuple((-scale) ** (rank - i - 1) for i in range(rank)) + ((-scale) ** rank,)
        assert multiply_columns(cols, n) == (0,) * rank
        assert gcd(*n) == 1 and max(map(abs, n)) == scale**rank
        count += 1
    return count


def check_torsion_and_saturation():
    assert gcd(3, 3) == 3
    marks = (F(8), F(27), F(-6))
    sols = []
    for q in range(1, 7):
        for xy in product(range(-2, 3), repeat=2):
            n = xy + (q,)
            y = marks[0] ** n[0] * marks[1] ** n[1] * marks[2] ** n[2]
            if abs(y) == 1:
                sols.append((n, y))
    assert sols == [((-1, -1, 3), -1), ((-2, -2, 6), 1)]
    minimal_augmented = (-2, -2, 6, 3)  # negative third endpoint, principal phase 1/2
    assert gcd(*minimal_augmented) == 1 and gcd(*minimal_augmented[:-1]) == 2
    # Rational prime orders with pivot lattice 3 Z^2 and adjoined column (1,1).
    mods = {(q % 3, q % 3) for q in range(3)}
    assert len(mods) == 3 < 9


def check_pullbacks():
    # Base endpoints (-6, 4, 9) with branch offsets (2, -1, 0).
    columns = ((1, 1), (2, 0), (0, 2))
    phases = (F(5, 2), F(-1), F(0))
    count = 0
    for flat in product(range(-1, 2), repeat=6):
        mat_cols = (flat[:3], flat[3:])
        dst_columns = tuple(multiply_columns(columns, col) for col in mat_cols)
        shifts = (1, -2)
        dst_phases = tuple(sum(t * p for t, p in zip(col, phases)) + b
                           for col, b in zip(mat_cols, shifts))
        for n in product(range(-1, 2), repeat=2):
            for v in range(-2, 3):
                lhs = (multiply_columns(dst_columns, n) == (0, 0)
                       and sum(t * p for t, p in zip(n, dst_phases)) == v)
                old_n = multiply_columns(mat_cols, n)
                old_v = v - sum(t * b for t, b in zip(n, shifts))
                rhs = (multiply_columns(columns, old_n) == (0, 0)
                       and sum(t * p for t, p in zip(old_n, phases)) == old_v)
                assert lhs == rhs
                count += 1
    # Real and conjugate signed branch choices with identical prime-order rows.
    for a, b in product(range(-5, 6), repeat=2):
        assert (a + b == 0 and a - b == 0) == (a == b == 0)
    return count


if __name__ == "__main__":
    check_linked_root()
    check_torsion_and_saturation()
    print(f"signed reductions: {check_signs()}; exact mixed determinant: 10")
    print(f"isolated gap-family controls: {check_gap_family()}")
    print(f"sharp prime-order chains: {check_prime_chains()}; exact torsion index 3 times 2")
    print(f"marked monomial pullback tests: {check_pullbacks()}")
