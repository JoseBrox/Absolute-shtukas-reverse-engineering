"""Global G_S cohomology through modulus eight on the CB72 Legendre fiber."""
from itertools import product
from math import comb

from check_gt_pencil_fiber import (
    LAMBDA, ONE_MINUS, PLACES, UNITS, local_squareclass_at_two, obstruction, symbols,
)


def dual_weight_four(g, exponent):
    """Apply (Sym^4 g)^(-T) to the indicated dual monomial modulo eight."""
    a, b, c, d = g
    det = (a*d - b*c) % 8
    inv_det = pow(det, -1, 8)
    a, b, c, d = [(v * inv_det) % 8 for v in (d, -b, -c, a)]
    # Compute one row of Sym^4(g^{-1}) by expanding both linear factors.
    output = []
    for j in range(5):
        coefficient = sum(
            comb(4-j, s)*comb(j, t)*a**(4-j-s)*c**s*b**(j-t)*d**t
            for s in range(5-j) for t in range(j+1) if s+t == exponent
        )
        output.append(coefficient % 8)
    return det, output


def lift_difference(g, j):
    det, v = dual_weight_four(g, j)
    v[j] = (v[j]-det) % 8
    assert all(x % 4 == 0 for x in v)
    return [x//4 for x in v]


def second(j, d):
    sym = symbols(ONE_MINUS if j == 1 else LAMBDA, d)
    places = len(PLACES)
    other_row = 3 if j == 1 else 1
    return (sym << (2*places)) | (sym << (other_row*places))


def basis(columns):
    pivots = {}
    for value in columns:
        for index in sorted(pivots, reverse=True):
            if (value >> index) & 1:
                value ^= pivots[index]
        if value:
            pivots[value.bit_length()-1] = value
    return pivots


def remainder(value, pivots):
    for bit in sorted(pivots, reverse=True):
        if (value >> bit) & 1:
            value ^= pivots[bit]
    return value


def parity(value):
    return value.bit_count() & 1


def mask(parts):
    labels = [(j, d) for j in (1, 3) for d in UNITS]
    return sum(1 << i for i, v in enumerate(labels) if v in parts)


if __name__ == "__main__":
    for sign, one_minus, lam in product(range(2), repeat=3):
        base = [1+2*sign, 2*one_minus, 2*lam, 1]
        for corrections in product((0, 4), repeat=4):
            g = [(x+y) % 8 for x, y in zip(base, corrections)]
            assert lift_difference(g, 1) == [0, 0, one_minus, one_minus, 0]
            assert lift_difference(g, 3) == [0, lam, lam, 0, 0]
    primary = [obstruction(j, d) for j in range(5) for d in UNITS]
    secondary = [second(j, d) for j in (1, 3) for d in UNITS]
    first_basis = basis(primary)
    assert len(first_basis) == 20
    assert len(basis(primary + secondary)) == 23
    quotient = [remainder(x, first_basis) for x in secondary]
    rows = [
        sum(((col >> bit) & 1) << index for index, col in enumerate(quotient))
        for bit in range(5*len(PLACES))
    ]
    clean = [
        mask({(j, u) for j in (1, 3) for u in UNITS if u != -1}),
        mask({(1, u) for u in (3, 5, 7)}),
        mask({(3, u) for u in (7, 17)}),
    ]
    assert len(basis(rows + clean)) == len(basis(clean)) == 3
    # Compare both tests on every one of the 16,384 odd-coordinate tuples.
    surviving = 0
    for v in range(1 << 14):
        matrix_pass = not any(parity(v & row) for row in rows)
        explicit_pass = not any(parity(v & row) for row in clean)
        assert matrix_pass == explicit_pass
        surviving += int(matrix_pass)
    assert surviving == 2**11
    print("256 derivative checks, 35 primary and 14 secondary columns, ranks 20 and 23")
    print("All 16384 tuples verified; 2048 residuals lift globally modulo 8")

    dyadic_columns = [local_squareclass_at_two(u) << shift
                      for shift in (0, 3) for u in UNITS]
    dyadic_rows = [
        sum(((col >> bit) & 1) << index for index, col in enumerate(dyadic_columns))
        for bit in range(6)
    ]
    assert len(basis(clean + dyadic_rows)) - len(basis(clean)) == 6
    stacked = [col << 6 for col in primary]
    stacked.extend((col << 6) | loc for col, loc in zip(secondary, dyadic_columns))
    assert len(basis(stacked)) == 29

    # Specified quartic lift plus the correction 2 e_2 chi_30.
    quartic_witness = second(1, 2) ^ second(3, 3)
    correction = obstruction(2, 2) ^ obstruction(2, 3) ^ obstruction(2, 5)
    assert quartic_witness == correction
    assert pow(3, 8, 17) == 16  # The integral tame condition at 17 fails at modulus 16.

    # For 34 the local integral odd-plane tests impose only ell_5 and ell_17.
    # Since v_17(34)=1, use t_17/17 = +/-4 mod 17 in the Frobenius evaluation.
    assert pow(34 % 5, 2, 5) == 1
    assert all(pow(2 * pow(unit, -1, 17), 8, 17) == 1 for unit in (4, -4))
    local_witness = mask({(3, 2), (3, 17)})
    assert [parity(local_witness & row) for row in clean] == [0, 0, 1]
    assert remainder(second(3, 34), first_basis) != 0
    print("Joint global/dyadic rank 29, exact localized residual dimension 6")
    print("e1 chi_2 + e3 chi_3 corrected by e2 chi_30; fails at 17 modulo 16")
    print("e3 chi_34 satisfies the local integral rows and fails the global mod-eight test")

    # CB74: impose the necessary integral condition at 17 on the exact global
    # mod-eight residual image. This intersection need not lift globally mod 16.
    frobenius17 = {}
    for u in UNITS:
        unit = 4 if u == 17 else u  # t_17 / 17 is a square modulo 17.
        frobenius17[u] = int(pow(unit % 17, 8, 17) != 1)
    assert {u for u in UNITS if frobenius17[u]} == {3, 5, 7}
    necessary = clean + [mask({(3, u) for u in UNITS if frobenius17[u]})]
    assert len(basis(necessary)) == 4
    intersection = {v for v in range(1 << 14)
                    if all(parity(v & row) == 0 for row in necessary)}
    assert len(intersection) == 2**10
    assert len(basis(necessary + dyadic_rows)) - len(basis(necessary)) == 6

    witnesses = [mask({(1, 2), (1, 17)}), mask({(1, 17), (3, 2)})]
    assert all(v in intersection for v in witnesses)
    images = [sum(parity(v & row) << i for i, row in enumerate(dyadic_rows))
              for v in witnesses]
    dyadic_two = local_squareclass_at_two(2)
    assert local_squareclass_at_two(17) == 0
    assert local_squareclass_at_two(34) == dyadic_two
    assert images == [dyadic_two, dyadic_two << 3]
    torsion = [local_squareclass_at_two(u) << shift for shift in (0, 3) for u in (-1, 10)]
    assert len(basis(torsion)) == 4 and len(basis(torsion + images)) == 6
    print("CB74: 1024 residuals pass all four necessary rows; dyadic image rank 6")
    print("e1 chi_34 and e1 chi_17 + e3 chi_2 give independent dyadic classes modulo torsion")
