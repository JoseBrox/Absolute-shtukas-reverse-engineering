"""Exact finite checks for IR74b, using only the Python standard library.

The character on units modulo 5 sends 2 to i.  We represent a Gaussian
rational by a pair of fractions, and use the real form for elimination.
"""
from functools import lru_cache
from fractions import Fraction as Q
from math import isqrt


def atanh2(y, size):
    return sum(2 * y ** (2 * j + 1) / (2 * j + 1) for j in range(size))


@lru_cache(None)
def dyadic(p):
    k = p.bit_length() - 1
    m = k + 2
    y = Q(p - 2**k, p + 2**k)
    a = k * atanh2(Q(1, 3), m) + atanh2(y, m)
    l = Q(int(2**m * a), 2**m)
    # A second, narrower interval for the true log by positive series.
    lo = k * atanh2(Q(1, 3), m+4) + atanh2(y, m+4)
    hi = lo + Q(k + 1, 9 ** (m+4))
    assert 0 < l <= lo < hi < l + Q(1, p)
    return l


def prime_powers(limit):
    marked = set()
    for p in range(2, limit+1):
        if p in marked:
            continue
        marked.update(range(p*p, limit+1, p))
        n = p
        while n <= limit:
            yield n, p
            n *= p


def character(n, order):
    if order == 1:
        return (1, 0)
    return [(0, 0), (1, 0), (0, 1), (0, -1), (-1, 0)][n % 5]


def coeff(n, p, order):
    # Local orientations in Q(zeta_5), by residue lines.
    # At p=5 all four exponents match and the sole residue degree is 1.
    # Otherwise the sum of the residue degrees is 4.
    degree_sum = 1 if p == 5 else 4
    matches = [h for h in range(1, 5) if p == 5 or (n-h) % 5 == 0]
    value = tuple(Q(sum(character(h, order)[j] for h in matches)
                    * degree_sum, 4) for j in (0, 1))
    assert value == character(n, order)
    return value


def positive_definite(mat):
    a = [list(row) for row in mat]
    d = len(a)
    for k in range(d):
        assert a[k][k] > 0
        for i in range(k+1, d):
            q = a[i][k] / a[k][k]
            for j in range(k+1, d):
                a[i][j] -= q * a[k][j]


def run(order, nmax):
    b = int(order == 1)
    conductor = 1 if b else 5
    C = 128 + 3 * (conductor - 1).bit_length()
    sites = [2 ** (j-isqrt(j)) * 3 ** isqrt(j) for j in range(nmax+1)]
    powers = list(prime_powers(2 * sites[-1]**2))
    table = {n: (dyadic(p), coeff(n, p, order)) for n, p in powers}

    @lru_cache(None)
    def B(r):
        if r < 1:
            re, im = B(1/r)
            return re, -im
        re, im = Q(9, 16) * b * (r + 1/r), Q(0)
        for n, (l, (a, c)) in table.items():
            if not r*r/2 <= n <= 2*r*r:
                continue
            if n <= r*r:
                u = n/r**3 - r**3/(8*n**2)
                z = n/(r*r)
            else:
                u = r**3/(n*n) - n/(8*r**3)
                z = r*r/n
            assert u >= 0 and n*u*u == z**3 + 1/(64*z**3) - Q(1, 4)
            re -= l*a*u
            im -= l*c*u
        return re, im

    assert B(Q(1)) == (Q(9, 8) * b, 0)
    choices = []
    for N in range(1, nmax+1):
        def square(m):
            x, y = B(Q(m))
            return x*x + y*y
        peak = max(range(1, 2**N+1), key=square)
        choices.append(peak)
        R = sites[:N+1] + [peak]
        d = len(R)
        A = [[Q(0) for _ in range(2*d)] for _ in range(2*d)]
        for i, x in enumerate(R):
            for j, y in enumerate(R):
                u, v = B(Q(x, y))
                A[i][j] = A[i+d][j+d] = u + (C if i == j else 0)
                A[i+d][j], A[i][j+d] = v, -v
        assert A == [list(row) for row in zip(*A)]
        positive_definite(A)
    if not b:
        assert any(B(Q(m))[1] for m in choices)
    print("order", order, "prime powers", len(table), "maximizers", choices,
          "positive definite through N =", nmax)


if __name__ == "__main__":
    run(1, 4)
    run(4, 4)
