"""Independent exact replay of CP-A45 A243–244 finite equations.

Pins: A45 ad742051d4e3005e7faf8f459f7cb9d446658b93 and main
a26553bc902baaeecc984869e18ca43cecc0be38 (CB76, CB77 and CB93).
The actual group, marked frames, pure mod-16 projections (A242) and strict
714 functional (A210) are arithmetic inputs. This replay neither constructs
the integral global class nor evaluates its missing d/2 bit.

Run with python3 computations/CP-IR01/check_a45.py from the repository root.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import prod


ONE = (1, 0, 0, 1)
SWAP = (0, 1, 1, 0)
GEN = ((1, 0, 2, 1), (31, 0, 0, 1), (5, 0, 0, 1), (1, 0, 0, 5), (1, 2, 0, 1))
ORDERS = (16, 2, 8, 8, 16)
HIGH_BITS = (0, 0, 8, 8, 8)
PROJECTIONS = ((1, 0, 0, 0, 0), (0, 0, 0, 0, 1), (1, 4, 6, 4, 1),
               (0, 4, 0, 0, 0), (0, 0, 0, 4, 0))
U = (-1, 2, 3, 5, 7, 17, 43)
ODD_PLACES = {
    3: (SWAP, Fraction(96, 3440)),
    5: ((0, 1, 1, -1), Fraction(215, 1536)),
    7: (ONE, Fraction(119, 3440)),
    17: (ONE, Fraction(119, 3440)),
    43: ((0, 1, 1, -1), Fraction(215, 1536)),
}
PLACES = (*ODD_PLACES, 0)


def dot(left, right):
    return sum(map(int.__mul__, left, right))


def eye(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def matmul(left, right, modulus):
    columns = tuple(zip(*right))
    return [[dot(row, column) % modulus for column in columns] for row in left]


def elliptic_product(g, h, modulus):
    a, b, c, d = g
    e, f, u, v = h
    return tuple(x % modulus for x in (a*e+b*u, a*f+b*v, c*e+d*u, c*f+d*v))


def elliptic_inverse(g, modulus):
    a, b, c, d = g
    factor = pow(a*d - b*c, -1, modulus)
    return tuple(factor * x % modulus for x in (d, -b, -c, a))


def marked(g, frame, scale, modulus):
    frame = elliptic_product(frame, (1, 0, 0, scale), modulus)
    result = elliptic_product(elliptic_inverse(frame, modulus),
                              elliptic_product(g, frame, modulus), modulus)
    if result[3] % 4 == 3:
        result = tuple(-x % modulus for x in result)
    assert result[0] % 2 == 1 and result[1] % 2 == result[2] % 2 == 0
    assert result[3] % 4 == 1
    return result


@cache
def dual(g, modulus):
    # Expand the five monomials after applying g^(-1), then transpose.
    a, b, c, d = elliptic_inverse(g, modulus)
    rows = []
    for j in range(5):
        coefficients = [1]
        for top, bottom in [(a, c)] * (4 - j) + [(b, d)] * j:
            coefficients = [top*x + bottom*y for x, y in
                            zip(coefficients + [0], [0] + coefficients)]
        rows.append(tuple(x % modulus for x in coefficients))
    return tuple(rows)


def quartic_phase(g):
    return g[1] // 2 % 4


def chi_two(g):
    a, b, c, d = g
    return int((a*d - b*c) % 8 in (3, 5))


def low_projections(g):
    phase = quartic_phase(g)
    norm_sign = g[1] // 4 + (g[3] - 1) // 4
    return (0, 12 * (phase % 2), 8 * ((norm_sign + chi_two(g)) % 2), 0, 4 * phase)


@cache
def projection_defect(g):
    action = dual(g, 32)
    defect = matmul(PROJECTIONS, action, 32)
    assert all(action[i][j] % 2 == (i == j) for i in range(5) for j in range(5))
    assert all((defect[i][j] - PROJECTIONS[i][j]) % 8 == 0
               for i in range(5) for j in range(5))
    return tuple(row[3] - projection[3] for row, projection in zip(defect, PROJECTIONS))


def multiply_reference(g, p_g, h, p_h):
    phase = quartic_phase(h)
    return tuple((x + y + defect * phase) % 32 for x, y, defect in
                 zip(p_g, p_h, projection_defect(g)))


def reference_cochains():
    zero = (0,) * 5
    reference = {ONE: (zero, 0)}
    generator_values = [tuple(x + 16 * ((mask >> i) & 1) for x, mask in
                              zip(low_projections(g), HIGH_BITS)) for i, g in enumerate(GEN)]
    # Ordered normal form: lower shear, first diagonal unit, second diagonal
    # unit, upper shear. The first diagonal is split into -1 and powers of 5.
    for i, (g, order, value) in enumerate(zip(GEN, ORDERS, generator_values)):
        powers = [(ONE, zero)]
        for _ in range(order):
            h, p_h = powers[-1]
            powers.append((elliptic_product(h, g, 32), multiply_reference(h, p_h, g, value)))
        assert powers.pop() == (ONE, zero)
        extended = {}
        for h, (p_h, parity) in reference.items():
            for exponent, (k, p_k) in enumerate(powers):
                hk = elliptic_product(h, k, 32)
                assert hk not in extended
                extended[hk] = (multiply_reference(h, p_h, k, p_k), parity | ((exponent & 1) << i))
        reference = extended

    assert set(reference) == set(product(range(1, 32, 2), range(0, 32, 2),
                                         range(0, 32, 2), range(1, 32, 4)))
    ref8 = {}
    for g, (values, _) in reference.items():
        assert tuple(x % 16 for x in values) == low_projections(g)
        x0, x4, total, four_x1, four_x3 = values
        assert four_x1 % 4 == four_x3 % 4 == 0
        x1, x3 = four_x1 // 4, four_x3 // 4
        remaining = (total - x0 - x4 - 4*x1 - 4*x3) % 16
        assert remaining % 2 == 0
        x2 = 3 * (remaining // 2) % 8  # solve 6*x2 = remaining (mod 16)
        value8 = (x0 % 8, x1, x2, x3, x4 % 8)
        assert value8 == (0, x1, 4 * (((g[3] - 1) // 4 + chi_two(g)) % 2), x3,
                          4 * (quartic_phase(g) % 2))
        assert tuple(x % 4 for x in value8) == (0, 0, 0, quartic_phase(g), 0)
        if g[1] == 0 and g[0] in (1, 31):
            assert low_projections(g) == zero
        ref8[g] = value8

    parity_relations = set()
    for g, (p_g, parity) in reference.items():
        action = dual(g, 32)
        for i, (h, p_h) in enumerate(zip(GEN, generator_values)):
            gh = elliptic_product(g, h, 32)
            p_gh, parity_gh = reference[gh]
            parity_relations.add(parity ^ (1 << i) ^ parity_gh)
            assert multiply_reference(g, p_g, h, p_h) == p_gh, (g, h)
            for j, row in enumerate(action):
                correction = row[3] * quartic_phase(h)
                if j == 3:
                    correction += quartic_phase(g) - quartic_phase(gh)
                assert correction % 4 == 0, (g, h)
                assert (ref8[g][j] + dot(row, ref8[h])) % 8 == ref8[gh][j], (g, h)

    assert len(parity_relations - {0}) == 1  # rank one for each projected row
    assert tuple(ref8[g] for g in GEN) == ((0, 0, 0, 0, 0), (0, 0, 0, 0, 0),
                                        (0, 0, 4, 0, 0), (0, 4, 0, 4, 0), (0, 0, 0, 1, 4))
    print(f"G32: {len(reference)} vertices, {len(reference) * len(GEN)} edges, "
          f"projection ranks (1, 1, 1, 1, 1), high masks {HIGH_BITS}")
    print("R8 generator values:", tuple(ref8[g] for g in GEN))
    return {g: value for g, (value, _) in reference.items()}


def diagonalize(matrix, modulus):
    """Produce invertible row and column transformations over Z/2^n."""
    diagonal = [row.copy() for row in matrix]
    rows, cols = len(matrix), len(matrix[0])
    left, right = eye(rows), eye(cols)
    for k in range(min(rows, cols)):
        candidates = ((x & -x, i, j) for i in range(k, rows) for j in range(k, cols)
                      if (x := diagonal[i][j]))
        pivot, i, j = min(candidates, default=(0, 0, 0))
        if not pivot:
            break
        for table in (diagonal, left):
            table[k], table[i] = table[i], table[k]
        for table in (diagonal, right):
            for row in table:
                row[k], row[j] = row[j], row[k]
        unit = pow(diagonal[k][k] // pivot, -1, modulus)
        for table in (diagonal, left):
            table[k] = [unit * x % modulus for x in table[k]]
        for i in range(k + 1, rows):
            quotient, remainder = divmod(diagonal[i][k], pivot)
            assert not remainder
            for table in (diagonal, left):
                table[i] = [(a - quotient*b) % modulus for a, b in zip(table[i], table[k])]
        for j in range(k + 1, cols):
            quotient, remainder = divmod(diagonal[k][j], pivot)
            assert not remainder
            for table in (diagonal, right):
                for row in table:
                    row[j] = (row[j] - quotient*row[k]) % modulus
    assert all(not x for i, row in enumerate(diagonal) for j, x in enumerate(row) if i != j)
    assert matmul(matmul(left, matrix, modulus), right, modulus) == diagonal
    divisors = [diagonal[i][i] if i < cols and diagonal[i][i] else modulus for i in range(rows)]
    return left, divisors, right


def local_patterns(p, scale, reference):
    modulus = 256
    identity = eye(5)
    if p:
        frame, _ = ODD_PLACES[p]
        generators = tuple(marked(g, frame, scale, modulus) for g in ((p, 0, 0, 1), GEN[-1]))
        frobenius, inertia = (dual(g, modulus) for g in generators)
        power, series = identity, [[0] * 5 for _ in range(5)]
        for _ in range(p):
            series = [[(x + y) % modulus for x, y in zip(a, b)] for a, b in zip(series, power)]
            power = matmul(power, inertia, modulus)
        left_block = [[(x - y) % modulus for x, y in zip(a, b)] for a, b in zip(identity, power)]
        right_block = [[(x - y) % modulus for x, y in zip(a, b)] for a, b in zip(frobenius, series)]
        matrix = [left_row + right_row for left_row, right_row in zip(left_block, right_block)]
    else:
        generators = ((255, 0, 0, 1),)
        matrix = [[(x + y) % modulus for x, y in zip(a, b)]
                  for a, b in zip(identity, dual(generators[0], modulus))]

    rhs = [0] * 5
    bit_rows = []
    for i, g in enumerate(generators):
        before, after = [0] * (5 * i), [0] * (5 * (len(generators) - i - 1))
        for j, row in enumerate(identity):
            matrix.append(before + [64*x for x in row] + after)
            rhs.append(64 * quartic_phase(g) if j == 3 else 0)
        for row, value in zip(PROJECTIONS, reference[tuple(x % 32 for x in g)]):
            matrix.append(before + [8*x for x in row] + after)
            bit_rows.append(len(rhs))
            rhs.append(8 * value)

    left, divisors, right = diagonalize(matrix, modulus)
    allowed = set()
    for pattern in range(1 << len(bit_rows)):
        target = rhs.copy()
        for bit, row in enumerate(bit_rows):
            target[row] += 128 * ((pattern >> bit) & 1)
        transformed = [dot(row, target) % modulus for row in left]
        if any(value % divisor for value, divisor in zip(transformed, divisors)):
            continue
        diagonal_solution = [transformed[i] // divisors[i] for i in range(len(right))]
        solution = [dot(row, diagonal_solution) % modulus for row in right]
        assert all((dot(row, solution) - value) % modulus == 0
                   for row, value in zip(matrix, target))
        allowed.add(pattern)
    return allowed


def parity(value):
    return value.bit_count() & 1


def binary_rref(rows, width):
    rows = list(rows)
    pivots = []
    for column in range(width):
        rank = len(pivots)
        pivot = next((i for i in range(rank, len(rows)) if rows[i] & (1 << column)), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i] & (1 << column):
                rows[i] ^= rows[rank]
        pivots.append(column)
    assert not any(rows[len(pivots):]), "inconsistent binary system"
    return list(zip(pivots, rows))


def binary_solutions(basis, width):
    free = sorted(set(range(width)) - {column for column, _ in basis})
    for bits in product((0, 1), repeat=len(free)):
        seed = sum(bit << column for bit, column in zip(bits, free))
        yield seed | sum(parity(row & (seed | (1 << width))) << column for column, row in basis)


def valuation_unit(value, prime):
    numerator, denominator = Fraction(value).as_integer_ratio()
    order = 0
    while numerator % prime == 0:
        numerator //= prime
        order += 1
    while denominator % prime == 0:
        denominator //= prime
        order -= 1
    return order, Fraction(numerator, denominator)


def unit_residue(unit, modulus):
    return unit.numerator * pow(unit.denominator, -1, modulus) % modulus


def local_character(value, p):
    if not p:
        return (int(value < 0),)
    order, unit = valuation_unit(value, p)
    cusp_order, cusp_unit = valuation_unit(ODD_PLACES[p][1], p)
    assert cusp_order == 1
    residue = unit_residue(unit / cusp_unit**order, p)
    # Parity of the tame residue logarithm is its quadratic character.
    return (int(pow(residue, (p - 1) // 2, p) == p - 1), order % 2)


def localized_column(value, p, coordinate):
    return sum(bit << (coordinate + 5*k) for k, bit in enumerate(local_character(value, p)))


def global_patterns(reference):
    constraints = []
    local_tests = []
    expected_sizes = (32, 32, 32, 64, 32, 4)
    for p, expected in zip(PLACES, expected_sizes):
        allowed = local_patterns(p, 1, reference)
        if p:
            allowed |= local_patterns(p, 3, reference)
        width = 10 if p else 5
        anchor = min(allowed)
        direction_rows = binary_rref((x ^ anchor for x in allowed), width)
        assert len(allowed) == expected == 2**len(direction_rows)
        local_equations = [(mask, parity(mask & anchor))
                           for mask in binary_solutions(direction_rows, width) if mask]
        assert allowed == {x for x in range(1 << width)
                           if all(parity(mask & x) == rhs for mask, rhs in local_equations)}
        columns = [localized_column(u, p, j) for j in range(5) for u in U]
        for mask, rhs in local_equations:
            constraints.append((rhs << 35) | sum(parity(mask & col) << j
                                                 for j, col in enumerate(columns)))
        local_tests.append((columns, allowed))
        print(f"Place {p or 'real'}: {len(allowed)} exact affine patterns")

    basis = binary_rref(constraints, 35)
    solutions = tuple(binary_solutions(basis, 35))
    assert len(basis) == 26 and len(solutions) == 512
    for solution in solutions:
        for columns, allowed in local_tests:
            localized = 0
            for j, column in enumerate(columns):
                if solution & (1 << j):
                    localized ^= column
            assert localized in allowed
    print(f"Global rank {len(basis)}, {len(solutions)} necessary assignments")
    return basis, solutions


def hilbert_two(a, b):
    v, x = valuation_unit(a, 2)
    w, y = valuation_unit(b, 2)
    x, y = unit_residue(x, 8), unit_residue(y, 8)
    return (((x - 1) // 2) * ((y - 1) // 2) + v * ((y*y - 1) // 8) +
            w * ((x*x - 1) // 8)) % 2


def squareclass(mask):
    return prod(u for j, u in enumerate(U) if mask & (1 << j))


def check_dyadic(reference, basis, solutions):
    ell = sum(hilbert_two(u, mark) << (7*j + i) for j, mark in ((0, -10), (2, -5), (3, 10))
              for i, u in enumerate(U))
    remainder = ell
    for column, row in basis:
        if remainder & (1 << column):
            remainder ^= row
    assert ell == 0x9D5C01B and remainder == 0
    assert hilbert_two(2, -5) == hilbert_two(2, 10) == 1
    print(f"b/2 character mask {ell:#x}, affine remainder {remainder:#x}")

    affine_generators = ((-1, 0, 0), (5, 1, 0), (1, 2, 0), (1, 0, 1))
    counts = Counter()
    for scale in (1, 3):
        matrices = [marked((chi, 2*(c2 + 85*c5), 0, 1), SWAP, scale, 32)
                    for chi, c2, c5 in affine_generators]
        assert all(quartic_phase(g) == 0 and low_projections(g) == (0,) * 5 for g in matrices)
        columns = tuple(zip(*(reference[g] for g in matrices)))
        classes = []
        for values in columns:
            negative, two, even, five = (x // 16 for x in values)
            assert not even
            classes.append((-1)**negative * 2**two * 5**five)
        assert classes == [1, 1, 2, 2, 2]
        print(f"Dyadic frame {scale}: reference squareclasses {classes}")
        for solution in solutions:
            a, b, c, d1, _ = (r * squareclass((solution >> (7*j)) & 127)
                              for j, r in enumerate(classes))
            eta = hilbert_two(a, 10) ^ hilbert_two(d1, 10)
            h = hilbert_two(a, -1) ^ hilbert_two(c, -5)
            counts[(h ^ eta, hilbert_two(b, 2))] += 1
    assert counts == {(0, 0): 512, (0, 1): 512}
    print("Necessary (b/2, d/2) counts:", dict(sorted(counts.items())))


def pair_mask(a, b):
    def mask(value):
        return sum((int(value < 0) if u == -1 else valuation_unit(value, u)[0] % 2) << j
                   for j, u in enumerate(U))

    return mask(a) | (mask(b) << 7)


def check_i5(solutions):
    norms = ((1, -1190), (-34, 1), (1, -714), (-510, 1))
    torsion = ((-1, 1), (1, -1), (25585, 1), (1, 1290), (1290, 25585))
    norm_rows = [pair_mask(*pair) for pair in norms]
    torsion_rows = [pair_mask(*pair) for pair in torsion]
    base = pair_mask(2, 15)
    expected = {}
    for bits in product((0, 1), repeat=9):
        pair = base
        for bit, direction in zip(bits, norm_rows + torsion_rows):
            if bit:
                pair ^= direction
        assert pair not in expected
        expected[pair] = bits[0] ^ bits[1]  # A210 strict-714 functional on I5.

    calculated = {}
    for solution in solutions:
        pair = solution >> 21
        assert pair not in calculated
        calculated[pair] = hilbert_two(squareclass((solution >> 7) & 127), 2)
    assert expected == calculated and calculated[base] == 0 and base == 1538
    print(f"Odd projection: {len(calculated)} distinct pairs in (2,15)+I5, "
          "d/2 = C1+C2 on the translated pair")


if __name__ == "__main__":
    ref = reference_cochains()
    global_basis, global_solutions = global_patterns(ref)
    check_dyadic(ref, global_basis, global_solutions)
    check_i5(global_solutions)
