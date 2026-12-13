#!/usr/bin/env python3
"""IR49, Section 2. Exact finite-place projection controls, r=2, N=4."""
from itertools import combinations
from math import gcd, lcm, prod
from random import Random


def det(rows):
    a = [list(row) for row in rows]
    n = len(a)
    sign, previous = 1, 1
    for i in range(n - 1):
        if not a[i][i]:
            pivot = next((j for j in range(i + 1, n) if a[j][i]), None)
            if pivot is None:
                return 0
            a[i], a[pivot] = a[pivot], a[i]
            sign *= -1
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                q, r = divmod(a[j][k]*a[i][i] - a[j][i]*a[i][k], previous)
                assert not r
                a[j][k] = q
        previous = a[i][i]
    return sign*a[-1][-1]


def wedge(a, b):
    return [a[i]*b[j] - a[j]*b[i] for i, j in combinations(range(len(a)), 2)]


def project_vector(u, t):
    x, y, z, w = u
    return (x + t*z + t*t*w, t*t*x + y + t*w, t*t*y + z)


def coefficients(w):
    # Coefficients in ascending powers of t of the three projected minors.
    a, b, c, d, e, f = w
    return [[a, c-d, f-e, -b, -c],
            [b, 0, a-f, -d, -e],
            [d, -f, b, -e, a]]


def resultant(f, g):
    return det([[0]*i + h + [0]*(3-i) for h in (f, g) for i in range(4)])


def main():
    columns = [sum(coefficients([int(i == j) for j in range(6)]), [])
               for i in range(6)]
    basis_det = abs(det([row for j, row in enumerate(zip(*columns))
                         if j in (0, 1, 2, 3, 4, 7)]))
    assert basis_det == 1
    test = coefficients([1, 0, 0, 0, 0, 0])
    assert abs(resultant(test[0], test[-1])) == 1

    grid = range(9)
    subsets = list(combinations(grid, 5))
    denominators = [prod(b-a for a, b in combinations(j, 2)) for j in subsets]
    bound = lcm(*denominators)*basis_det
    rng = Random(491)
    passed = common = 0
    for _ in range(1500):
        a, b = ([rng.randint(-90, 90) for _ in range(4)] for _ in range(2))
        w = wedge(a, b)
        content = gcd(*w)
        if not content:
            continue
        w = [v//content for v in w]
        c = coefficients(w)
        res = abs(resultant(c[0], c[-1]))
        if not res:
            continue
        losses = []
        for t in grid:
            projected = [sum(u*t**i for i, u in enumerate(row)) for row in c]
            assert [v*content for v in projected] == wedge(
                project_vector(a, t), project_vector(b, t))
            g = gcd(*projected)
            assert g and res % g == 0
            losses.append(g)
            common += g > 1
        for j, d in zip(subsets, denominators):
            assert (d*basis_det) % gcd(*(losses[i] for i in j)) == 0
        assert (res**4 * bound**(len(grid)-4)) % prod(losses) == 0
        passed += 1
    print("basis determinant", basis_det, "grid", len(grid), "subsets", len(subsets))
    print("planes off resultant", passed, "nonprimitive projections", common)


if __name__ == "__main__":
    main()
