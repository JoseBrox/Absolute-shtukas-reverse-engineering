"""Finite checks for the fixed native window determinant. Standard library only."""
from fractions import Fraction as F
from functools import cache
from math import comb, isqrt, lcm

jumps = [(F(1, 6), 1), (F(1, 5), -3), (F(1, 4), 2), (F(1, 3), 3), (F(2, 5), -3)]
ds = (6, 5, 4, 3, F(5, 2))
w = F(3, 20)


def primes(n):
    return [p for p in range(2, n + 1) if all(p % i for i in range(2, isqrt(p) + 1))]


def mod(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def val(x, p):
    def order(n):
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v
    return order(x.numerator) - order(x.denominator) if x else 10**9


def support(p):
    terms = {t: sum(h for x, h in jumps if x * p < t) for t in range(1, p)}
    return {t: u for t, u in terms.items() if u}


def ev(a, r, t, sign):
    return F(1, t + a) ** r + sign * F(1, a - t) ** r


def coeffs(a, r, b, l):
    """Expand only the negative poles. The positive poles follow by oddness."""
    c = {}
    for u, eu in ((a, 1), (-a, (-1) ** r)):
        for v, ov in ((b, 1), (-b, -(-1) ** l)):
            if u == v:
                if u > 0:
                    c[u, r + l] = c.get((u, r + l), 0) + eu * ov
                continue
            for z, k, f, h in ((u, r, v, l), (v, l, u, r)):
                if z > 0:
                    for j in range(k):
                        term = F(eu * ov * (-1) ** j * comb(h + j - 1, j), (f - z) ** (h + j))
                        c[z, k - j] = c.get((z, k - j), 0) + term
    assert sum(co for (_, k), co in c.items() if k == 1) == 0
    return c


@cache
def nodes(a):
    return [(abs(j - x), -h) for x, h in jumps for j in range(1 - a, 1 + a)]


@cache
def boundary(a, k):
    return sum(h / z**k for z, h in nodes(a))


def matrix(n, s):
    idx = [(a, r) for a in range(1, n + 1) for r in range(1, s + 1)]
    cc = [[coeffs(a, r, b, l) for b, l in idx] for a, r in idx]
    mat = [[sum(co * boundary(a, k) for (a, k), co in c.items()) for c in row] for row in cc]
    return idx, cc, mat


def det(mat):
    """Bareiss with row denominators cleared."""
    n = len(mat)
    z = []
    den = 1
    for row in mat:
        d = lcm(*(x.denominator for x in row))
        z.append([int(x * d) for x in row])
        den *= d
    prev = 1
    for i in range(n - 1):
        a = next((t for t in range(i, n) if z[t][i]), None)
        if a is None:
            return F(0)
        if a != i:
            z[i], z[a] = z[a], z[i]
            den = -den
        for t in range(i + 1, n):
            for j in range(i + 1, n):
                num = z[t][j] * z[i][i] - z[t][i] * z[i][j]
                assert num % prev == 0
                z[t][j] = num // prev
        prev = z[i][i]
    return F(z[-1][-1], den)


def check():
    bern = [F(1)]
    for i in range(1, 148):
        bern.append(-sum(comb(i + 1, j) * b for j, b in enumerate(bern)) / (i + 1))
    moments = entries = isolated = determinants = 0
    idx, cc, mat = matrix(3, 7)
    for p in primes(147):
        if p <= 18:
            continue
        sp = support(p)
        sums = {i: sum(h * pow(t, -i, p) for t, h in sp.items()) % p for i in range(1, 15)}
        for i in range(3, 15, 2):
            c = F(6**i - 3**i - 2**i + 1 - 3 * (5**i - 1) + 2 * (4**i - 2**i) + 3 * (3**i - 1), 2)
            assert sums[i] == mod(-c * bern[p - i] / (p - i), p)
            moments += 1
        assert sums[3] == 0
        left = [[mod(ev(a, r, t, 1), p) for t in sp] for a, r in idx]
        right = [[mod(ev(a, r, t, -1), p) for t in sp] for a, r in idx]
        full = []
        for u, row in enumerate(cc):
            out = []
            for v, c in enumerate(row):
                body = sum(co * (1 - (-1) ** k) * sums[k] for (a, k), co in c.items())
                actual = sum(h * m * n for h, m, n in zip(sp.values(), left[u], right[v])) % p
                assert mod(mat[u][v] + body, p) == actual
                out.append(actual)
                entries += 1
            full.append(out)
        d = len(sp)
        if 1 <= d <= len(idx):
            assert mod(det([row[:d] for row in full[:d]]), p)
            determinants += 1
    for m, s in ((2, 7), (3, 6), (4, 5), (5, 4), (7, 3), (12, 2), (16, 1)):
        idx, cc, mat = matrix(m, s)
        d = det(mat)
        assert d != 0
        for p in primes(6 * m):
            if p <= 5 or p * p <= 6 * m:
                continue
            scalings = [p**r if p <= m + a else 1 for a, r in idx]
            h = [[mat[i][j] * u * v for j, v in enumerate(scalings)] for i, u in enumerate(scalings)]
            cost = 2 * sum(val(f, p) for f in scalings)
            for a in range(1, m + 1):
                if p <= m + a:
                    continue
                sing = [(z, h0) for z, h0 in nodes(a) if val(z, p) == 1]
                assert len(sing) == sum(p < d0 * a for d0 in ds)
                cost += 2 * sum(s - j for j in range(min(s, len(sing))))
                for z, h0 in sing:
                    left = [ev(b, r, z - a, 1) * u for (b, r), u in zip(idx, scalings)]
                    right = [ev(b, r, z - a, -1) * u for (b, r), u in zip(idx, scalings)]
                    for i, u in enumerate(left):
                        for j, v in enumerate(right):
                            h[i][j] -= h0 * u * v
                    isolated += 1
            assert all(x.denominator % p for row in h for x in row)
            assert val(d, p) >= -cost
    s = 7
    upper = F(3, 2) * s * (s + 1) + sum((s-j) * F((d-2)**2, d-1) for j,d in enumerate(ds))
    def f(x):
        return (F(s, 3)-w) * x - s - 2 * (1 - F(x, 6) + max(0, 1 - F(x, 5)))
    gain = (f(4) + 2*f(5) + f(6))/2 + (s - 6*w)**2/(2*w)
    assert upper == F(1936, 15) and gain - upper == F(29, 15)
    assert (gain - upper) * w / s**2 == F(29, 4900)
    print(dict(moments=moments, entries_with_body=entries, support_determinants=determinants,
               singular_terms=isolated, density=str((gain - upper)*w/s**2)))


if __name__ == "__main__":
    check()
