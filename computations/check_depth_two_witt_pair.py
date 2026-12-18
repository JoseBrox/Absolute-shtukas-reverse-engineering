"""Exact finite control of the shallow two-center Witt jet formula."""
from itertools import product
from functools import lru_cache
from math import comb

def mul(a, b, p):
    n = len(a)
    return tuple(sum(a[i] * b[j - i] for i in range(j + 1)) % p for j in range(n))

@lru_cache(None)
def jet(p, a, b, i, j, carry=True):
    one = (1,) + (0,) * (p - 1)
    x = (a, 1) + (0,) * (p - 2)
    y = (b,) + tuple((-(comb(p, l) // p) * a ** (p - l)) % p
                    if carry else 0 for l in range(1, p))
    out = one
    for factor, exponent in ((x, i), (y, j)):
        for _ in range(exponent):
            out = mul(out, factor, p)
    return out

def rank(rows, p):
    rows = [list(row) for row in rows]
    r = 0
    for c in range(len(rows[0])):
        j = next((j for j in range(r, len(rows)) if rows[j][c] % p), None)
        if j is None:
            continue
        rows[j], rows[r] = rows[r], rows[j]
        inv = pow(rows[r][c], -1, p)
        for i in range(r + 1, len(rows)):
            q = rows[i][c] * inv % p
            rows[i] = [(a - q * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
    return r

def test(p, a, b, r, s, d, carry=True):
    terms = [(i, j) for j in range(d // p + 1) for i in range(d - p * j + 1)]
    rows = [[jet(p, c, e, i, j, carry)[order] for i, j in terms]
            for c, e, n in ((0, 0, r), (a, b, s)) for order in range(n)]
    return rank(rows, p), len(terms)

if __name__ == "__main__":
    checks = 0
    for p in (2, 3, 5, 7):
        for a, b, r, s, d in product(sorted({1, p - 1}), range(2),
                                      range(1, p + 1), range(1, p + 1), range(2 * p + 1)):
            actual, ambient = test(p, a, b, r, s, d)
            assert actual == min(r + s, ambient), (p, a, b, r, s, d)
            checks += 1
    assert test(3, 1, 0, 3, 3, 3)[0] == 5
    assert test(3, 1, 0, 3, 3, 3, False)[0] == 4
    print(f"{checks} exact two-center cases and the carry-drop control passed.")
