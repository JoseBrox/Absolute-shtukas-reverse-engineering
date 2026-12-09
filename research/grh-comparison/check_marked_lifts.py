"""Actual CB76 marked rows on the CB72 fiber. Standard Python 3."""
from math import prod
from check_gt_pencil_fiber import UNITS, hilbert_bit, local_squareclass_at_two, obstruction
from check_quartic_lifting import basis, mask, parity, second
from check_tame8 import local_relation


def correction_row(coord, selected):
    return sum(1 << (14 + 7 * coord + i) for i, u in enumerate(UNITS) if u in selected)


def cup_row(coord, value):
    return correction_row(coord, [u for u in UNITS if hilbert_bit(u, value, 2)])


def kernel(rows, width=49):
    """Solve the homogeneous system over F2; columns 0..13 are the residual."""
    pivots = {}
    for value in rows:
        while value:
            i = (value & -value).bit_length() - 1
            if i not in pivots:
                pivots[i] = value
                break
            value ^= pivots[i]
    vectors = []
    for i in range(width):
        if i in pivots:
            continue
        vector = 1 << i
        for j in sorted(pivots, reverse=True):
            vector ^= parity(pivots[j] & vector) << j
        assert all(not parity(row & vector) for row in rows)
        vectors.append(vector)
    assert len(vectors) + len(basis(rows)) == width
    return vectors


def localize(vector):
    image = 0
    for i in range(14):
        if (vector >> i) & 1:
            image ^= local_squareclass_at_two(UNITS[i % 7]) << (3 * (i // 7))
    return image


def main():
    columns = [second(j, u) for j in (1, 3) for u in UNITS]
    columns += [obstruction(j, u) for j in range(5) for u in UNITS]
    rows = [sum(((c >> k) & 1) << i for i, c in enumerate(columns)) for k in range(35)]
    inertia_bottom = correction_row(0, [5]) ^ correction_row(4, [5])
    inertia_top = correction_row(0, [5]) ^ mask({(1, u) for u in UNITS if u != -1})
    previous_17 = mask({(3, u) for u in (3, 5, 7)})
    expected_new = mask({(1, u) for u in (2, 17, 43)})

    # Raw tame relation at 5, with Frobenius y first and inertia x second.
    relation = local_relation(5, 16)
    assert relation[0] == [0] * 5 + [12, 0, 0, 0, 0]
    assert relation[4] == [0, 0, 8, 8, 0] + [0, 0, 0, 0, 12]

    ell = cup_row(0, -1) ^ cup_row(0, -5) ^ cup_row(4, -5)
    zed = cup_row(4, 2)
    for eta in [cup_row(0, 10), cup_row(0, -10) ^ cup_row(4, -10)]:
        for v in kernel(rows):
            assert not parity(v & eta)
            assert parity(v & ell) == parity(v & zed) == parity(v & inertia_bottom)
    # Independent row-span certificates using only explicitly referenced Hilbert rows.
    def place_row(j, p):
        return rows[7*j + (2, 3, 5, 7, 17, 43, 'real').index(p)]
    assert ell ^ inertia_bottom == (place_row(0, 2) ^ place_row(1, 43) ^
        place_row(2, 43) ^ place_row(3, 43) ^ place_row(4, 43))
    assert zed ^ inertia_bottom == (place_row(0, 3) ^ place_row(0, 7) ^
        place_row(1, 17) ^ place_row(4, 3) ^ place_row(4, 43))
    test_lift = correction_row(4, [2, 5])  # encodes w = e4 chi_10
    assert all(not parity(test_lift & row) for row in rows)
    assert parity(zed & test_lift) == 1

    old = rows + [inertia_bottom, previous_17]
    full = old + [inertia_top]
    directions = kernel(full)
    residual = [v & ((1 << 14)-1) for v in directions]
    assert len(basis([v & ((1 << 14)-1) for v in kernel(old)])) == 10
    assert len(basis(residual)) == 9
    assert all(not parity(expected_new & v) for v in residual)
    assert any(parity(expected_new & v) for v in kernel(old))
    image = [localize(v) for v in residual]
    assert len(basis(image)) == 5
    # In the e3 component the '2' and '5' bits agree, i.e. it is in <-1,10>.
    assert all(((y >> 4) ^ (y >> 5)) & 1 == 0 for y in image)
    examples = [mask({(1, 2), (1, 17)}), mask({(1, 17), (3, 2)})]
    assert [len(basis(residual+[v])) for v in examples] == [9, 10]
    # Check the residual squareclass relation on the complete projected space.
    reduced = list(basis(residual).values())
    projected = {0}
    for v in reduced:
        projected |= {x ^ v for x in projected}
    for v in projected:
        d = prod(u for i, u in enumerate(UNITS) if v >> i & 1)
        assert sum(d % p == 0 for p in (2, 17, 43)) % 2 == 0
    print("Marked mod-4 images from global levels 8 and 16: <(0,2,2)> and zero.")
    print("Additional tame constraints leave 512 residual classes; dyadic image has dimension 5.")


if __name__ == "__main__":
    main()
