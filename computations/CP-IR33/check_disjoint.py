"""Exact finite checks of the disjoint-pole determinant. Standard library only."""
from fractions import Fraction as F
from functools import cache
from math import comb, isqrt, lcm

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


def rank(a, p):
    pivots = {}
    for row in a:
        row = [x % p for x in row]
        for j in sorted(pivots):
            if row[j]:
                row = [(x-row[j]*y) % p for x, y in zip(row, pivots[j])]
        if any(row):
            j = next(i for i, t in enumerate(row) if t)
            c = pow(row[j], -1, p)
            pivots[j] = [(x*c) % p for x in row]
    return len(pivots)


def mask(d, x):
    return int(2*x) * (-1) + (int(2*d*x) & 1)


def weights(Y):
    return [d for d in range(Y, 2*Y+1) if d % 2 == 1]


@cache
def jumps(d):
    return [(F(j, 2*d), (-1)**(j+1)) for j in range(1, d)]


@cache
def nodes(u, d):
    return [(abs(j-x), -h) for x, h in jumps(d) for j in range(1-u, 1+u)]


@cache
def boundary(u, k, d):
    return sum((h*z**(-k) for z, h in nodes(u, d)), F(0))


@cache
def matrix(m, w, s, h, M):
    rows = [(a, r) for a in range(w+1, m+1) for r in range(1, s+1)]
    cols = [(b, l, d) for b in range(1, w+1) for l in range(1, h+1)
            for d in weights(M)]
    cs = [[coeffs(a, r, b, l) for b, l, d in cols] for a, r in rows]
    mat = [[sum(c*boundary(u, k, d) for (u, k), c in coeff.items())
            for coeff, (_, _, d) in zip(cr, cols)] for cr in cs]
    return rows, cols, cs, mat


def check_entry():
    count = moments = 0
    m, w, s, h, M = 5, 2, 7, 3, 5
    rows, cols, cs, mat = matrix(m, w, s, h, M)
    bern = [F(1)]
    for i in range(1, 200):
        bern.append(-sum(comb(i+1, j)*b for j, b in enumerate(bern))/(i+1))
    for p in primes(199):
        if p <= 4*M*m:
            continue
        sp = [t for t in range(1, (p+1)//2) if any(mask(d, F(t,p)) for d in weights(M))]
        ww = {d: [mask(d, F(t, p)) for t in sp] for d in weights(M)}
        H = {(k, d): sum(u*pow(t, -k, p) for u, t in zip(ww[d], sp)) % p
             for d in weights(M) for k in (3, 5, 7)}
        for (k, d), v in H.items():
            assert 2*v % p == mod((2**k-2)*(1-d**k)*bern[p-k]/(p-k), p)
            moments += 1
        es = [[mod(ev(a, r, t, 1), p) for t in sp] for a, r in rows]
        vs = [[u*mod(ev(b, l, t, -1), p) for u, t in zip(ww[d], sp)] for b, l, d in cols]
        for i, cr in enumerate(cs):
            for j, (coeff, (_, _, d)) in enumerate(zip(cr, cols)):
                body = sum(2*c*H[k,d] for (_, k), c in coeff.items() if k >= 3 and k % 2)
                actual = sum(x*y for x, y in zip(es[i], vs[j])) % p
                assert mod(mat[i][j] + body, p) == actual
                count += 1
    return count, moments


def check_scale():
    count = nodes_count = deep = overlaps = opposite = singular_column = determinants = 0
    for m, w, s, h, M in [(5, 2, 5, 3, 5), (9, 1, 4, 2, 9), (8, 3, 4, 2, 7)]:
        rows, cols, cs, mat = matrix(m, w, s, h, M)
        n = min(len(rows), len(cols))
        delta = det([row[:n] for row in mat[:n]])
        assert delta
        for p in primes(4*M*m):
            e = {a:val(lcm(*range(a-w, a+w+1)),p) for a in range(w+1,m+1)}
            f = {b:val(lcm(*range(1,m+b+1)),p) for b in range(1,w+1)}
            lhs = [p**(r*e[a]) for a, r in rows]
            rhs = [p**(l*f[b]) for b, l, d in cols]
            grid = [[v*x*y for v, y in zip(row, rhs)] for row, x in zip(mat, lhs)]
            overlap = any((a-b) % p == 0 or (a+b) % p == 0 for a in e for b in f)
            cost = sum(val(x,p) for x in lhs[:n]+rhs[:n])
            for u, g in {**e,**f}.items():
                assert g >= 0 and p**(g+1) > w
                for d in weights(M):
                    for z, weight in nodes(u, d):
                        a0 = val(z,p)-g
                        if a0 <= 0:
                            continue
                        if u in e:
                            left = [x*z**(-r) if a == u else F(0)
                                    for x, (a, r) in zip(lhs, rows)]
                            right = [y*weight*ev(b, l, z-u, -1) if dd == d else F(0)
                                     for y, (b, l, dd) in zip(rhs, cols)]
                            assert all(val(x,p) >= -s*a0 for x in left)
                            assert all(val(y,p) >= 0 for y in right)
                            cost += s*a0
                            opposite += int(val(2*u,p) > g)
                        else:
                            left = [x*ev(a, r, z-u, 1) for x, (a,r) in zip(lhs,rows)]
                            right = [y*weight*z**(-l) if b == u and dd == d else F(0)
                                     for y, (b, l, dd) in zip(rhs, cols)]
                            assert all(val(x,p) >= 0 for x in left)
                            assert all(val(y,p) >= -h*a0 for y in right)
                            cost += h*a0
                            singular_column += 1
                        for i, x in enumerate(left):
                            for j, y in enumerate(right):
                                grid[i][j] -= x*y
                        nodes_count += 1
                        deep += int(val(z,p) >= 2)
                        overlaps += int(overlap)
            assert all(x.denominator % p for row in grid for x in row)
            assert val(delta,p) >= -cost
            determinants += 1
            count += len(rows)*len(cols)
    return dict(entries=count, nodes=nodes_count, prime_power=deep, overlaps=overlaps,
                opposite_pole_closer=opposite, column_nodes=singular_column,
                determinant_valuations=determinants)


def check_lcm():
    count = 0
    for n in range(1, 145):
        for w in range(1, n+1):
            t = lcm(*range(n-w+1, n+1))
            assert comb(n,w)*lcm(*range(1,w+1)) % t == 0
            count += 1
    return count



def check_difference_rank():
    """Check the rational germs and ranks in the interpolation lemma."""
    count = 0

    def g(a, d, t):
        if a < 0:
            return g(-a, d, -t)
        return sum((h * (1/(t-i-x)+1/(t-i-1+x))
                    for x, h in jumps(d) for i in range(a)), F(0))

    for d in range(3, 16, 2):
        for a in range(-9, 10):
            t = F(43*a+1, 43)
            diff = sum(h * (1/(t+x)+1/(t+1-x)) for x, h in jumps(d))
            assert g(a+1, d, t+1)-g(a, d, t) == diff
            count += 1
            if a > 0:
                for k in range(1, 8):
                    coeff = sum(h * ((a-i-x)**(-k)+(a-i-1+x)**(-k))
                                for x, h in jumps(d) for i in range(a))
                    assert coeff == -boundary(a, k, d)
                    count += 1
    # Test column independence by modular rank for disjoint pole systems.
    prime = 1000003
    assert all(prime % i for i in range(2, isqrt(prime)+1))
    ranks = []
    for L, s, w, h in [(1, 5, 1, 2), (2, 6, 2, 2), (3, 6, 2, 3),
                        (4, 8, 2, 4), (5, 8, 3, 3), (6, 9, 2, 4)]:
        N = w*h
        n = L + (2*(L+1)*(N-1) + 2*L*L*(L+1))//(2*s) + 1
        assert 2*(n-L)*s > 2*(L+1)*(N-1) + 2*L*L*(L+1)
        ds = range(3, 2*L+2, 2)
        mat = []
        for a in range(w+1, w+n+1):
            for r in range(1, s+1):
                row = []
                for b in range(1, w+1):
                    for l in range(1, h+1):
                        co = coeffs(a, r, b, l)
                        for d in ds:
                            value = sum(mod(c, prime)*mod(boundary(u, k, d), prime)
                                        for (u, k), c in co.items())
                            row.append(value % prime)
                mat.append(row)
        assert rank(mat, prime) == L*N
        ranks.append(L*N)
    return dict(germ_checks=count, column_ranks=ranks)


if __name__ == "__main__":
    print("Difference and rank tests", check_difference_rank())
    print("Shifted entries and moments", check_entry())
    print("LCM intervals", check_lcm())
    print("Denominator checks", check_scale())
