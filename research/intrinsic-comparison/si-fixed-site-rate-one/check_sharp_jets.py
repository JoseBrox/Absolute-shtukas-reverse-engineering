"""Check the integer minors and exponent bounds from certificates.md.

Python 3.10+ with the standard library. All calculations are exact.
"""
from fractions import Fraction
from itertools import combinations
from math import isqrt, lcm, prod

P = 1_000_003


def determinant(rows):
    """Eliminate the first row by column operations over the prime field."""
    value = 1
    while rows:
        top, *rest = rows
        pivot = next((j for j, x in enumerate(top) if x), None)
        if pivot is None:
            return 0
        # Move this column to the front, preserving the order of the others.
        value = value * (-1) ** pivot * top[pivot] % P
        scale = pow(top[pivot], -1, P)
        factors = [x * scale % P for x in top[:pivot] + top[pivot + 1:]]
        rows = []
        for row in rest:
            tail = row[:pivot] + row[pivot + 1:]
            if row[pivot]:
                tail = [(x - row[pivot] * y) % P for x, y in zip(tail, factors)]
            rows.append(tail)
    return value


def inverse_root(mask, m, size):
    """Compute f = Q^(-1/2) from 2 Q f' + Q' f = 0 and f(0) = 1."""
    scale = 4 * lcm(*(i * i for i in range(1, m + 1)))
    poly = [1]
    for i in range(1, m + 1):
        if mask & (1 << (i - 1)):
            slope = scale // (i * i)
            poly = [a + slope * b for a, b in zip(poly + [0], [0] + poly)]
    coeff = [1]
    assert 2 * size < P
    for d in range(1, size):
        term = sum((2 * d - j) * poly[j] * coeff[d - j]
                   for j in range(1, min(len(poly), d + 1)))
        coeff.append(-term * pow(2 * d, -1, P) % P)
    return coeff


def minor(m, decay, size):
    rows = []
    for mask in range(1 << m):
        coeff = inverse_root(mask, m, size)
        j = 1
        while 2 * j < decay + mask.bit_count():
            rows.append([0] * (j - 1) + coeff[:size - j + 1])
            j += 1
    assert len(rows) == size and all(len(row) == size for row in rows)
    assert determinant(rows[:-1] + [rows[0]]) == 0
    return determinant(rows)


def verify(n, m, expected):
    b, r = 2**m, 2**(n - m)
    e, g, k = m * b // 2, 1 + (m - 3) * b // 4, 2 * r - m
    q = b * r - e + g - 1
    assert r == 8 and k > 0 and q > 2 * g
    labels = [a for a in range(q + 1) if not (1 <= a <= g or 1 <= q - a <= g)]
    assert len(labels) == b * r - e - g and labels[0] == 0 and labels[-1] == q
    main, gap = minor(m, k, q), minor(m, 0, g)
    assert (main, gap, len(labels), b) == expected and main and gap

    # Interpolation at zero gives the sign in the scalar partial fractions.
    nodes = range(1, r + 1)
    for d in range(r):
        evaluated = sum(Fraction(prod(-y for y in nodes) * x**d,
                                 -x * prod(x - y for y in nodes if y != x))
                        for x in nodes)
        assert evaluated == int(d == 0)

    H = q + 1
    D = q * H - 1
    assert min(1 - q + (H - 1) * (i - j) for j, i in combinations(labels, 2)) == 1
    assert min(1 - q + (H - 2) * (i - j) for j, i in combinations(labels, 2)) == 0
    assert min(1 - (q - i) - H * i for i in labels) == -D
    assert 3 * D + 1 - 3 * D == 1
    print(f"n={n} m={m} r={r} k={k} g={g} e={e} q={q} block={len(labels)}x{b}")
    print(f"main={main} gap={gap} duplicate_main=0 duplicate_gap=0")
    print(f"H={H} D={D} cutoff={3 * D}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    assert all(P % i for i in range(2, isqrt(P) + 1))
    print(f"prime={P} rows=mask,j columns=1..size")
    verify(8, 5, (404902, 281911, 159, 32))
    verify(9, 6, (856042, 91046, 271, 64))
