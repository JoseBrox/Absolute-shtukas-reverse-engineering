#!/usr/bin/env python3
"""Exact finite tests for AP-007.34x8j42. Python 3.10+.

1. Homogeneous solution counts for pencils at sampled points over F_P.
2. Costs on an interval of a product of vector spaces over the binary field.
3. Two moving cutoffs with arbitrary atomic rank measures.

These test finite identities. They do not prove genericity, estimates in
the arithmetic ultraproduct or convergence of infinite filtrations.
"""

from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from math import comb
from random import Random

P = 2147483647
rng = Random(783998)


@lru_cache(maxsize=None)
def powers(d, degree):
    if d == 1:
        return ((degree,),)
    return tuple((j,) + tail for j in range(degree + 1)
                 for tail in powers(d - 1, degree - j))


def plus(a, b, q):
    for k, v in b.items():
        w = (a.get(k, 0) + q * v) % P
        if w:
            a[k] = w
        elif k in a:
            del a[k]


def reduce_columns(cols, outputs=None):
    """Count image rank and rank of outputs evaluated on kernel."""
    pivots = {}
    ev = []
    for i, g in enumerate(cols):
        a = dict(g)
        z = dict(outputs[i]) if outputs else {}
        while a:
            k = min(a)
            if k not in pivots:
                b = pow(a[k], P - 2, P)
                pivots[k] = ({u: val * b % P for u, val in a.items()},
                             {u: val * b % P for u, val in z.items()})
                break
            v, w = pivots[k]
            q = -a[k]
            plus(a, v, q)
            plus(z, w, q)
        else:
            if z:
                ev.append(z)
    return len(pivots), reduce_columns(ev)[0] if ev else 0


def pencil_at(mats, values):
    res = []
    for j in range(len(mats[0])):
        col = {}
        for a, v in zip(mats, values):
            plus(col, a[j], v)
        res.append(col)
    return res


def monomial(x, p):
    b = 1
    for v, e in zip(x, p):
        b = b * pow(v, e, P) % P
    return b


def formal(mats, values, degree):
    n = len(mats[0])
    q = len(mats)
    cols, out = [], []
    for p in powers(q, degree):
        b = monomial(values, p)
        for j in range(n):
            col = {}
            for i, a in enumerate(mats):
                up = p[:i] + (p[i] + 1,) + p[i+1:]
                for k, u in a[j].items():
                    col[up, k] = u
            cols.append(col)
            out.append({j: b})
    r, e = reduce_columns(cols, out)
    return len(cols) - r, e


def random_columns(s, target, density):
    return [{i: rng.randrange(1, P) for i in range(target)
             if rng.random() < density} for _ in range(s)]


def check_pencil(mats, depth):
    s = len(mats[0])
    d = len(mats) - 1
    # Test the leading homogeneous direction at a sampled point.
    a = [1] + [rng.randrange(1, P) for _ in range(d)]
    A = pencil_at(mats, a)
    mats = [A] + mats[1:]
    values = [rng.randrange(1, P) for _ in range(d)] + [1]
    B = pencil_at(mats[1:], values[1:])
    k = s - reduce_columns(A)[0]
    assert k == s - reduce_columns(pencil_at(mats, values))[0]
    prev = 0
    b = []
    result = []
    for D in range(depth + 1):
        c, real = formal([A, B], [values[0], 1], D)
        assert real == c - prev
        prev = c
        assert real <= k and (not b or b[-1] >= k - real)
        b.append(k - real)
        assert sum(b) == (D+1)*k-c <= s-k
        r, kD = formal(mats, values, D)
        assert kD <= real
        m = [comb(i + d - 1, d - 1) for i in range(D + 2)]
        n = comb(D+d, d)
        lo = n*k - m[-1]*sum(b)
        hi = sum(m[D-j]*min(k-b[j], kD) for j in range(D+1))
        assert lo <= r <= hi
        gap = k-kD
        assert sum(m[D-j]*max(0, gap-b[j]) for j in range(D+1)) <= sum(
            (m[-1] - m[D-j])*b[j] for j in range(D+1))
        result.append((D, k, real, kD, lo, r, hi))
    return result


def examples():
    # Rectangular generic and sparse pencils, including zero and redundant rows.
    for d, depth in ((1, 8), (2, 5), (3, 4), (4, 3)):
        for s in range(2, 8):
            for target in (1, max(1, s-2), s-1, s+1):
                for dens in (0.32, 1.0):
                    yield [random_columns(s, target, dens)
                           for _ in range(d+1)], depth
    # A skew pencil with a rank drop independent of direction.
    for d in (1, 2, 3):
        for s in (3, 5):
            mats = []
            for _ in range(d+1):
                a = [{} for _ in range(s)]
                for i in range(s):
                    for j in range(i):
                        q = rng.randrange(1, P)
                        a[j][i], a[i][j] = q, -q % P
                mats.append(a)
            yield mats, 4
    # A matrix with common factor in the maximal minors.
    yield [[{0: 1}, {}, {}], [{1: 1}, {}, {}],
           [{}, {0: 1}, {1: 1}]], 7


def check_pencils():
    tests = [check_pencil(m, n) for m, n in examples()]
    special = 0
    for d, t in product(range(1, 5), range(1, 5)):
        # Rows indexed by i and columns by k, with entry x_(k-i).
        mats = [[{k-j: 1} if 0 <= k-j < t else {} for k in range(t+d)]
                for j in range(d+1)]
        rows = check_pencil(mats, t)
        assert [x[3] for x in rows] == [0]*t + [d]
        assert sum(x[1]-x[3] for x in rows) == d*t
        special += 1
        tests.append(rows)
    all_rows = [v for rows in tests for v in rows]
    print("Pencils, degree counts, exact dt examples:",
          len(tests), len(all_rows), special)
    print("Strict one-variable comparisons, lower counts, upper counts:",
          sum(v[2] > v[3] for v in all_rows),
          sum(v[4] < v[5] for v in all_rows),
          sum(v[5] < v[6] for v in all_rows))


def spanspace(generators):
    space = {0}
    for v in generators:
        if v not in space:
            space |= {v ^ w for w in space}
    return frozenset(space)


def dim(space):
    n = len(space)
    assert n and n & (n-1) == 0
    return n.bit_length()-1


def subspaces(bottom, top):
    seen = {bottom}
    queue = [bottom]
    while queue:
        space = queue.pop()
        for v in top - space:
            bigger = space | {v ^ w for w in space}
            if bigger not in seen:
                queue.append(bigger)
                seen.add(bigger)
    return seen


def twice(space):
    return frozenset(i | (j << 4) for i in space for j in space)


def pivot_sum(space, weights):
    # Maximum total weight among coordinate bases of the dual of the space.
    pivots = 0
    for j in sorted(range(len(weights)), key=weights.__getitem__, reverse=True):
        if any(v & (1 << j) for v in space):
            pivots += weights[j]
            space = [v for v in space if not v & (1 << j)]
    assert len(space) == 1
    return pivots


def width(space, weights):
    # A two-flag price. Its value is always nonnegative and zero on full rows.
    return pivot_sum(space, weights) + pivot_sum(space, [-v for v in weights])


def check_intervals():
    spaces = subspaces(frozenset({0}), frozenset(range(16)))
    assert len(spaces) == 67
    count = mixed = semistable = wrong = strict = 0
    weights = [(0, 0, 1, 1), (0, 5, 0, 3), (2, 1, -3, 5), (0, 0, 0, 0)]
    for U in (s for s in spaces if dim(s) == 1):
        for V in (s for s in spaces if dim(s) == 3 and U < s):
            mids = [s for s in spaces if U < s < V]
            assert len(mids) == 3
            N, J = twice(U), twice(V)
            actual = subspaces(N, J)
            assert len(actual) == 67
            # The lift of the diagonal line on the first two rows.
            T = spanspace(list(N) + [v | (v << 4) for v in V])
            assert dim(T) == 4
            for mu in weights:
                low, high = width(U, mu), width(V, mu)
                R = min(mids, key=lambda x: width(x, mu))
                slope = width(R, mu)-low
                mean = Q(high-low, 2)
                if slope < mean:
                    lo, hi = slope, high-low-slope
                    assert sum(width(x, mu)-low == lo for x in mids) == 1
                    mixed += lo < 0 < hi
                else:
                    lo = hi = mean
                    semistable += 1
                cut = twice(R)
                for a in (1, 4):
                    # The first weights are 0,a. On the diagonal the price is a.
                    mu2 = list(mu) + [w+a for w in mu]
                    for W in actual:
                        q = dim(W) - dim(N)
                        lower_mass = dim(W & cut) - dim(N)
                        assert 0 <= lower_mass <= 2 and 0 <= q-lower_mass <= 2
                        payment = width(W, mu2)-2*low
                        P_W = payment - lower_mass*lo - (q-lower_mass)*hi
                        assert P_W >= 0
                        wrong += payment < q*mean
                        loss = dim(T)-dim(W & T)
                        gain = dim(W)-dim(W & T)
                        assert P_W >= 2*a - a*(loss+gain)
                        strict += P_W > 2*a - a*(loss+gain)
                        if W == T:
                            assert P_W == 2*a
                        count += 1
    assert mixed and semistable and wrong and strict
    print("Subspaces in repeated intervals, strict perturbation bounds:",
          count, strict)
    print("Mixed-sign bins, semistable bins, failures using one average:",
          mixed, semistable, wrong)


def brackets(prices, mesh, h):
    # For this discrete test take both actual extremes in every cost sublevel.
    sample = set(mesh)
    for start in range(0, len(prices), h):
        cell = list(range(start, min(start+h, len(prices))))
        for value in {prices[i] for i in cell}:
            sublevel = [i for i in cell if prices[i] <= value]
            sample.update([min(sublevel), max(sublevel)])
    return sample


def select(tags, prices, left, right, old):
    window = {i for i in tags if (left <= i < right if old else left < i <= right)}
    assert window
    return min(window, key=lambda i: (prices[i], i))


def check_path(F, G, alpha, beta, h):
    n = len(F)-1
    mesh = {0, n} | set(range(0, n+1, max(1, h//3)))
    A, B = brackets(F, mesh, h), brackets(G, mesh, h)
    p = q = 0
    charge = wrong = simultaneous = 0
    events = sorted({t+s for t in (A | B) for s in (-h, h)})
    for c in events[1:-1]:
        a, b = c-h, c+h
        assert p == select(A, F, a, b, True)
        assert q == select(B, G, a, b, True)
        i = select(A, F, a, b, False)
        j = select(B, G, a, b, False)
        assert p <= i and q <= j
        assert all(G[q] <= G[t] for t in range(p, i))
        assert all(F[i] <= F[t] for t in range(q+1, j+1))
        simultaneous += p < i and q < j
        x, y = sum(alpha[p:i]), sum(beta[q+1:j+1])
        charge += x*G[q] + y*F[i]
        wrong += x*G[j] + y*F[p]
        p, q = i, j
    assert (p, q) == (n, n)
    exact = sum(alpha[k]*G[k]+beta[k+1]*F[k+1] for k in range(n))
    assert charge <= exact
    return charge, wrong, exact, simultaneous


def check_paths():
    # A cost spike at a moving endpoint in each direction.
    F = [100]*6 + [0]
    G = [0] + [101]*5 + [100]
    alpha = [1] + [0]*6
    beta = [0]*6 + [1]
    result = check_path(F, G, alpha, beta, 3)
    assert result[:3] == (0, 200, 0)
    rng = Random(107251)
    count = simultaneous = reversed_failures = 0
    for _ in range(600):
        n = rng.randrange(9, 87)
        h = rng.randrange(2, n)
        F, G = [[rng.randrange(6)**2 for _ in range(n+1)] for _ in range(2)]
        alpha, beta = [[rng.randrange(4) for _ in range(n+1)] for _ in range(2)]
        if count % 3 == 0:
            h = n//2
            F = [100]*n + [0]
            G = [0] + [101]*(n-1) + [100]
            alpha = [rng.randrange(1, 4)] + [0]*n
            beta = [0]*n + [rng.randrange(1, 4)]
        _, bad, exact, common = check_path(F, G, alpha, beta, h)
        count += 1
        simultaneous += common
        reversed_failures += bad > exact
    print("Sampled paths including endpoint tests, simultaneous moves, failures in reverse order:",
          count, simultaneous, reversed_failures)
    print("Endpoint example (correct, reversed, target):", result[:3])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that the checks are active.")
    check_pencils()
    check_intervals()
    check_paths()
