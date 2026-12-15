"""CP-101. Run from repository root with Python 3.12 and assertions enabled."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb, factorial, floor, isqrt
from pathlib import Path
from statistics import NormalDist
import json
import runpy

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
base = Path(__file__).resolve().parents[1]
cp = runpy.run_path(str(base / "CP-099" / "check.py"))
c100 = runpy.run_path(str(base / "CP-100" / "check.py"))
span, perp = c100["span"], c100["perp"]


def resultant():
    # Exhaust the assignment problem, without exploiting the zero pattern.
    n = 0
    for m in range(1, 4):
        for P in [2, 3, 5, 7, 9, 25]:
            for a in range((m+1)*P+2):
                offsets = [a-1+i//2*P+i % 2 for i in range(2*m)]
                cost = lambda v: sum(max(0, b-P*j) for b, j in zip(offsets, v))
                low = cost(range(2*m))
                assert low == min(map(cost, permutations(range(2*m))))
                u = max(0, a-m*P)
                assert a*(a-1) <= P*low+u*(u-1)
                n += 1
    # Invariant field test using the rational inverse ghost curve.
    count = 0
    for p in (2, 3, 5, 7, 11):
        c = [Q(1)]
        for j in range(1, 6):
            if p**j > 350:
                break
            c.append(-sum(p**i*c[i]**(p**(j-i)) for i in range(j))/p**j)
            v = c[j]*factorial(p**j)
            assert v.denominator == 1 and v.numerator % p
            count += 1
    return dict(assignments=n, ghost_coefficients=count)


def translated_jets(p, raw_deg, max_order, centers):
    # For F(x,y) expand F((i, (i-i^p)/p) +_W (x,y)).
    def mul(f, g):
        res = Counter()
        for (i, j), a in f.items():
            for (k, l), b in g.items():
                res[i+k, j+l] += a*b
        return {key: a % p for key, a in res.items() if a % p}
    def powers(f, n):
        out = [{(0, 0): 1}]
        for _ in range(n):
            out.append(mul(out[-1], f))
        return out
    def mon(d):
        return [(i, j) for j in range(d//p+1) for i in range(d-p*j+1)]
    columns = mon(raw_deg)
    for i in centers:
        x = {(0, 0): i, (1, 0): 1}
        y = {(0, 0): (i-i**p)//p, (0, 1): 1}
        y.update({(a, 0): -(comb(p, a)//p)*i**(p-a) for a in range(1, p)})
        X, Y = powers(x, raw_deg), powers(y, raw_deg//p)
        mat = [mul(X[r], Y[s]) for r, s in columns]
        for k in mon(max_order):
            yield [f.get(k, 0) for f in mat]


def grids():
    # At p=5,11 test a maximum order on two distinct centers.
    rows = []
    for p in (3, 5, 7, 11):
        D = 2*p
        dim = sum(1+D-p*j for j in range(D//p+1))
        for t in range(D+1):
            mat = list(translated_jets(p, D, t, [0, 1]))
            if len(span(mat, p)) == dim:
                break
        assert len(span(mat,p)) == dim and (2*p*t-D)**2 <= 2*p*p*D*D
        rows.append([p, dim, t])
    # Genuine failure of the 3-value span premise for M=2. Nonzero
    # value of a translated coefficient on a different integer tuple.
    p = 13
    witness = None
    for D in range(2, 7*p):
        m = D//2
        g = list(translated_jets(p, D, m, range(3)))
        if len(g) >= len(g[0]):
            continue
        r = len(span(g, p))
        x = next(translated_jets(p, D, 0, [3]))
        if len(span(g+[x], p)) == r+1:
            h = next(v for v in perp(g, len(x), p) if sum(a*b for a,b in zip(x,v)) % p)
            assert all(sum(a*b for a,b in zip(row,h)) % p == 0 for row in g)
            witness = dict(p=p, D=D, jet_cut_inclusive=m, columns=len(x), rank=r,
                           poly=h, value_at_three=sum(a*b for a,b in zip(x,h)) % p)
            break
    assert witness
    return dict(two_centers=rows, three_centers_fail=witness)


def two_center_rule():
    # Polynomial inverse X^13 mod (X-1)^3 (X-2)^3 by exact modular jets.
    inv = []
    for p in (53, 101, 1000003):
        assert all(p % j for j in range(2, isqrt(p)+1))
        sys = [[comb(13+j,r)*pow(t, 13+j-r, p) % p for j in range(6)]
               + [int(r == 0)] for t, r in product([1, 2], range(3))]
        b = span(sys, p)
        assert [v[:6] for v in b] == [[int(i == j) for j in range(6)] for i in range(6)]
        h = [v[-1] for v in b]
        for row in sys:
            assert sum(a*x for a, x in zip(row, h)) % p == row[-1]
        inv.append([p, h])
    return inv


def carry_check():
    # Build ternary carries directly, with three positive signs as in the proof.
    def triples(t):
        return [(i, j, t-i-j) for i in range(t+1) for j in range(t+1-i)]
    tests = max_cols = extra = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        K = {(i, j, k): -(comb(p, i)*comb(p-i, j)//p) % p
             for i, j, k in triples(p) if max(i,j,k) < p}
        for c in range(1, p):
            for d in range(c, p):
                for t in range(min(c,d,(c+d-1)//2)):
                    assert t < min(c,d) and 2*t+1 <= c+d-2
                    extra += int(t>=c+d-p)
                    # Checking this corner minor alone suffices.
                    n = min(c+d-2, p+t)
                    x = min(c-1, n-t)
                    y = n-x
                    cols = triples(t)
                    rows = [(x-i, y-j, p+t-n+i+j) for i, j, _ in cols]
                    assert all(0 <= i < c and 0 <= j < d and 0 <= k < p for i,j,k in rows)
                    m = [[K.get((i-r, j-s, k-v), 0) for r, s, v in cols]
                         for i, j, k in rows]
                    assert len(span(m, p)) == len(cols)
                    tests += 1
                    max_cols = max(max_cols, len(cols))
    return dict(corner_minors=tests, beyond_pair_range=extra, largest=max_cols)


def smaller_ring():
    out = []
    for p in (53, 59, 61, 71, 101):
        a, t = 4*p, p//2
        b, c = a//5, (a+4)//5
        K = [0]+[-comb(p,i)//p % p for i in range(1,p)]+[0]
        polys = [[comb(b, i) % p for i in range(b+1)], K]
        mat = []
        for f in polys:
            for i in range(t+len(f)-c, c):
                mat.append([f[i-j] if 0 <= i-j < len(f) else 0 for j in range(t+1)])
        ker = perp(mat, t+1, p)
        assert ker
        H = ker[0]
        for f in polys:
            dense = [0]*(len(f)+t)
            for i, x in enumerate(H):
                for j, y in enumerate(f):
                    dense[i+j] += x*y
            assert all(i >= c or len(dense)-1-i >= c or not x % p for i,x in enumerate(dense))
        out.append(dict(p=p, constraints=len(mat), nullity=len(ker), H=H if p == 53 else None))
    return out


def strata():
    count = 0
    for n in range(1, 9):
        for E in ((1, 5, 5), (2, 2, 2, 2), (2, 2, 2), (5, 5, 5)):
            costs = []
            for v in product(range(n+1), repeat=len(E)):
                if not (v[0] and v[1]):
                    continue
                q = min([n]+[e*i for e, i in zip(E, v)])
                costs.append(sum(v)+n-q)
            cond = all(sum((j+e-1)//e for e in E) >= j+2 for j in range(1, n+1))
            assert (min(costs) >= n+2) == cond
            count += len(costs)
    return count



def relation_ideals():
    # Minimal monomial generators from the raw-weight cutoff vs the ideal power.
    cases = {}
    for p, nmax in [(2,5),(3,4),(5,3),(7,3)]:
        gen = {(1,)}
        for n in range(2,nmax+1):
            summed = {(0,)*(n-1)}
            for _ in range(p):
                summed = {tuple(x+y for x,y in zip(a,b)) for a in summed for b in gen}
            gen = {a+(0,) for a in summed} | {(0,)*(n-1)+(1,)}
            target = p**(n-1)
            w = tuple(p**j for j in range(n))
            direct = set()
            for a in product(*(range(1+target//v) for v in w)):
                cost = sum(x*y for x,y in zip(a,w))
                if cost >= target and all(not x or cost-y < target for x,y in zip(a,w)):
                    direct.add(a)
            assert direct == gen
            cases[f"{p},{n}"] = len(gen)
    return cases


def planes():
    vec = {i: tuple(int(k) for k in f'{i:03b}') for i in range(1,8)}
    def det(a,b,c):
        return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
                   for i in range(3))
    bins = Counter()
    spectra = Counter()
    types = Counter()
    for i,j,k in permutations(vec,3):
        a,b,c = vec[i],vec[j],vec[k]
        v = abs(det(a,b,c))
        bins[v] += 1
        if i ^ j ^ k == 0:
            assert v == (2 if sum(a)==sum(b)==sum(c)==2 else 0)
            continue
        assert v == 1
        D = lambda x,y: 4*sum(l*r for l,r in zip(x,y))-sum(x)*sum(y)
        area = (D(a,a)*D(b,b)-D(a,b)**2)//4
        types[D(a,a), area] += 1
        mat = [[D(x,y) for y in (a,b,c)] for x in (a,b,c)]
        spectra[sum(mat[i][i] for i in range(3)),sum(D(x,x)*D(y,y)-D(x,y)**2 for x,y in combinations([a,b,c],2)),det(*mat)] += 1
    assert spectra == {(10,24,16):72,(11,32,16):72,(9,24,16):24}
    for lo,hi,B,C,r in [(1171,1172,8,8,14),(6828,6829,8,8,18),(627,628,7,4,25),(6372,6373,7,4,17)]:
        f = lambda i:i*i-B*1000*i+C*10**6
        assert f(lo)*f(hi)<0
        assert Q(lo,1000)**12 >= Q(2)**(16-r)
        assert Q(hi,1000)**12 <= Q(2)**(16+r)
    assert types == {(3,2):96, (4,2):48, (4,4):24}
    assert bins == {0:36,1:168,2:6}
    return dict(det_counts=dict(bins), gram_counts=sorted([*key,v] for key,v in types.items()))


def weighted(n):
    # log length units log(2)/24. Verify the two round-ups for (3,2).
    assert 2**19 < 3**12 and 3**3 < 2**5
    assert 3**3 > 2**4  # b positive; b < unit follows from 2**19 < 3**12
    one = Counter({0:14})
    entries = ([(4,(4,1,4)),(2,(8,4,4)),(1,(8,8,16))] if n==35 else
               [(3,(14,4,18)),(3,(25,8,17)),(1,(16,8,8))])
    for mult, scores in entries:
        for i in scores:
            one[i] += mult
            one[-i] += mult
    assert sum(one.values()) == 56
    poly = {0:1}
    for _ in range(n):
        q = Counter()
        for i,a in one.items():
            for j,b in poly.items():
                q[i+j] += a*b
        poly = q
    bound = 990 if n==35 else 999
    a = s = count = 0
    d = 56**n
    assert sum(poly.values()) == d
    for i in sorted(poly, reverse=True):
        if i <= 0:
            break
        a += poly[i]
        s += i*poly[i]
        assert a*2 < d
        x,y = cp['negmlog'](a,d)
        z,t = cp['negmlog'](d-a,d)
        # 2 log(2) s/24 <= bound/1000 * d H(a/d), with outward rounding.
        assert 2000*s*cp['U2'] < bound*24*(x+max(z,0))
        count += 1
    return dict(denominator=d, knots=count, ratio_per_mille=bound)


def gaussian(n):
    # Quantile coupling lower bound on correlation. Floating proposals
    # are used only to find upper endpoints, each proved with rationals.
    N = NormalDist()
    c0 = Q(39894228040143267, 10**17)
    assert c0*c0*2*cp['pi1'] < cp['P']
    prev = 0
    s = Q(0)
    for i in range(n//2+1):
        prev += comb(n,i)
        q = Q(prev, 2**n)
        if q == Q(1,2):
            s += c0
            continue
        u = Q(floor(-N.inv_cdf(float(q))*10**5)+2,10**5)
        assert 0 < u < 7
        # Odd Taylor polynomial underestimates exp(-t) for t>=0.
        f = Q(1)
        density = integral = Q(0)
        for j in range(160):
            density += f
            integral += f*u/(2*j+1)
            f *= -u*u/(2*j+2)
        assert integral*c0 > Q(1,2)-q
        assert density > 0
        s += 2*c0*density
    # E[(G-S/sqrt(n))^2] = 2 - 4 s_exact / sqrt(n)
    target = Q(99 if n==35 else 270,1000)
    assert (4*s)**2 > n*(2-target**2)**2
    assert Q(534,1000)**2 < Q(2,7) < Q(535,1000)**2
    assert Q(1415,1000)**2 > 2
    err = 2*Q(1415,1000)*target
    assert (Q(535,1000)+err)**2 < (Q(2,3) if n==35 else Q(17,10))
    if n==35:
        assert (Q(534,1000)-err)**2 > Q(1,16)
    return dict(rms_upper=str(target))


def geometry():
    return {n: [weighted(n),gaussian(n)] for n in (5,35)}


if __name__ == "__main__":
    print(json.dumps({f.__name__: f() for f in (resultant, grids, two_center_rule,
                     carry_check, smaller_ring, strata, relation_ideals, planes, geometry)}, indent=2))
