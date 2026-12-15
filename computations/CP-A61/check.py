"""CP-A61. Exact finite controls. Python >= 3.9, standard library plus CP-A57."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CP-A57"))
import phase as P  # actual signed eighth roots at 2857

G = set(P.phases)
I = (1, 0, 0, 1)
U = (1, 8, 0, 1)
R = (7, 6, 0, 1)
gens = [(15, 0, 0, 1), (1, 2, 0, 1), (1, 0, 2, 1), (5, 0, 0, 1)]
W = list(product(range(2), range(8), range(8)))
primes = [2, 3, 5, 7, 17, 43]
assert prod(primes) == 153510


def det(g):
    a, b, c, d = g
    return a*d - b*c


def mul(g, h):
    a, b, c, d = g
    e, f, u, v = h
    return tuple(z % 16 for z in (a*e+b*u, a*f+b*v, c*e+d*u, c*f+d*v))


def gen(gg):
    seen, todo = {I}, [I]
    for g in todo:
        for h in gg:
            k = mul(g, h)
            if k not in seen:
                todo.append(k)
                seen.add(k)
    return seen


def eps(g):
    return ((det(g)**2-1)//8 % 2,) + P.phases[g]


def act(g, w):
    return tuple((a+det(g)*b) % m for a, b, m in zip(eps(g), w, (2, 8, 8)))


# A second formula for both eighth roots via duplication. Use T=X-1 on
# the curve and T=-X on the curve after X -> 1-X, Y -> iY.
def simple_root(pt, swap=False):
    coord = lambda q: P.neg(q[0]) if swap else P.sub(q[0], 1)
    w, s = coord(P.dbl(pt)), coord(P.dbl(P.dbl(pt)))
    return P.div(P.sq(P.sub(w, s)), P.prod(2, w, P.plus(1, s)))


assert G == gen(gens) and len(G) == 2048
for g in G:
    for h in gens:
        assert eps(mul(g, h)) == act(g, eps(h))
    a, b, c, d = g
    for pt, swap, rad in [(P.point(a, c), True, P.lam), (P.point(b, d), False, P.mu)]:
        assert P.fp(simple_root(pt, swap), 4) == rad
assert {eps(g) for g in G} == set(W)
J = {g for g in G if not g[2] and g[0] % 8 in (1, 7)
     and g[3] % 8 == 1 and (g[1]-g[0]+1) % 8 == 0}
J0 = {(a, 0, 0, d) for a, d in product((1, 9), repeat=2)}
assert len(J) == 16 and J == gen([U, R, *J0])
assert all(mul(j, g) == mul(g, j) for j in J0 for g in G)
assert eps(U) == (0, 0, 4) and eps(R) == (0, 2, 3)
assert {g for g in G if all((x-y) % 8 == 0 for x, y in zip(g, I))
        and eps(g) == (0, 0, 0)} == J0
print("Gamma16, J, J0", len(G), len(J), len(J0), "generator edges", len(G)*len(gens))
print("epsilon(U), epsilon(R)", eps(U), eps(R), "quartic checks", 2*len(G))

orbits = {frozenset(act(g, w) for g in J) for w in W}
assert len(orbits) == 32 and all(len(o) == 4 for o in orbits)
degrees = Counter()
for w in W:
    T = {g for g in G if act(g, w) == w}
    assert len(T) == 16 and J & T == J0
    assert {det(g) % 8 for g in T} == {1, 7}
    degrees[len(G)//len(gen(J | T))] += 1
    _, a, b = w
    e = (2-2*a) * pow(3-2*b, -1, 8) % 8
    for g in J | T:
        _, u, v = act(g, w)
        assert ((u-a)-e*(v-b)) % 8 == 0
assert degrees == {16: 128}
print("J-orbits", len(orbits), "size 4, intersection degree histogram", dict(degrees))

# Independently count fixed pairs on each of the 32 components of K tensor R0.
# Each component is generated from (J,w). Its stabilizer must be J0.
cosets = {frozenset(mul(g, j) for j in J) for g in G}
assert len(cosets) == 128
Jfix = {g: sum(mul(g, next(iter(X))) in X for X in cosets) for g in G}
Wfix = {g: sum(act(g, w) == w for w in W) for g in G}
assert all(Jfix[g]*Wfix[g] == (16384 if g in J0 else 0) for g in G)
for orb in orbits:
    w = min(orb)
    pairs = {(frozenset(mul(g, j) for j in J), act(g, w)) for g in G}
    assert len(pairs) == 512
    assert Counter(w for _, w in pairs) == {w: 4 for w in W}
print("fixed pairs on K tensor R0", dict(sorted(Counter(Jfix[g]*Wfix[g] for g in G).items())))

# Direct root permutations for every odd multiplier, shift and power up to
# the exponent bound at each small level. The six-root count is a product.
checks = 0
for m in range(3, 7):
    n = 2**m
    for d, v in product(range(1, n, 2), range(n)):
        vals = list(range(n))
        D, V = 1, 0
        for j in range(1, n+1):
            D, V = d*D % n, (d*V+v) % n
            vals = [(d*z+v) % n for z in vals]
            b = gcd(D-1, n)
            assert sum(i == z for i, z in enumerate(vals)) == (0 if V % b else b)
            checks += 1
print("affine permutation checks", checks)


# Four rational primes. Check all six odd-order conditions and the extra
# sign, then test E[8] directly by halving both order-four points.
def example(p, h, sign):
    assert all(p % j for j in range(2, isqrt(p)+1))
    u = (p-1) >> h
    assert u % 2 and (u << h) == p-1
    assert all(pow(q, u, p) == 1 for q in primes)
    lam = 96*pow(215, -1, p) % p
    mu = (1-lam) % p
    r, s = (pow(a, (u+1)//2, p) for a in (lam, mu))
    assert r*r % p == lam and s*s % p == mu
    assert all(pow(1+a, (p-1)//2, p) == sign % p for a in (s, -s))

    def sqrt(a):
        a %= p
        assert pow(a, (p-1)//2, p) == 1
        root = pow(a, (u+1)//2, p)
        c = pow(next(k for k in range(2, p) if pow(k, (p-1)//2, p) == p-1), u, p)
        return next(v for i in range(2**h)
                    if (v := root*pow(c, i, p) % p)**2 % p == a)

    def double(x, y):
        assert y*y % p == x*(x-1)*(x-lam) % p
        slope = (3*x*x-2*(1+lam)*x+lam)*pow(2*y, -1, p) % p
        z = (slope*slope+1+lam-2*x) % p
        return z, (slope*(x-z)-y) % p

    halves = []
    for x, target in [(r, 0), (1+s, 1)]:
        y = sqrt(x*(x-1)*(x-lam))
        assert double(x, y) == (target, 0)
        diffs = [x, x-1, x-lam]
        if any(pow(d, (p-1)//2, p) != 1 for d in diffs):
            halves.append(0)
            continue
        roots = [sqrt(d) for d in diffs]
        pts = set()
        for signs in product([-1, 1], repeat=3):
            a, b, c = [z*t % p for z, t in zip(roots, signs)]
            if (a*b*c+y) % p == 0:
                t = (a*b+b*c+c*a) % p
                pt = ((x+t) % p, (-y-(a+b+c)*t) % p)
                assert double(*pt) == (x % p, y)
                pts.add(pt)
        halves.append(len(pts))
    assert (halves == [4, 4]) == (sign == 1)
    print("p,h,s,sign,halves", p, h, s, sign, halves)


for case in [(12280969, 3, -1), (290710009, 3, 1),
             (1043692561, 4, 1), (2399240881, 4, -1)]:
    example(*case)

# Exact path masses and finite truncations. Recompute the analytic moment
# by integrating the polynomial H(u)+u H'(u) on (0,1), then the constant tail.
delta = F(1, 2**21)/(1-F(1, 128))
assert delta == F(1, 2080768)
for m in range(3, 81):
    end = F(2, 2**(7*m))
    st = [F(1, 2**(7*j)) for j in range(3, m)]
    dead = [x*F(63, 64) for x in st]
    assert sum(st)+sum(dead)+end == F(1, 2**20)
    assert sum(st)+end == delta + (1-F(1, 127))*F(1, 2**(7*m))
    assert sum(t*4*2**(6*j) for j, t in enumerate(st+[end], 3)) == 1
moment = 2 + sum(F(2*(i+1)*v, 2*i-1) for i, v in enumerate([4, -6, 4, -1], 1))
assert moment == F(384, 35)
print("levels 3..80, permanent density", delta, "kernel moment", moment)
# An independent norm determinant in Q[W,i,t]/(W^2-u, i^2+1, t^8-2u)
# evaluates the local valuations without choosing minima of series.
from math import lcm
u = F(3, 215)
basis = list(product(range(2), range(2), range(8)))


def lc(*terms):
    out = {}
    for c, poly in terms:
        for i, v in poly.items():
            out[i] = out.get(i, F(0)) + c*v
    return {i: v for i, v in out.items() if v}


def times(*args):
    ans = {basis[0]: F(1)}
    for poly in args:
        new = {}
        for (a, b, j), x in ans.items():
            for (r, s, k), y in poly.items():
                c = x*y*u**((a+r)//2)*(-1)**((b+s)//2)*(2*u)**((j+k)//8)
                ix = ((a+r) % 2, (b+s) % 2, (j+k) % 8)
                new[ix] = new.get(ix, F(0)) + c
        ans = {i: c for i, c in new.items() if c}
    return ans


def vp2(n):
    return (n & -n).bit_length()-1


def val(poly):
    # Multiplication determinant over Q via exact Bareiss elimination.
    rows = [times(poly, {i: F(1)}) for i in basis]
    den = lcm(*(x.denominator for row in rows for x in row.values()))
    a = [[int(den*r.get(i, 0)) for i in basis] for r in rows]
    prev = 1
    for j in range(31):
        k = next(k for k in range(j, 32) if a[k][j])
        a[j], a[k] = a[k], a[j]
        pivot = a[j][j]
        for k in range(j+1, 32):
            for l in range(j+1, 32):
                z = a[k][l]*pivot-a[k][j]*a[j][l]
                a[k][l], rem = divmod(z, prev)
                assert rem == 0
        prev = pivot
    assert a[-1][-1]
    result = vp2(abs(a[-1][-1])) - 32*vp2(den)
    assert result % 2 == 0
    return result//2  # residue degree two


one, w0, ii, t0 = ({b: F(1)} for b in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)])
power = lambda z, k: times(*([z]*k))
s2 = lc((1/u, times(w0, power(t0, 4))))
zeta = lc((F(1, 2), times(lc((1, one), (1, ii)), s2)))
assert times(s2, s2) == lc((2, one)) and times(zeta, zeta) == ii


def numerator(a, sign):
    z = times(power(zeta, a), t0)
    return lc((sign, ii), (-1, one), (-(-1)**a, s2), (-1, power(z, 6)), (-1, power(z, 7)))


num = numerator(0, 1)
assert val(num) == 15
dist = {}
for a, b in product(range(8), range(2)):
    if a or b:
        diff = lc((1, numerator(a, (-1)**b)), (-1, times(power(zeta, 7*a), num)))
        dist[2*a+b] = val(diff) - 14
assert all(v == 2*(k & -k) for k, v in dist.items())
assert sum(dist.values()) == 64
print("dyadic inertia distances (valuation, multiplicity)", sorted(Counter(dist.values()).items()))
smith = Counter()
exps = []
for j in range(16):
    costs = [sum(dist[i-k] for k in range(j)) for i in range(j, 16)]
    n = costs[0]
    assert n == min(costs) == 2*j+2*(j//2)+4*(j//4)+8*(j//8)
    exps.append(n)
    q, r = divmod(n, 16)
    smith[q] += F(16-r, 2)
    if r:
        smith[q+1] += F(r, 2)
assert smith == {0: 24, 1: 32, 2: 16, 3: 32, 4: 24}
assert sum(i*x for i, x in smith.items()) == 256
print("dyadic Newton exponents", exps)
print("Smith multiplicities / M^6 for valuations 0..4", [int(smith[k]) for k in range(5)])
for q, a0, b0 in [(3, -1, 0), (5, 1, -1), (7, 0, 1), (17, 0, 1), (43, 1, -1)]:
    assert any(v % 2 for v in (a0, b0))
    e = 4 if a0 % 2 == 0 else 8
    for m in range(3, 11):
        M = 2**m
        length = sum(j*M//e for j in range(e))*(128//e)*M**5
        assert length == (48 if q in (7, 17) else 56)*M**6
print("odd Smith checks for all five primes at m=3..10")

# Central squareclasses. The bits are indexed by values on 0,...,63,
# not by coefficients. Binary dot products encode actions on square roots.
def bit(mask, x):
    return bin(mask & x).count("1") & 1


def table(fn, n):
    return sum(fn(x) << x for x in range(2**n))


def rank(rows):
    pivots = {}
    for z in rows:
        while z:
            k = z.bit_length()-1
            if k not in pivots:
                pivots[k] = z
                break
            z ^= pivots[k]
    return len(pivots)


def sqclass(z):
    result = 0
    for i, p in enumerate(primes):
        while z % p == 0:
            z //= p
            result ^= 1 << i
    assert z == 1
    return result


def two(z):
    # Local basis (2,-1,5).
    a = vp2(z)
    w = z >> a
    return (a % 2) + 2*(w % 4 == 3) + 4*(w % 8 in (3, 5))


def at2(x):
    return sum(bit(x, two(q)) << i for i, q in enumerate(primes))


def val(row, x):
    return (row >> x) & 1


def restrict(row):
    return table(lambda x: val(row, at2(x)), 3)


def odd(q):
    fr = sum((pow(p, (q-1)//2, q) == q-1) << i for i, p in enumerate(primes))
    return fr, 1 << primes.index(q)


def tame(row):
    mask = 0
    for j, p in enumerate(primes[1:]):
        f, i = odd(p)
        defect = val(row, f ^ i) ^ val(row, f) ^ val(row, i)
        mask |= (defect ^ (((p-1)//2 & 1)*val(row, i))) << j
    return mask


def product_table(a, b, n):
    return table(lambda x: bit(a, x)*bit(b, x), n)


allowed = [product_table(1, 1, 3), product_table(2, 1, 3),
           product_table(4, 4, 3) ^ product_table(2, 4, 3)]
assert rank(allowed) == 3
all_quads = [product_table(1 << i, 1 << j, 6) for i in range(6) for j in range(i, 6)]
assert rank(all_quads) == 21 and rank(map(tame, all_quads)) == 5
# The rank of the image in (odd defects, local polynomial modulo
# allowed, optional Frob7 bit) is the augmented rank minus three.
def bound(first):
    def equations(row):
        return tame(row) + (restrict(row) << 5) + (first*val(row, odd(7)[0]) << 13)
    return 21 - (rank([equations(r) for r in all_quads]+[t << 5 for t in allowed])-3)


# a=A/(A+B), b=B/(A+B). Include the AT-1 line first.
pairs = [(96,119), (1,1), (1,7), (1,14), (5,12), (1,17), (1,20),
         (7,17), (15,17), (7,36), (8,35), (16,27), (5,43), (3,5)]
rows = []
for a, b in pairs:
    c = a+b
    r = product_table(sqclass(a*c), sqclass(b*c), 6)
    assert not tame(r) and rank(allowed+[restrict(r)]) == 3
    rows.append(r)
assert [val(r, odd(7)[0]) for r in rows] == [0]*13+[1]
assert rank(rows[:13]) == bound(True) == 13
assert rank(rows) == bound(False) == 14
print("central rank, m=3 then m>=4", rank(rows[:13]), rank(rows))

# Check the dyadic generator formula on every local element at m=3,4,5.
for m in range(3, 6):
    M = 2**m
    for d in range(1, 2*M, 2):
        X, Z = (d*d-1)//8 % 2, (d-1)//2 % 2
        for r, s in product(range(X, M, 2), range(M)):
            assert ((d*d % (2*M)-1)//8 % 2, (1+d)*r % M//2 % 2,
                    (1+d)*s % M//2 % 2) == (X, (1-Z)*X, (1-Z)*(s % 2))
for m in range(3, 11):
    for p in primes[1:]:
        assert odd(p)[0] != 0
        mod = 2**(m+vp2(p-1))
        f = 2**max(1, m+1-vp2(p+1))
        assert pow(p, f, mod) == 1 and pow(p, f//2, mod) != 1
        assert (f == 2) == (m == 3 and p == 7)
print("local quotient and residue-degree checks PASS")

# Independent check of the displayed minors by exhausting XOR subsets.
def independent(columns):
    span = {0}
    for col in columns:
        span |= {z ^ col for z in span}
    assert len(span) == (1 << len(columns))


assert list(map(odd, primes[1:])) == [(21, 2), (59, 4), (22, 8), (14, 16), (15, 32)]
assert list(map(two, primes)) == [1, 6, 4, 2, 0, 6]
assert allowed == [0xaa, 0x88, 0x30]
assert bytes(map(restrict, rows)).hex() == '00aa228830aa0012223000000012'
for first in [True, False]:
    r = 13 if first else 14
    ev = [1, 2, 3, 4, 5, 6, 8, 9, 10, 17, 32, 34, 48] + ([] if first else [16])
    independent([sum(val(x, k) << j for j, x in enumerate(rows[:r])) for k in ev])
    indices = [1, 2, 5, 6, 8, 9, 11] + ([7] if first else [])
    vec = [all_quads[i] for i in indices]
    independent([x << 5 for x in allowed] +
                [tame(x) | (restrict(x) << 5) | (first*val(x, odd(7)[0]) << 13) for x in vec])
print("all four rank witnesses independently checked by XOR subsets")
print("PASS")
