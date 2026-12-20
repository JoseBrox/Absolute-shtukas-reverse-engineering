"""Finite checks for AP-006.2, equations (9) and (12).

Run with Python 3 and SymPy 1.14. All length computations use Smith form.
The examples test the estimates and include maps with genuine torsion.
"""

from fractions import Fraction
from random import Random

from sympy import Matrix, ZZ, diag, eye, zeros
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp


def smith(matrix):
    source = DomainMatrix.from_Matrix(matrix).convert_to(ZZ)
    diagonal, left, right = (a.to_Matrix() for a in smith_normal_decomp(source))
    assert left * matrix * right == diagonal
    entries = [int(abs(diagonal[i, i])) for i in range(min(matrix.shape))]
    return left, right, [d for d in entries if d]


def valuation(value, prime):
    assert value
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def saturated_image(matrix):
    if not matrix.cols:
        return matrix
    left, _, entries = smith(matrix)
    return left.inv()[:, :len(entries)]


def integral_kernel(matrix):
    _, right, entries = smith(matrix)
    return right[:, len(entries):]


def modular_kernel(matrix, prime, depth):
    _, right, entries = smith(matrix)
    factors = [prime ** max(0, depth - valuation(d, prime)) for d in entries]
    return right * diag(*(factors + [1] * (matrix.cols - len(entries))))


def exponents(matrix, prime):
    if not matrix.cols:
        return []
    return [valuation(d, prime) for d in smith(matrix)[2]]


def length(matrix, prime, depth):
    return sum(max(depth - d, 0) for d in exponents(matrix, prime))


def sample(rng, rows, columns, prime, bound):
    return Matrix(rows, columns, lambda i, j:
                  rng.randrange(-4, 5) * prime ** rng.randrange(bound + 1))


def errors(a, b, prime, n, t):
    image = a.col_join(b)
    true = saturated_image(b * integral_kernel(a))
    equation = image.row_join(zeros(a.rows, b.rows).col_join(-prime ** n * eye(b.rows)))
    approx = modular_kernel(equation, prime, 2 * n)[a.cols:, :]
    joined = length(true.row_join(approx), prime, t)
    missing = joined - length(approx, prime, t)
    excess = joined - length(true, prime, t)
    assert 0 <= missing <= Fraction(t, n + t) * sum(exponents(image, prime))
    assert 0 <= excess <= Fraction(t, n) * sum(exponents(a, prime))
    return missing, excess


def check_precision(rng):
    count = missed = extra = both = 0
    for _ in range(310):
        p = rng.choice([2, 3, 5, 7])
        r, s, d = rng.randint(1, 3), rng.randint(1, 4), rng.randint(1, 6)
        a = sample(rng, r, d, p, 6)
        b = sample(rng, s, d, p, 6)
        if rng.randrange(4) == 0:
            a[-1, :] = zeros(1, d)
        if d > 1 and rng.randrange(3) == 0:
            a[:, -1] = a[:, 0]
        for n in (1, 2, 4, 8):
            for t in sorted({1, n, (n + 1) // 2}):
                loss, gain = errors(a, b, p, n, t)
                count += 1
                missed += loss > 0
                extra += gain > 0
                both += bool(loss * gain)
    print(f"Precision tests {count}, missing {missed}, excess {extra}, both {both}")
    for p in (2, 3):
        for n in (1, 3, 6):
            for t in range(1, n + 1):
                assert errors(zeros(1), p ** (n + t) * eye(1), p, n, t) == (t, 0)
                assert errors(p ** n * eye(1), eye(1), p, n, t) == (0, t)


def check_bands(rng):
    count = positive = strict = 0
    for _ in range(200):
        p = rng.choice([2, 3, 5])
        m = rng.randint(1, 4)
        blocks = [sample(rng, m, rng.randint(1, 3), p, 4)
                  for _ in range(rng.randint(1, 6))] + [eye(m)]
        hull = zeros(m, 0)
        ranks, factors = [], []
        for matrix in blocks:
            enlarged = hull.row_join(matrix)
            factors.append(exponents(enlarged, p))
            hull = saturated_image(enlarged)
            ranks.append(hull.cols)
        total = sum(map(sum, factors))
        for times in ([rng.randrange(6) for _ in blocks], [1] * len(blocks),
                      [12] * len(blocks)):
            if not sum(times):
                continue
            shift, image = 0, zeros(m, 0)
            for duration, matrix in zip(times, blocks):
                image = image.row_join(p ** shift * matrix)
                shift += duration
            size = sum(t * r for t, r in zip(times, ranks))
            loss = size - length(image, p, shift)
            lower = sum(min(t, v) for t, row in zip(times, factors) for v in row)
            assert lower <= loss <= total
            count += 1
            strict += lower < loss < total
            positive += loss > 0
    print(f"Band tests {count}, positive {positive}, strict on both sides {strict}")


if __name__ == "__main__":
    generator = Random(620126)
    check_precision(generator)
    check_bands(generator)
