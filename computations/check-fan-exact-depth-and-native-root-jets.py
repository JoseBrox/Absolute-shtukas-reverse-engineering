#!/usr/bin/env python3
"""Exact common-integer fan witnesses and native CP113-X root jet controls."""

from itertools import product
from math import isqrt, prod
from random import Random


def v(x, p):
    if not x:
        return float('inf')
    t = 0
    while x % p == 0:
        t += 1
        x //= p
    return t


def primes(n, start):
    out = []
    while len(out) < n:
        start += 1
        if start > 1 and all(start % d for d in range(2, isqrt(start) + 1)):
            out.append(start)
    return out


def crt(residues, ps):
    P = prod(ps)
    return sum(a * (P // p) * pow(P // p, -1, p) for a, p in zip(residues, ps)) % P


def det(a):
    """Independent fraction-free principal determinant."""
    a = [list(row) for row in a]
    n = len(a)
    if n == 0:
        return 1
    old, sign = 1, 1
    for k in range(n - 1):
        if not a[k][k]:
            j = next((j for j in range(k + 1, n) if a[j][k]), None)
            if j is None:
                return 0
            a[k], a[j] = a[j], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = pivot * a[i][j] - a[i][k] * a[k][j]
                assert num % old == 0
                a[i][j] = num // old
            a[i][k] = 0
        old = pivot
    return sign * a[-1][-1]


def fan(m, edge, d, ps=None):
    r = m if edge else m - 1
    classes = [(x if edge else (1,) + x) for x in product((1, -1), repeat=r)]
    if ps is None:
        ps = primes(2**r, 8 * (m + 1)**3)
    assert len(ps) == len(classes)
    P = prod(ps)
    z = [crt(eps, ps) for eps in zip(*classes)]
    h = d // 2
    if d % 2 == 0:
        c = [P**h * zi for zi in z]
        w = -P**h if edge else 0
        beta0 = P**d * (m + int(edge))**2
    else:
        c = [P**(h+1) * zi for zi in z]
        if not edge:
            c[0] = P**h
        w = -P**h if edge else 0
        beta0 = P**(d-1) * (1 + 2 * P * r)
    q0 = [(beta0 - (w-sum(s*x for s, x in zip(sig, c)))**2) // P**d for sig in classes]
    assert all(x % p == 0 for x, p in zip(q0, ps))
    gamma = crt([(1-x//p)*pow(P//p, -1, p) for x, p in zip(q0, ps)], ps)
    beta = beta0 + P**(d+1) * gamma
    measurements = []
    ref = {}
    for phase, sig in enumerate(classes):
        a = [[0] * (m+2) for _ in range(m+2)]
        a[0][0], a[1][1] = m + 1, beta + sum(x*x for x in c)
        a[0][1] = a[1][0] = w
        for i, y in enumerate(c, 2):
            a[0][i] = a[i][0] = a[i][i] = 1
            a[1][i] = a[i][1] = sig[i-2]*y
        for mask in range(1 << (m+2)):
            slots = [j for j in range(m+2) if (mask >> j) & 1]
            D = det([[a[i][j] for j in slots] for i in slots])
            if mask == (1 << (m+2))-1:
                assert D % P**d == 0
                lengths = [v(D, p) for p in ps]
                assert lengths == [d+(j == phase) for j in range(len(ps))]
                p = ps[phase]
                assert (D//P**d) % p**2 == p
                measurements.append(lengths)
            else:
                measured = [(v(D, p), D % p**d) for p in ps]
                if mask in ref:
                    assert measured == ref[mask]
                else:
                    ref[mask] = measured
    assert not any(all(t == d for t in row) for row in measurements)
    assert all(all(t == d for j, t in enumerate(row) if j != i) for i, row in enumerate(measurements))
    return z, gamma


class G:
    """Gaussian integer, supporting only exact operations used here."""
    def __init__(self, a=0, b=0):
        self.a, self.b = a, b

    def __add__(self, y):
        y = y if isinstance(y, G) else G(y)
        return G(self.a+y.a, self.b+y.b)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.a, -self.b)

    def __sub__(self, y):
        return self+-y

    def __mul__(self, y):
        y = y if isinstance(y, G) else G(y)
        return G(self.a*y.a-self.b*y.b, self.a*y.b+self.b*y.a)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = G(1)
        for _ in range(n):
            out = out*self
        return out

    def depth(self):
        return v(self.a*self.a+self.b*self.b, 2)


def gdet(a):
    if not a:
        return G(1)
    return sum((-1)**j*x*gdet([row[:j]+row[j+1:] for row in a[1:]]) for j, x in enumerate(a[0]))


def root(i, j):
    return [int(k == i)-int(k == j) for k in range(1, 5)]


roots = [root(i, j) for i in range(5) for j in range(i+1, 5)]


def pair(a, x, y):
    return sum(a[i][j]*x[i]*y[j] for i in range(len(x)) for j in range(len(y)) if x[i] and y[j])


def partitions(xs):
    if not xs:
        yield []
        return
    x, *tail = xs
    for blocks in partitions(tail):
        yield [[x]] + blocks
        for j in range(len(blocks)):
            yield blocks[:j] + [[x] + blocks[j]] + blocks[j+1:]


def restrict(a, basis):
    return [[G()+pair(a, x, y) for y in basis] for x in basis]


def test_roots():
    p = G(1, 1)
    diag = lambda d: [[G(d if i == j else 0) for j in range(4)] for i in range(4)]
    B = [x for x in partitions(list(range(5)))]
    assert len(B) == 52
    bases = [[root(i, c[0]) for c in blocks for i in c[1:]] for blocks in B]
    rand = Random(4927)
    checks = 0
    for k in range(1, 9):
        N = max(k, 2 + (k+1)//2)
        s = max(0, N-2)
        for _ in range(4):
            a, b = diag(0), diag(0)
            for i in range(4):
                for j in range(i, 4):
                    a[i][j] = a[j][i] = G(rand.randrange(-4, 5), rand.randrange(-4, 5))
                    shift = G(rand.randrange(-4, 5), rand.randrange(-4, 5)) * p**(N if i == j else s)
                    b[i][j] = b[j][i] = a[i][j]+shift
            assert all((pair(a, x, x)-pair(b, x, x)).depth() >= N for x in roots)
            for basis in bases:
                assert (gdet(restrict(a,basis))-gdet(restrict(b,basis))).depth() >= k
                checks += 1
            ten_a = [[a[i//4][j//4]*a[i%4][j%4] for j in range(16)] for i in range(16)]
            ten_b = [[b[i//4][j//4]*b[i%4][j%4] for j in range(16)] for i in range(16)]
            lift = lambda x, y: [i*j for i in x for j in y]
            basis = [lift(roots[0],roots[1]), lift(roots[1],roots[5]), lift(roots[6],roots[1])]
            assert (gdet(restrict(ten_a,basis))-gdet(restrict(ten_b,basis))).depth() >= k
        N -= 1
        s = max(0, N-2)
        a, b = diag(1), diag(1)
        if N < k:
            b[0][0] = a[0][0]+p**N
            basis = [roots[0]]
        else:
            a[0][0] = b[0][0] = a[1][1] = b[1][1] = G(0)
            a[0][1] = a[1][0] = p**(k+s+2)
            b[0][1] = b[1][0] = a[0][1]+p**s
            basis = roots[:2]
        assert all((pair(a,x,x)-pair(b,x,x)).depth() >= N for x in roots)
        assert (gdet(restrict(a,basis))-gdet(restrict(b,basis))).depth() < k
    a, b = diag(1), diag(1)
    b[0][1] = b[1][0] = G(2)
    assert all(abs(pair(a,x,x).a) == abs(pair(b,x,x).a) for x in roots)
    assert [gdet(restrict(c, roots[:2])).a for c in (a,b)] == [1,-3]
    # In Z[sqrt(2)], u=3+2sqrt(2), norm 1; u(20-u)=43+28sqrt(2).
    assert 3**2-2*2**2 == 1 and (3*17+2*2*(-2), 3*(-2)+2*17) == (43,28)
    assert all(x*x % 19 != 2 for x in range(19)) and (43%19,28%19) != (0,0)
    return checks


if __name__ == '__main__':
    setups = 0
    for edge in (False, True):
        for r in range(1, 5):
            for d in range(6):
                fan(r if edge else r+1, edge, d)
                setups += 1
    small_primes = [11,13,17,19,23,29,31,37]
    z, gamma = fan(4, False, 3, small_primes)
    print(f'{setups} common integral fans, {test_roots()} native Gaussian restriction checks; '
          f'd=3 eight-prime witness p={small_primes}, z={z}, gamma={gamma}')
