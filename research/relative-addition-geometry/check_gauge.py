"""Finite checks for the exterior-coefficient and horizontal transfer formulas."""

from itertools import combinations
from math import gcd, prod


def determinant(matrix):
    if not matrix:
        return 1
    row = matrix[0]
    return sum(
        (-1) ** index * coefficient * determinant(
            [line[:index] + line[index + 1:] for line in matrix[1:]]
        ) for index, coefficient in enumerate(row)
    )


def compound(matrix, degree):
    indices = list(combinations(range(len(matrix)), degree))
    return [[determinant([[matrix[i][j] for j in cols] for i in rows])
             for cols in indices] for rows in indices]


def product(left, right):
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*right)]
            for row in left]


def scaled(matrix, scalar):
    return [[val*scalar for val in row] for row in matrix]


def exact_divide(matrix, divisor):
    assert all(value % divisor == 0 for row in matrix for value in row)
    return [[value//divisor for value in row] for row in matrix]


def smith_factors(matrix):
    determinantal_divisors = [1] + [gcd(*(abs(v) for row in compound(matrix, j)
                                           for v in row))
                                    for j in range(1, len(matrix)+1)]
    return [b//a for a, b in zip(determinantal_divisors, determinantal_divisors[1:])]


def check():
    transfer_cases = 0
    for a in range(-4, 5):
        for b in range(-4, 5):
            f = [[1, 0, a], [0, 1, b], [0, 0, 2]]
            g = [[2, 0, -a], [0, 2, -b], [0, 0, 1]]
            for degree in range(4):
                f_q, g_q = compound(f, degree), compound(g, degree)
                t_f = exact_divide(scaled(g_q, 2), 2**degree)
                t_g = exact_divide(scaled(f_q, 4), 2**degree)
                identity = [[int(i == j) for j in range(len(f_q))] for i in range(len(f_q))]
                assert product(t_f, f_q) == scaled(identity, 2)
                assert product(t_g, g_q) == scaled(identity, 4)
                assert product(t_f, t_g) == scaled(identity, 2**(3-degree))
                assert smith_factors(t_f) == sorted(2 // prod(J) for J in combinations([1, 1, 2], degree))
                assert smith_factors(t_g) == sorted(4 // prod(J) for J in combinations([1, 2, 2], degree))
                transfer_cases += 1
    nygaard_cases = 0
    for degree in range(4):
        weights = [sum(J) for J in combinations([0, 1, 1], degree)]
        for step in range(10):
            for weight in weights:
                expected = max(0, step-weight)
                assert expected == next(s for s in range(step+1) if s+weight >= step)
                nygaard_cases += 1
    print(f'{transfer_cases} exact horizontal matrix cases; {nygaard_cases} lattice exponent cases')


if __name__ == '__main__':
    check()
