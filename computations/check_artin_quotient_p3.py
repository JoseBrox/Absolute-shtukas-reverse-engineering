#!/usr/bin/env python3
"""Exact finite graph-quotient control at Q_3(zeta_9)/Q_3(zeta_3).

No external packages. Represent Z[zeta_9] by polynomials in Z reduced
modulo Z^6+Z^3+1. Every finite valuation is computed in the uniformizer
pi=Z-1, with v(pi)=1 and v(3)=6. Minors supply independent Smith divisors.
"""

from itertools import combinations, permutations, product
from math import comb

LABELS = (1, 2, 4, 5, 7, 8)
DEGREE = 6
ROOT_ORDER = 9
INFINITY = float("inf")


def valuation_at_three(integer):
    assert integer
    answer = 0
    while integer % 3 == 0:
        integer //= 3
        answer += 1
    return answer


def valuation(coefficients):
    """v_E of a polynomial in Z, input already reduced modulo Z^9-1."""
    coefficients = coefficients[:]
    for j in range(ROOT_ORDER - 1, DEGREE - 1, -1):
        coefficients[j - 3] -= coefficients[j]
        coefficients[j - 6] -= coefficients[j]
    at_pi = [
        sum(coefficients[k] * comb(k, j) for k in range(j, DEGREE))
        for j in range(DEGREE)
    ]
    return min(
        (DEGREE * valuation_at_three(c) + j for j, c in enumerate(at_pi) if c),
        default=INFINITY,
    )


def eval_row(label, powers=range(DEGREE)):
    return [{label * exponent % ROOT_ORDER: 1} for exponent in powers]


def difference_row(first, second):
    row = []
    for column in range(DEGREE):
        a, b = first * column % ROOT_ORDER, second * column % ROOT_ORDER
        row.append({a: 1, b: -1} if a != b else {})
    return row


def determinant_valuation(matrix, rows, columns):
    coefficients = [0] * ROOT_ORDER
    for perm in permutations(range(len(columns))):
        sign = (-1) ** sum(
            perm[i] > perm[j]
            for i in range(len(perm))
            for j in range(i + 1, len(perm))
        )
        entries = [matrix[row][columns[perm[i]]].items() for i, row in enumerate(rows)]
        for terms in product(*entries):
            exponent = sum(e for e, _ in terms) % ROOT_ORDER
            coefficient = sign
            for _, c in terms:
                coefficient *= c
            coefficients[exponent] += coefficient
    return valuation(coefficients)


def smith_orders(matrix):
    minors = [0]
    for size in range(1, min(len(matrix), len(matrix[0])) + 1):
        order = min(
            determinant_valuation(matrix, rows, columns)
            for rows in combinations(range(len(matrix)), size)
            for columns in combinations(range(len(matrix[0])), size)
        )
        if order == INFINITY:
            break
        minors.append(order)
    return tuple(y - x for x, y in zip(minors, minors[1:]))


def image_length(orders, depth):
    return sum(max(0, depth - order) for order in orders)


def main():
    graph = [eval_row(a) for a in LABELS]
    quotient = [eval_row(a, (0, 3)) for a in (1, 2)]
    within = [difference_row(a, b) for a, b in ((4, 1), (7, 1), (5, 2), (8, 2))]
    also_cross = within + [difference_row(2, 1)]

    graph_orders = smith_orders(graph)
    quotient_orders = smith_orders(quotient)
    within_orders = smith_orders(within)
    also_cross_orders = smith_orders(also_cross)
    assert graph_orders == (0, 1, 4, 5, 8, 9)
    assert quotient_orders == (0, 3)
    assert within_orders == (3, 4, 8, 9)
    assert also_cross_orders == (1, 4, 5, 8, 9)

    # The first coordinate of the true quotient is unconstrained and
    # independent of its cross difference; subtract this constant slot.
    defects = tuple(
        image_length(also_cross_orders, n)
        - image_length(within_orders, n)
        - (image_length(quotient_orders, n) - n)
        for n in range(13)
    )
    assert defects == (0, 0, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0)
    print("full graph:", graph_orders)
    print("true quotient graph:", quotient_orders)
    print("within-fibre differences:", within_orders)
    print("including cross difference:", also_cross_orders)
    print("false quotient B-lengths (depth 0..12):", defects)


if __name__ == "__main__":
    main()
