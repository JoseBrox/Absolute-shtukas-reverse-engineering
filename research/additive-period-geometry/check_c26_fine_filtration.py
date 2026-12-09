"""Intersect the exact primal lifting spaces with the residual fine conditions."""
from check_c26_primal import LAMBDA, ONE_MINUS, UNITS, bits, equations, fine_col, rref


def squareclass(d):
    return bits(d < 0 if prime == -1 else d % prime == 0 for prime in UNITS)


def kernel(rows, width):
    reduced = rref(rows)
    pivots = [(row & -row).bit_length() - 1 for row in reduced]
    return [
        (1 << i) | sum(1 << p for p, row in zip(pivots, reduced) if row & (1 << i))
        for i in range(width) if i not in pivots
    ]


def intersection_dimension(left, right):
    return len(rref(left)) + len(rref(right)) - len(rref(left + right))


def calculate():
    columns = [fine_col(j, d, False) for j in range(5) for d in UNITS]
    fine = kernel(equations(columns), 35)
    extreme = kernel([0x314E, 0x0030, 0x0E00], 14)
    extreme = [(v & 127) | ((v >> 7) << 28) for v in extreme]
    invariant = [squareclass(-1) << (7*j) for j in (0, 2, 4)]
    invariant += [squareclass(ONE_MINUS) | (squareclass(LAMBDA) << 14),
                  (squareclass(ONE_MINUS) << 14) | (squareclass(LAMBDA) << 28)]
    j2 = [1 << i for j in (0, 2, 4) for i in range(7*j, 7*j + 7)]
    j3 = [1 << i for j in (0, 4) for i in range(7*j, 7*j + 7)]
    j3 += [squareclass(d) << 14 for d in (-1, 15, 714, 86)]
    j4 = rref(extreme + invariant + [squareclass(2) | (squareclass(15) << 14)])
    assert [len(rref(J)) for J in (j2, j3, j4)] == [21, 18, 15]
    assert len(fine) == 9 and intersection_dimension(invariant, fine) == 5
    assert [intersection_dimension(J, fine) for J in (j2, j3, j4)] == [9, 9, 7]
    witnesses = [squareclass(7), (squareclass(15) << 14) | (squareclass(15) << 28)]
    assert intersection_dimension(witnesses, fine) == 2
    assert intersection_dimension(witnesses, j4) == 0
    dual_columns = [fine_col(j, d, True) for j in range(5) for d in UNITS]
    dual_fine = kernel(equations(dual_columns), 35)
    odd = [1 << i for j in (1, 3) for i in range(7*j, 7*j + 7)]
    dual_i2 = odd + [squareclass(10) << 28]
    # CB73 rows l5(d1*d3), l17(d1), and v7(d3)+v17(d3).
    dual_i3 = [((v & 127) << 7) | ((v >> 7) << 21)
               for v in kernel([126 | (126 << 7), 28, 48 << 7], 14)]
    # A175's five integral directions and four independently certified norm lifts.
    pairs = [(-1, 1), (1, -1), (ONE_MINUS, 1), (1, LAMBDA),
             (LAMBDA, ONE_MINUS), (1, -1190), (-34, 1), (1, -714), (-510, 1)]
    dual_i4 = [(squareclass(a) << 7) | (squareclass(b) << 21) for a, b in pairs]
    assert len(rref(dual_i4)) == 9
    assert intersection_dimension(dual_i4, dual_fine) == 8
    dual_witness = (squareclass(17) << 7) | (squareclass(17) << 21)
    assert [intersection_dimension(J, dual_fine) for J in (dual_i2, dual_i3)] == [9, 8]
    assert intersection_dimension([dual_witness], dual_fine) == 1
    assert intersection_dimension([dual_witness], dual_i3) == 0
    return (9, 9, 7)


if __name__ == "__main__":
    print("Fine preimage dimensions at mod 4, 8, 16:", *calculate())
    print("Two independent primal order-eight-layer boundaries and one dual order-four-layer boundary verified.")
