"""Dyadic two-level global cohomology on the Legendre curve at 96/215."""

FINITE = [2, 3, 5, 7, 17, 43]
PLACES = FINITE + ["real"]
UNITS = [-1] + FINITE
WEIGHT = 4
LAMBDA = 2 * 3 * 5 * 43
ONE_MINUS = 7 * 17 * 5 * 43


def unit_part(a, p):
    exponent = 0
    while a % p == 0:
        a //= p
        exponent += 1
    return exponent, a


def hilbert_bit(a, b, p):
    """The additive Hilbert symbol for integer representatives of squareclasses."""
    if p == "real":
        return int(a < 0 and b < 0)
    s, u = unit_part(a, p)
    e, v = unit_part(b, p)
    if p == 2:
        return (((u - 1) // 2) * ((v - 1) // 2)
                + s * ((v * v - 1) // 8) + e * ((u * u - 1) // 8)) % 2
    leg_u = int(pow(u % p, (p - 1) // 2, p) != 1)
    leg_v = int(pow(v % p, (p - 1) // 2, p) != 1)
    return (s * e * ((p - 1) // 2) + e * leg_u + s * leg_v) % 2


def conic_splits(a, b, p):
    """Check all three primitive affine charts of X^2 - a Y^2 - b Z^2 = 0."""
    modulus = 32 if p == 2 else p**3
    squares = {n*n % modulus for n in range(modulus)}
    a_squares = {a*t % modulus for t in squares}
    b_squares = {b*t % modulus for t in squares}
    return (any((1-v) % modulus in a_squares for v in b_squares)
            or any((a+v) % modulus in squares for v in b_squares)
            or any((b+v) % modulus in squares for v in a_squares))


def symbols(a, b):
    bits = [hilbert_bit(a, b, p) for p in PLACES]
    assert sum(bits) % 2 == 0
    return sum(v << i for i, v in enumerate(bits))


def local_squareclass_at_two(u):
    exponent, odd = unit_part(u, 2)
    return (int(odd % 8 in (3, 7)) | ((exponent % 2) << 1)
            | (int(odd % 8 in (3, 5)) << 2))


def rank(columns):
    pivots = {}
    for value in columns:
        while value:
            bit = value.bit_length() - 1
            if bit in pivots:
                value ^= pivots[bit]
            else:
                pivots[bit] = value
                break
    return len(pivots)


def obstruction(position, unit):
    output = [0] * (WEIGHT + 1)
    for row in range(WEIGHT + 1):
        if row % 2 == 0 and row == position:
            output[row] = symbols(-1, unit)
        if row % 2 == 1 and row - 1 == position:
            output[row] = symbols(ONE_MINUS, unit)
        if row % 2 == 1 and row + 1 == position:
            output[row] = symbols(LAMBDA, unit)
    return sum(v << (j * len(PLACES)) for j, v in enumerate(output))


if __name__ == "__main__":
    for a in (-1, LAMBDA, ONE_MINUS):
        for u in UNITS:
            for p in FINITE:
                assert conic_splits(a, u, p) == (hilbert_bit(a, u, p) == 0)
    ranks = rank(obstruction(j, u) for j in range(WEIGHT + 1) for u in UNITS)
    assert ranks == 20
    assert obstruction(4, 2) == obstruction(4, 5)
    assert all(obstruction(j, u) == 0 for j in (1, 3) for u in UNITS)
    columns = [(obstruction(j, u), local_squareclass_at_two(u) << (3*j))
               for j in range(WEIGHT + 1) for u in UNITS]
    local_dimension = 3 * (WEIGHT + 1)
    local_rank = rank((x << local_dimension) | y for x, y in columns) - ranks
    individual_ranks = [rank((x << 3) | ((y >> (3*j)) & 7) for x, y in columns) - ranks
                        for j in range(WEIGHT + 1)]
    assert local_rank == 7 and individual_ranks == [0, 3, 0, 3, 1]
    # In a compatible E[4] basis the derivative transpose of Sym^4(I+2A)
    # has only two nonzero rows. Enumerate fixed reductions independently.
    def fixed(mask):
        v = [(mask >> j) & 1 for j in range(WEIGHT + 1)]
        return all(not (v[j-1] or v[j] or v[j+1]) for j in (1, 3))
    assert [v for v in range(32) if fixed(v)] == [0]
    d = (WEIGHT + 1) * len(UNITS)
    # First-exact-sequence H^0 connecting map has rank five by independence
    # of -1, lambda, 1-lambda (sign and distinct prime divisors).
    print("126 Hilbert symbols checked independently by primitive conic congruences")
    print(f"at 2: reduction image dimension {local_rank}, coordinate ranks {individual_ranks}")
    print(f"log2|F1|={d}; obstruction rank={ranks}; "
          f"log2|im(F2 -> F1)|={d-ranks}; log2|F2|={2*d-ranks-(WEIGHT+1)}")
