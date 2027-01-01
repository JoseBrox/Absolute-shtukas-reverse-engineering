#!/usr/bin/env python3
"""Exact finite tests for AP-007.34x8j29. Python 3.11+, no packages.

All the spaces, breakpoints, integrals and bounds in this program are exact.
These are finite examples. They do not model simultaneous arithmetic limits.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

counts = Counter()


class Spaces:
    """Subspaces of F_p^n, labelled by their actual vectors."""

    def __init__(self, p, n):
        self.p, self.n = p, n
        self.zero = frozenset({(0,)*n})
        self.X = frozenset(product(range(p), repeat=n))
        ranks = {p**k: k for k in range(n+1)}
        self.lines = {self.span(v) for v in self.X - self.zero}
        levels = [{self.zero}, self.lines]
        while len(levels) <= n:
            levels.append({self.join(U, V) for U in levels[-1]
                           for V in self.lines if not V <= U})
        self.spaces = [U for level in levels for U in
                       sorted(level, key=lambda a: sorted(a))]
        self.rank = {U: ranks[len(U)] for U in self.spaces}
        self.r = self.rank.__getitem__
        assert levels[n] == {self.X}

    def span(self, *vectors):
        p = self.p
        return frozenset(tuple(sum(x*y for x, y in zip(coef, col)) % p
                               for col in zip(*vectors))
                         for coef in product(range(p), repeat=len(vectors)))

    @lru_cache(maxsize=None)
    def join(self, U, V):
        return frozenset(tuple((x+y) % self.p for x, y in zip(a, b))
                         for a in U for b in V)


def flag(S, items):
    """Pairs (height, cumulative upper subspace) in decreasing height."""
    result = []
    prev = S.zero
    for t, A in items:
        assert prev <= A
        if prev == A:
            continue
        if result:
            assert result[-1][0] >= t
            if result[-1][0] == t:
                result.pop()
        result.append((Q(t), A))
        prev = A
    assert prev == S.X
    return tuple(result)


def step(S, x, t):
    return next((A for h, A in reversed(x) if h >= t), S.zero)


def integral(S, x, f):
    prev, total = S.zero, Q(0)
    for t, A in x:
        total += t*(f(A)-f(prev))
        prev = A
    return total


def pairing(S, x, z):
    return integral(S, x, lambda A: integral(S, z, lambda B: S.r(A & B)))


def distance2(S, x, z):
    return pairing(S, x, x)+pairing(S, z, z)-2*pairing(S, x, z)


def intervals(points):
    a = sorted(set(points))
    return list(zip(a, a[1:]))


class Minimum:
    """Minimize simultaneously over all actual subspaces, at all slopes u."""

    def __init__(self, S, cost, x, tau):
        self.S, self.cost, self.tau = S, cost, tau
        self.a = {U: cost[U]-tau*integral(S, x, lambda B: S.r(U & B))
                  for U in S.spaces}
        lowest = [min(self.a[U] for U in S.spaces if S.r(U) == j)
                  for j in range(S.n+1)]
        cuts = sorted({(lowest[i]-lowest[j])/(j-i) for i in range(S.n)
                       for j in range(i+1, S.n+1)}, reverse=True)
        jumps = []
        prev = S.zero
        for t in cuts:
            best = min(a+t*j for j, a in enumerate(lowest))
            choices = [U for U in S.spaces if self.a[U]+t*S.r(U) == best]
            high = max(choices, key=S.r)
            low = min(choices, key=S.r)
            assert all(low <= U <= high for U in choices) and low == prev
            if high != prev:
                jumps.append((t/tau, high))
                counts["endpoint jumps"] += 1
            prev = high
        self.y = flag(S, jumps)

    def value(self, u):
        return min(a+u*self.S.r(U) for U, a in self.a.items())


def clipped_variance(bs, width):
    pts = sorted(set(bs) | {b+width for b in bs})
    candidates = set(pts)
    for a, b in intervals(pts):
        mid = (a+b)/2
        ends = [z for z in bs if mid < z]+[z+width for z in bs if mid > z+width]
        if ends:
            candidates.add(sum(ends)/len(ends))
    return min(sum(max(t-c, c-width-t, 0)**2 for t in bs) for c in candidates)


def area_abs(y, z, width):
    if y*z >= 0:
        return (abs(y)+abs(z))*width/2
    return (y*y+z*z)*width/(2*abs(y-z))


def check(S, x, tau, c0, c1, bs):
    r, n = S.r, S.n
    q = {A: c1[A]-c0[A] for A in S.spaces}
    g, W = c0[S.X], q[S.X]
    for A, B in product(S.spaces, repeat=2):
        J, K = S.join(A, B), A & B
        assert q[K] <= q[A] <= q[J]
        for c in (c0, c1):
            assert c[A]+c[B] >= c[J]+c[K]
        counts["subspace pairs"] += 1
    base = Minimum(S, c0, x, tau)
    strict = Minimum(S, c1, x, tau)
    y0, y1 = base.y, strict.y
    p0, p1 = (lambda t: step(S, y0, t)), (lambda t: step(S, y1, t))
    pts = [0]+[t for z in (y0, y1, x) for t, _ in z]
    w = lambda t: strict.value(tau*t)-base.value(tau*t)
    b = sum(bs)/len(bs)
    prices = set(bs) | {b, Q(0)}
    grid = intervals(pts+[j/tau for j in prices])
    mass = moment = cost = spread = total = Q(0)
    err = errors0 = errors1 = Q(0)
    call = {v: Q(0) for v in prices}
    for l, h in grid:
        t = (l+h)/2
        A, B = p0(t), p1(t)
        assert B <= A and p1(l) <= p0(l)
        assert q[B] <= w(t) <= q[A]
        assert q[p1(h)] <= w(h) <= q[p0(h)]
        assert w(l)-w(h) == tau*(h-l)*(r(A)-r(B))
        rho = tau*(r(A)-r(B))
        mass += rho*(h-l)
        moment += rho*(h-l)*t
        total += (w(l)+w(h)-2*(W if t <= 0 else 0))*(h-l)/2
        err += area_abs(w(l)-q[step(S, x, t)], w(h)-q[step(S, x, t)], h-l)
        errors0 += ((2*q[A]-w(l)-w(h))*(h-l))/2
        errors1 += ((w(l)+w(h)-2*q[B])*(h-l))/2
        for price in prices:
            call[price] += rho*(h-l)*max(Q(0), tau*t-price)
        spread += rho*(h-l)*(sum(max(Q(0), tau*t-z) for z in bs)
                             -len(bs)*max(Q(0), tau*t-b))
        counts["affine intervals"] += 1
    assert mass == W and moment == total
    assert w(grid[-1][1]) == 0 and w(grid[0][0]) == W

    def fixed(c, z):
        return integral(S, z, c.__getitem__)+tau*distance2(S, z, x)/2

    e0, e1 = fixed(c0, y0), fixed(c1, y1)
    assert total == e1-e0
    assert errors0 == integral(S, y0, q.__getitem__)-total
    assert errors1 == total-integral(S, y1, q.__getitem__)
    # For q monotone, |delta q| <= k times rank increment on a nested pair.
    k = max((q[B]-q[A])/(r(B)-r(A)) for A, B in
            product(S.spaces, repeat=2) if A < B)
    L2 = n*k*k
    assert 0 <= errors0 <= L2/(2*tau) and 0 <= errors1 <= L2/(2*tau)
    assert max(Q(0), err-L2/(2*tau))**2 <= L2*distance2(S, x, y0)

    @lru_cache(maxsize=None)
    def energy(v, z):
        return (fixed(c0, z)+v*integral(S, z, r)
                + integral(S, z, lambda A: q[A])
                - integral(S, tuple((min(0, t), U) for t, U in z), lambda A: q[A]))

    energies = {}
    competitors = [x, y0, y1]
    competitors += [flag(S, [(Q(3, 2), U), (Q(-1, 2), S.X)]) for U in S.spaces]
    for price in sorted(prices):
        d = price/tau
        y = flag(S, [(t-d, U) for t, U in y1 if t > d]
                 + [(0, p0(d))]+[(t-d, U) for t, U in y0 if t < d])
        assert w(d) == tau*(integral(S, x, r)-integral(S, y, r))-g-n*price
        E = energies[price] = energy(price, y)
        assert E == e0+price*(integral(S, x, r)-g/tau)-n*price**2/(2*tau)+call[price]/tau
        for z in competitors:
            assert energy(price, z)-E >= tau*distance2(S, y, z)/2
            counts["quadratic comparisons"] += 1
    V = sum((v-b)**2 for v in bs)
    Vw = clipped_variance(bs, W/n)
    extra = sum(energies[u] for u in bs)-len(bs)*energies[b]
    assert extra == (-n*V/2+spread)/tau
    assert -n*V/(2*tau) <= extra <= -n*Vw/(2*tau)
    counts["tensor corrections"] += 1
    counts["strict intermediate values"] += int(-n*V/(2*tau) < extra < -n*Vw/(2*tau))
    return extra, -n*V/(2*tau), -n*Vw/(2*tau)


def examples(p):
    S = Spaces(p, 3)
    a, b, c = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    d, e, f = (1, 1, 0), (0, 1, 1), (1, 1, 1)
    planes = [(S.span(a, b), S.span(d)), (S.span(b, c), S.span(e)),
              (S.span(f, a), S.span(a)), (S.span(d, c), S.span(f))]
    for j in range(8):
        u, v = planes[j % 4]
        s, t = planes[(j+1) % 4]
        A, B = [(a, d), (f, e), (b, c), (d, e)][(j+2) % 4]
        x = flag(S, [(Q(j+2, 2), S.span(A)), (Q(1-j, 3), S.span(A, B)),
                     (Q(-j-4, 2), S.X)])
        base = {Y: Q((j % 3)*S.r(Y)*(3-S.r(Y)), 7) for Y in S.spaces}

        def cost(L, R):
            return {Y: base[Y]-Q(2, 3)*S.r(Y & L)-Q(3, 5)*S.r(Y & R)
                    for Y in S.spaces}

        check(S, x, Q(j+3, 4), cost(u, s), cost(v, t),
              [Q(-3), Q(-1, 3), Q(1), Q(j+3, 3), Q(1)])


def sharp_scalar():
    S = Spaces(2, 1)
    for width in (Q(0), Q(1, 2), Q(2), Q(12)):
        for t in (Q(1), Q(3, 2)):
            for center, pos in ((Q(10), 1), (Q(0), 2)):
                x = flag(S, [((center+width/2)/t, S.X)])
                trial = check(S, x, t, {S.zero: Q(0), S.X: Q(0)},
                              {S.zero: Q(0), S.X: width}, list(map(Q, [-3, -1, 1, 3])))
                assert trial[0] == trial[pos]
                counts["sharp scalar cases"] += 1


def mixed_rows():
    # Project actual, possibly mixed, subspaces of two positions on the
    # very same sample of rank two. Exhaust all pairs of steps.
    S, B = Spaces(2, 2), Spaces(2, 4)
    line = S.span((1, 1))
    upper = frozenset(a+b for a in line for b in line)
    lower = frozenset(a+b for a in S.zero for b in S.zero)
    for U in B.spaces:
        proj = frozenset(v[:2] for v in U)
        ker = frozenset(v[2:] for v in U if v[:2] == (0, 0))
        assert S.r(proj)+S.r(ker) == B.r(U)
        for D, L in ((line, upper), (S.zero, lower)):
            assert B.r(U & L) <= S.r(proj & D)+S.r(ker & D)
        for A, C in product(S.spaces, repeat=2):
            target = frozenset(a+b for a in A for b in C)
            assert B.r(U & target) <= S.r(proj & A)+S.r(ker & C)
            counts["mixed projections"] += 1
        for V in B.spaces:
            x = flag(B, [(Q(5, 3), U), (Q(-1, 2), B.X)])
            y = flag(B, [(Q(1), V), (Q(-4, 3), B.X)])
            levels = sorted({t for z in (x, y) for t, _ in z}, reverse=True)
            join = flag(B, [(t, B.join(step(B, x, t), step(B, y, t))) for t in levels])
            meet = flag(B, [(t, step(B, x, t) & step(B, y, t)) for t in levels])
            assert distance2(B, join, meet) == distance2(B, x, y)
            counts["join-meet distances"] += 1


def single_penalty():
    """Optimize each possibly unbounded linear problem directly, including endpoints."""
    penalty = Q(7)
    for g, W, tau, x, s in product((Q(-4), Q(0), Q(3, 2)), (Q(0), Q(1), Q(5)),
                                  (Q(1), Q(3, 2)), map(Q, range(-4, 5)),
                                  (Q(-3), Q(-1, 3), Q(0), Q(3))):
        y = max(x-(g+W)/tau, min(x-g/tau, s))
        target = g*y+W*max(0, y-s)+tau*(y-x)**2/2
        root = tau*(y-x)
        assert abs(root) < penalty
        best = root-penalty if root > 0 else root+penalty
        assert abs(best) <= penalty
        prices = {best, -penalty, penalty, Q(0), Q(-7, 2), Q(7, 2)}
        for b in prices:
            a = s-b/tau
            if g+b > penalty or g+W+b < -penalty:
                assert b != best
                counts["unbounded linear problems"] += 1
                continue
            cost = lambda z: (g+b)*z+W*max(0, z-a)+penalty*abs(z-x)
            J = min(cost(a), cost(x))
            score = J-b*(x-g/tau)+(b*b-penalty**2)/(2*tau)
            assert score <= target
            if b == best:
                assert score == target
                counts["fixed penalty maxima"] += 1
            if g+b == penalty or g+W+b == -penalty:
                counts["flat linear tails"] += 1
            counts["finite linear problems"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for p in (2, 3, 5):
        examples(p)
    sharp_scalar()
    single_penalty()
    mixed_rows()
    assert counts["strict intermediate values"] > 0
    for name in sorted(counts):
        print(f"{counts[name]:6d}  {name}")
