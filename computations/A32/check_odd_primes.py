"""Finite comparison of the moment and elementary bases; Python 3 standard library."""
from math import factorial


def pval_unit(x, p):
    s = 0
    while x % p == 0:
        s += 1
        x //= p
    return s, x


def primitive_matrix(p, k, D, eta, closed):
    size = k + 1
    modulus = p ** size
    result = []
    for j in range(size):
        row_factor = (-1) ** (j + 1) * (factorial(k) // factorial(k - j)) * D ** j
        row = []
        for n in range(1, size + 1):
            if closed:
                value = pow(n, -j, modulus)
                if n == 1:
                    value += p ** (p - 2 - j) * pow(eta, p - 1, modulus)
            else:
                value = 0
                ell = 1
                while (ell - 1) * (n * (p - 1) - (j + 1)) < size * (p - 1):
                    h, unit = pval_unit(ell, p)
                    order = n * (ell - 1) - (j + 1) * h
                    if order < size:
                        value += p ** order * pow(eta, n * ell, modulus) * pow(unit, -j - 1, modulus)
                    ell += 1
                value *= pow(n, -j, modulus)
            row.append(row_factor * value % modulus)
        result.append(row)
    return result


def check_containment(source, target, p):
    size = len(source)
    modulus = p ** size
    matrix = [target[i][:] + source[i][:] for i in range(size)]
    for i in range(size):
        k = next(k for k in range(i, size) if matrix[k][i] % p)
        matrix[k], matrix[i] = matrix[i], matrix[k]
        factor = pow(matrix[i][i], -1, modulus)
        matrix[i] = [v * factor % modulus for v in matrix[i]]
        for j in range(size):
            if j != i:
                factor = matrix[j][i]
                matrix[j] = [(x - factor * y) % modulus for x, y in zip(matrix[j], matrix[i])]
    for i, row in enumerate(matrix):
        for j, coefficient in enumerate(row[size:]):
            if i > j:
                assert coefficient % p ** (i - j) == 0


def check():
    matrices = 0
    terms = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        for k in sorted({1, 2, min(p - 3, 4), p - 3}):
            for D in (1, 2, 2 * p + 1):
                for eta in (1, 1 + p, 1 + 3 * p + 2 * p ** 2):
                    exact = primitive_matrix(p, k, D, eta, False)
                    simple = primitive_matrix(p, k, D, eta, True)
                    check_containment(exact, simple, p)
                    check_containment(simple, exact, p)
                    matrices += 1
    for k in range(1, 33):
        for i in range(k + 1):
            for j in range(i + 1):
                n = i - j
                for m in range(n + 1):
                    for v in (range(m, i + 1) if m else [0]):
                        for z in (range(n - m, i - v + 1) if m < n else [0]):
                            if v + z <= i:
                                b = j + 1 + m - v
                                assert b >= 1 and b + v + z >= i + 1
                                terms += 1
    print(f"{matrices} pairs of bases, each checked in both directions; {terms} Frobenius divisibility inequalities")


if __name__ == "__main__":
    check()
