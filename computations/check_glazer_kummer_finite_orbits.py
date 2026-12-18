#!/usr/bin/env python3
"""Small exact control for the finite Kummer orbit proof; no dependencies."""
from itertools import product
from math import comb

MOD = 2**50

def simplex(n, d):
    if n == 0:
        yield ()
    else:
        for j in range(d + 1):
            for rest in simplex(n - 1, d - j):
                yield (j, *rest)

def orbit_row(b, a2, d, w):
    x, *z = w
    f = (x * (x+1)) // 2
    v = [a * f + sum(u * row[j] for u, row in zip(z, b))
         for j, a in enumerate(a2)]
    ans = []
    for e in simplex(len(v)+1, d):
        p = 1
        for p0, e0 in zip([1+2*x, *v], e):
            p *= p0**e0
        ans.append(p)
    return ans

def delta_row(b, a2, d, beta):
    ans = [0] * comb(d + len(a2) + 1, len(a2) + 1)
    for t in product(*(range(k+1) for k in beta)):
        f = 1
        for bi, ti in zip(beta, t):
            f *= comb(bi, ti) * (-1)**(bi-ti)
        for j, u in enumerate(orbit_row(b, a2, d, t)):
            ans[j] += f * u
    return ans

def order(x):
    return 50 if x == 0 else (x & -x).bit_length() - 1

def smith_mod(rows):
    a = [[v % MOD for v in row] for row in rows]
    result = []
    m, n = len(a), len(a[0])
    for i in range(min(m, n)):
        e, u, v = min((order(a[j][k]), j, k) for j in range(i, m)
                      for k in range(i, n))
        if e == 50:
            break
        a[i], a[u] = a[u], a[i]
        for row in a:
            row[i], row[v] = row[v], row[i]
        inverse_odd_part = pow(a[i][i] >> e, -1, MOD)
        for row in a[i+1:]:
            factor = (row[i] >> e) * inverse_odd_part % MOD
            for j in range(i, n):
                row[j] = (row[j] - factor * a[i][j]) % MOD
            assert row[i] == 0
        result.append(e)
    return result

cases = [
    ("independent", [[1, 0], [0, 1]], [0, 0], (1, 8, 27)),
    ("prime 2", [[2, 0], [0, 1]], [1, 0], (1, 9, 31)),
    ("coupled", [[2, 4], [2, 1]], [1, 2], (1, 9, 31)),
    ("rank one", [[4, 4], [2, 2]], [2, 2], (2, 10, 26)),
    ("invisible", [[2, 0], [1, 0], [0, 1]], [1, 0], (1, 8, 27)),
]

def main():
    count = 0
    for name, b, a2, expected_totals in cases:
        n = len(b)+1
        for d in range(4):
            control = [t for t in simplex(n, 2*d) if t[0]+2*sum(t[1:]) <= 2*d]
            extended = list(simplex(n, 2*d+2))
            profiles = [
                smith_mod([delta_row(b, a2, d, w) for w in control]),
                smith_mod([orbit_row(b, a2, d, w) for w in control]),
                smith_mod([orbit_row(b, a2, d, w) for w in extended]),
            ]
            assert profiles[0] == profiles[1] == profiles[2], (name, d, profiles)
            if d:
                assert sum(profiles[0]) == expected_totals[d-1], (name, d)
            count += 1
    print(f"exact profiles: {count} comparisons, modulo 2**50")

if __name__ == "__main__":
    main()
