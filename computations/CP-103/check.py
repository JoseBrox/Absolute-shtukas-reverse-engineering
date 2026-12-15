"""CP103 exact finite checks. Standard Python, no floating point. Run with assertions."""
from itertools import product, permutations
from functools import lru_cache
from heapq import heappop, heappush
from math import comb
from collections import Counter
import json


def frobenius(l, g):
    # Work on an integral lift, via t*g'/g and Newton recursion.
    a = [0]
    for i in range(1, len(g)):
        a.append(i*g[i] - sum(a[j]*g[i-j] for j in range(1, i)))
    f = [1]
    for i in range(1, (len(g)-1)//l + 1):
        v = sum(a[l*j]*f[i-j] for j in range(1, i+1))
        assert v % i == 0
        f.append(v//i)
    return f


def laws(p, d):
    primes = [l for l in (2, 3, 5, 7) if l <= d and l != p]
    assert d <= 10
    good = set()
    for c in product(range(p), repeat=d):
        g = (1,) + c
        if all(all((y-g[i]) % p == 0 for i, y in enumerate(frobenius(l, g)))
               for l in primes):
            good.add(g)
    n = 1
    while n <= d:
        n *= p
    expected = {(1,) + tuple(comb(a+i-1, i) % p for i in range(1, d+1))
                for a in range(n)}
    assert good == expected and len(good) == n
    return dict(p=p, D=d, tested=p**d, fixed=len(good))


def insert(ech, vec, p):
    vec = {i: x % p for i, x in vec.items() if x % p}
    while vec:
        j = min(vec)
        b = vec[j]
        if j not in ech:
            ech[j] = {i: x*pow(b, -1, p) % p for i, x in vec.items()}
            return True
        for i, x in ech[j].items():
            z = (vec.get(i, 0) - b*x) % p
            if z:
                vec[i] = z
            else:
                vec.pop(i, None)
    return False


def mul(x, y, p):
    r = Counter()
    for a, b in x.items():
        for c, d in y.items():
            r[tuple(sorted(a+c))] += b*d
    return {i: z % p for i, z in r.items() if z % p}


@lru_cache(None)
def single(i, n, D, p):
    if n == 0:
        return [{(): 1}] + [{} for _ in range(D)]
    prev = single(i, n-1, D, p)
    out = []
    for d in range(D+1):
        r = Counter(prev[d])
        for j in range(1, d+1):
            r.update(mul(prev[d-j], {((i, j),): 1}, p))
        out.append({x: z % p for x, z in r.items() if z % p})
    return out


def coeff(x, y, D, p):
    r = Counter()
    for i in range(D+1):
        r.update(mul(single(0, x, D, p)[i], single(1, y, D, p)[D-i], p))
    return {j: z % p for j, z in r.items() if z % p}


def images(p, h):
    # (1,1),(1,2) is a unimodular frame. Include missing directions.
    D, n = p**(h-1), p**h
    tests = 0
    for a, b in product(range(h+1), repeat=2):
        gens = [(p**a, p**a), (p**b, 2*p**b)]
        gens = [g for g in gens if g[0] < n]
        V = [{(): {(): 1}}] + [{} for _ in range(D)]
        for d in range(1, D+1):
            for j in range(1, d):
                for f, g in product(V[j].values(), V[d-j].values()):
                    insert(V[d], mul(f, g, p), p)
            old = len(V[d])
            for x, y in gens:
                insert(V[d], coeff(x, y, d, p), p)
            if d == D:
                assert len(V[d])-old == (a < h)+(b < h)
        # Compare with brute-force enumeration of the column span over Z/p^h.
        span = {((i*p**a+j*p**b) % n, (i*p**a+2*j*p**b) % n)
                for i, j in product(range(n), repeat=2)}
        for x, y in product(range(n), repeat=2):
            assert (not insert(V[D].copy(), coeff(x, y, D, p), p)) == ((x, y) in span)
            tests += 1
    return dict(p=p, h=h, D=D, membership_tests=tests)


def spaces(p):
    rows = [v for v in product(range(p), repeat=3) if any(v)
            and next(i for i in v if i) == 1]
    I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    out = {0: [I], 2: [(v,) for v in rows], 1: []}
    for v in rows:
        pivot = v.index(1)
        out[1].append(tuple(tuple((I[j][i]-v[j]*I[pivot][i]) % p for i in range(3))
                            for j in range(3) if j != pivot))
    return out


def tree(p):
    # Two 3-valent tight cores joined by a 3-letter edge. Each core has
    # the six permutations of (0,1,2) and the additional term (1,1,1).
    # At both use the uniform law on the six permutations for uniform marginals.
    supp = list(permutations(range(3))) + [(1, 1, 1)]
    S = spaces(p)

    @lru_cache(None)
    def side(X, Y, sign):
        return [tuple(sum(x[i]*y[j]*sign**(i+2*j) for i, j, l in supp if l == k) % p
                      for k in range(3)) for x, y in product(X, Y)]

    minima = [3, 3, 3]
    counts = [0, 0, 0]
    for codims in product(range(3), repeat=4):
        c = sum(codims)
        if c > 2:
            continue
        for A, B, C, D in product(*(S[i] for i in codims)):
            rows = side(A, B, 1)
            cols = side(C, D, -1)
            ech = {}
            for x in rows:
                insert(ech, {j: sum(a*b for a, b in zip(x, y))
                             for j, y in enumerate(cols)}, p)
            assert len(ech) >= 3-c
            minima[c] = min(minima[c], len(ech))
            counts[c] += 1
    return dict(p=p, subspace_tuples_by_codimension=counts, min_internal_ranks=minima)


def matrix_cost():
    # CP103-C at R=Z/4, one edge, unit length, scale one.
    # Enumerate ordinary additive decompositions by shortest paths.
    # Unit of distance is 1/2. Smith costs use cardinalities alone.
    matrices = list(product(range(4), repeat=4))
    weights, expected = {}, {}
    for m in matrices:
        if not any(m):
            continue
        a, b, c, d = m
        M = {((a*i+b*j) % 4, (c*i+d*j) % 4) for i, j in product(range(4), repeat=2)}
        twice = {(2*i % 4, 2*j % 4) for i, j in M}
        g = (len(M)//len(twice)).bit_length()-1
        full = len(twice).bit_length()-1
        weights[m] = g*(2 if any(i % 2 for i in m) else 1)
        expected[m] = full + g
    zero = (0,)*4
    dist = {zero: 0}
    queue = [(0, zero)]
    while queue:
        v, x = heappop(queue)
        if dist[x] != v:
            continue
        for y, w in weights.items():
            z = tuple((a+b) % 4 for a, b in zip(x, y))
            if v+w < dist.get(z, 10**9):
                dist[z] = v+w
                heappush(queue, (v+w, z))
    assert dist == {zero: 0, **expected}
    return dict(matrices=len(dist), strict_savings=sum(dist[x] < w for x, w in weights.items()))


def cancellation():
    # In Z/4, can twice a ternary diagonal tensor be a sum of two slices?
    # Enumerate the sets of all possible rank-one lifts on two distinct cuts
    # indirectly. A slice on the first cut is killed by a primitive covector
    # plane in its first leg. The same holds for the second cut. Exhaust all
    # such residue planes and verify nonvanishing after dividing by two.
    S = spaces(2)[1]
    count = 0
    for A, B in product(S, repeat=2):
        assert any(x[k]*y[k] % 2 for x, y, k in product(A, B, range(3)))
        count += 1
    # Negative control: for 2 letters the two coordinate lines can be disjoint.
    assert not any(x*y for x, y in zip((1, 0), (0, 1)))
    return dict(residue_plane_pairs=count)


def prefixes():
    # Three binary exponents, specialization at (1,1,1), grouped by prefixes.
    nonzero = deleted = 0
    for a in product((-1, 0, 1), repeat=8):
        if not sum(a):
            continue
        nonzero += 1
        keep = list(a)
        for size in (4, 2):
            for start in range(0, 8, size):
                if not sum(a[start:start+size]):
                    keep[start:start+size] = [0]*size
        assert sum(keep) == sum(a)
        deleted += int(keep != list(a))
        for i, v in enumerate(keep):
            if v:
                assert all(sum(a[i//j*j:i//j*j+j]) for j in (2, 4))
    # Crossing groups with a nonzero total and no jointly surviving term.
    a = ((1, -1), (-1, 0))
    assert sum(map(sum, a)) == -1
    assert not any(a[i][j] and sum(a[i]) and sum(row[j] for row in a)
                   for i, j in product(range(2), repeat=2))
    return dict(nonzero_totals=nonzero, with_nontrivial_deletions=deleted)


if __name__ == "__main__":
    assert __debug__
    print(json.dumps({
        "frobenius": [laws(*a) for a in [(2, 10), (3, 7), (5, 5), (7, 4)]],
        "image": [images(*a) for a in [(2, 1), (2, 2), (2, 3), (3, 2)]],
        "tree": [tree(p) for p in (2, 3, 5)],
        "one_edge_cost": matrix_cost(),
        "cancellation": cancellation(),
        "newton_prefixes": prefixes(),
    }, sort_keys=True, indent=2))
