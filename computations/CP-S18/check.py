"""CP-S18. Independent finite checks. Run with assertions, Python 3.12, stdlib."""
from itertools import product
from math import prod
from struct import iter_unpack, pack


def quadratic():
    for d in range(-5, 6):
        def column(x, v, side):
            terms = ((d, v, 0, 0), (d, 0, -v, 0),
                     (0, v, 0, -1), (0, 0, -v, -1))
            sign = (x == 3) + side*x.bit_count()
            return [a*(-1)**sign for a in terms[x]]

        for a, b, c, e in product(range(2), repeat=4):
            actual = sum(column(x, 1, 0)[2*a+c]*column(y, d, 1)[2*b+e]
                         * (-1)**((x & y).bit_count())
                         for x, y in product(range(4), repeat=2))
            w = a+b+c+e
            assert actual == (0 if w % 2 else 2*d**(2-w//2))
    print("Quadratic descent: 176 coordinates including d = 0")


def stitching():
    # Three directions, transverse binary 2 by 2 blocks. No division in a field.
    def margins(x):
        return (x[0]+x[1], x[2]+x[3], x[0]+x[2], x[1]+x[3])

    words = list(product(range(2), repeat=4))
    labels = {}
    for u, v, w in product(words, repeat=3):
        counts = [0]*12
        for i, j, k in product(range(2), repeat=3):
            a, b, c = u[2*j+k], v[2*i+k], w[2*i+j]
            for m, (x, y) in enumerate(((a, b), (a, c), (b, c))):
                counts[4*m+2*x+y] += 1
        key = tuple(map(margins, (u, v, w)))
        assert labels.setdefault(key, counts) == counts
    assert len(labels) == 15**3
    print("Line counts: 4096 triples, 3375 margin classes")


def field25():
    # a+br, r^2=3 in F_25
    def mul(x, y):
        a, b = x
        c, d = y
        return ((a*c+3*b*d) % 5, (a*d+b*c) % 5)

    def power(x, n):
        y = (1, 0)
        for _ in range(n):
            y = mul(x, y)
        return y

    values = set()
    for x in product(range(5), repeat=2):
        if x == (0, 0) or power(x, 4) == (1, 0):
            continue
        values.add(tuple((a+b) % 5 for a, b in zip(power(x, 2), power(x, 22))))
    assert {(1, 0), (0, 1)} <= values and len(values) == 5
    assert power((1, 1), 12) == (4, 0)
    print("F_25: five orbit values, 1 + sqrt(3) nonsquare")


def thresholds():
    first = {}
    row = [1]
    for k in range(1, 180):
        row = [sum(row[max(0, j-9):j+1]) for j in range(len(row)+9)]
        central = row[9*k//2]
        assert max(row) == central and sum(row) == 10**k
        for c in (0, 2, 4, 6, 8):
            for i, area in enumerate((70**k, central*7**k)):
                if area**2 > 2**(3*(4*k+c)):
                    first.setdefault((c, i), k)
    for c in (0, 2, 4, 6, 8):
        print(f"Overhead {c}: first k above 3/4, jet {first[c,0]}, exact {first[c,1]}")


# Independent finite-precision verification of the formal pivot, in F_p((s)).
# Coefficients in a[0],...,a[n-1] start at exponent v. Everything at v+n
# or higher is unknown. A zero list means O(s^v). Multiplication is ordinary
# integer convolution with guard bits, truncated before either unknown tail.
P = 5
N = 320


class Series:
    def __init__(self, v, a):
        j = next((i for i, x in enumerate(a) if x % P), len(a))
        self.v = v+j
        self.a = [x % P for x in a[j:]]

    def __add__(self, y):
        y = series(y)
        lo = min(self.v, y.v)
        hi = min(self.v+len(self.a), y.v+len(y.a))
        x1 = [0]*(self.v-lo)+self.a
        y1 = [0]*(y.v-lo)+y.a
        return Series(lo, [x1[j]+y1[j] for j in range(hi-lo)])

    __radd__ = __add__

    def __neg__(self):
        return Series(self.v, [-x for x in self.a])

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return y + (-self)

    def __mul__(self, y):
        y = series(y)
        n = min(len(self.a), len(y.a))
        assert n*(P-1)**2 < 2**32
        def encode(a):
            return int.from_bytes(pack(f"<{n}I", *a[:n]), 'little')
        raw = encode(self.a)*encode(y.a)
        low = raw & ((1 << (32*n))-1)
        return Series(self.v+y.v, [x for x, in iter_unpack("<I", low.to_bytes(4*n, 'little'))])

    __rmul__ = __mul__

    def inv(self):
        a = self.a
        u = pow(a[0], -1, P)
        c = [u]
        for j in range(1, len(a)):
            c.append((-u*sum(a[k]*c[j-k] for k in range(1, j+1))) % P)
        return Series(-self.v, c)

    def __pow__(self, n):
        if n < 0:
            return self.inv()**(-n)
        if n == 0:
            return series(1)
        if n == 1:
            return self
        z = (self*self)**(n//2)
        return z*self if n % 2 else z


def series(x):
    return x if isinstance(x, Series) else Series(0, [x]+[0]*(N-1))


def monomial(v):
    return Series(v, [1]+[0]*(N-1))


def pivot(p, imag):
    global P
    P = p
    assert (imag*imag+1) % P == 0
    half = (P+1)//2
    roots = [1]
    for j in range(1, N):
        roots.append((half*((j in (2, 6, 8))-sum(roots[k]*roots[j-k]
                                                  for k in range(1, j)))) % P)
    L = 2*Series(-2, roots).inv()
    A, B = monomial(1)+monomial(-1), monomial(1)-monomial(-1)
    E, D = monomial(2)+monomial(-2), monomial(2)-monomial(-2)
    a, b = [L*A, -L*E, A, E], [imag*L*D, -imag*L*B, B, D]
    R = [E*B, A*D, imag*L*L*D*E, -imag*L*L*A*B]
    def sign(x, y):
        return (-1)**((x & y).bit_count())
    nodes = [(sign(x, 4)*a[x % 4]+sign(x, 12)*b[x % 4])*half for x in range(16)]
    star = nodes[0]+monomial(20)
    s = [x*x-2 for x in a]
    z = [(t-star).inv() for t in nodes]
    rho = [R[x % 4]*t**(-3) for x, t in enumerate(nodes)]
    weights = [q**6*(rho[x]*prod(q-r for j, r in enumerate(z) if j != x)).inv()
               for x, q in enumerate(z)]
    parts = []
    for h, f in enumerate(([1]*4, a, b), 1):
        for eta in (1, -1):
            alpha = R[0]*f[0]*s[0]-eta*R[h]*f[h]*s[h]
            beta = -R[0]*f[0]+eta*R[h]*f[h]
            def poly(t):
                q = [1, t+t.inv(), t-t.inv()][h-1]
                return t**3*q*(alpha+beta*(t**2+t**(-2)))
            scale = poly(star).inv()
            parts.append([r*poly(t)*scale for r, t in zip(rho, nodes)])
    scale = (star**5-star).inv()
    parts.append([r*(t**5-t)*scale for r, t in zip(rho, nodes)])
    # Walsh support is tested to positive precision. Reconstruct the coefficients
    # from the proposed supports and test each potentially nonzero moment.
    sets = ((0, 2), (1, 3), (4, 5), (6, 7), (12, 15), (13, 14), (8, 9, 10, 11))
    precision = N
    for allowed, vals in zip(sets, parts):
        coeff = [sum(sign(x, y)*v for x, v in enumerate(vals))*pow(16, -1, p)
                 for y in range(16)]
        for y, v in enumerate(coeff):
            if y not in allowed:
                assert v.v > 100
        recombined = [sum(sign(x, y)*coeff[y] for y in allowed) for x in range(16)]
        for e in range(-9, 10):
            entry = sum(w*q**(9+e)*v for w, q, v in zip(weights, z, recombined))
            scaled = entry*monomial(21*e)
            precision = min(precision, scaled.v+len(scaled.a)-1)
            assert (scaled-int(e == 0)).v > 0, (p, imag, allowed, e)
    assert precision >= 0
    print(f"Formal jet mod {p}, i={imag}: 133 class moments, known through at least {precision}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    quadratic()
    stitching()
    field25()
    thresholds()
    for prime, root in ((5, 2), (5, 3), (13, 5), (13, 8)):
        pivot(prime, root)
