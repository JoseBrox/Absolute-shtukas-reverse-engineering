#!/usr/bin/env python3
"""AP-007.34x8j31. Finite tests, Python 3.11+ with assertions enabled.

All decisions use integers or fractions. The finite fields test submodular
optimization. The metric projection argument for sign changes uses
characteristic zero and is not inferred from these finite fields.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from random import Random

counts = Counter()
rng = Random(731311)
ZERO = frozenset([0])
X = frozenset(range(8))


def join(a, b):
    return frozenset(x ^ y for x in a for y in b)


def rank(a):
    assert len(a) in (1, 2, 4, 8)
    return len(a).bit_length() - 1


def spaces():
    found = {ZERO}
    for v in range(1, 8):
        found |= {join(a, {0, v}) for a in found}
    return sorted(found, key=lambda a: (len(a), sorted(a)))


SPACES = spaces()
R = {a: rank(a) for a in SPACES}
CHAINS = [(a, b, X) for a in SPACES for b in SPACES
          if R[a] == 1 and R[b] == 2 and a < b]
assert len(SPACES) == 16 and len(CHAINS) == 21


def step(x, s):
    return next((a for u, a in x if u >= s), ZERO)


def flag(chain, heights):
    return sorted({Q(b): a for a, b in zip(chain, sorted(heights, reverse=True))}.items())


def sample(low=-3, high=3):
    return flag(rng.choice(CHAINS), [rng.randint(low, high) for _ in range(3)])


def pair(x, y):
    """The actual two-chain grid, with both signs of height retained."""
    result = []
    a0 = ZERO
    for s, a in reversed(x):
        b0 = ZERO
        for t, b in reversed(y):
            mass = R[a & b] + R[a0 & b0] - R[a & b0] - R[a0 & b]
            assert mass >= 0
            result.extend([(s, t)] * mass)
            b0 = b
        a0 = a
    assert len(result) == 3
    return result


def diff(x, y):
    return sorted([s - t for s, t in pair(x, y)], reverse=True)


def reward(x):
    out = {}
    for a in SPACES:
        last, total = ZERO, Q(0)
        for t, b in reversed(x):
            total += t * (R[a & b] - R[a & last])
            last = b
        out[a] = total
    return out


def submod(c):
    assert c[ZERO] == 0
    return all(c[a] + c[b] >= c[a & b] + c[join(a, b)]
               for a, b in product(SPACES, repeat=2))


def norm2(x):
    return sum(a * a for a in x)


def majorized(a, b, weak=False):
    a, b = sorted(a, reverse=True), sorted(b, reverse=True)
    assert len(a) == len(b)
    assert all(sum(a[:i]) <= sum(b[:i]) for i in range(1, len(a) + 1))
    if not weak:
        assert sum(a) == sum(b)


def add(*laws):
    return [sum(c) for c in zip(*[sorted(row, reverse=True) for row in laws])]


def chain_check(c, law):
    for chain in CHAINS:
        b = [c[a] for a in (ZERO,) + chain]
        majorized([t - s for s, t in zip(b, b[1:])], law)
        counts["chain majorizations"] += 1


def optimizer(c, tau, above=None, cut=Q(0)):
    """Find all breakpoints by intersecting the minimum lines for each rank."""
    systems = [c] if above is None else [c, above]
    points = {cut}
    for cost in systems:
        m = [min(cost[a] for a in SPACES if R[a] == i) for i in range(4)]
        for i, j in combinations(range(4), 2):
            points.add((m[i] - m[j]) / (tau * (j - i)))
    change = {}
    for s in sorted(points):
        cost = c if above is None or s <= cut else above
        scores = {a: cost[a] + tau * s * R[a] for a in SPACES}
        v = min(scores.values())
        winners = [a for a in SPACES if scores[a] == v]
        a = max(winners, key=R.get)
        assert all(b <= a for b in winners)
        if a != ZERO:
            change[a] = s
    ans = sorted((s, a) for a, s in change.items())
    assert ans[0][1] == X and all(a > b for (_, a), (_, b) in zip(ans, ans[1:]))
    return ans


def cost(x, c):
    prev, total = ZERO, Q(0)
    for t, a in reversed(x):
        total += t * (c[a] - c[prev])
        prev = a
    return total


def tail(x, s):
    return cost([(max(0, t-s), a) for t, a in x], R)


def compare():
    for _ in range(180):
        x, y = sample(), sample()
        u, v, z, j, k = [sample(0, 5) for i in range(5)]
        tau = Q(rng.randint(1, 5), rng.randint(1, 3))
        cut = Q(rng.randint(-6, 6), 3)
        px, py, pu, pv, pz, pj, pk = map(reward, (x, y, u, v, z, j, k))
        c = {a: -tau*px[a] - pu[a] - pz[a] for a in SPACES}
        d = {a: -tau*py[a] - pv[a] - pz[a] for a in SPACES}
        assert submod(c) and submod(d)
        law = add([tau*b for b in diff(x, y)], diff(u, v))
        change = {a: d[a] - c[a] for a in SPACES}
        chain_check(change, law)
        first, second = optimizer(c, tau), optimizer(d, tau)
        moved = [tau*t for t in diff(first, second)]
        majorized(moved, law)
        assert norm2([a-b for a, b in zip(moved, law)]) <= norm2(law) - norm2(moved)
        counts["uniform displacements"] += 1

        # A common upward jump. Even a change supported at every height
        # can freeze a block at the cutoff.
        c0 = {a: c[a] - pj[a] for a in SPACES}
        d0 = {a: d[a] - pj[a] for a in SPACES}
        yp = optimizer(c0, tau, c, cut)
        yq = optimizer(d0, tau, d, cut)
        a = [tau*b for b in diff(yp, yq)]
        for sign in (-1, 1):
            majorized([max(0, sign*b) for b in a], [max(0, sign*b) for b in law], True)
        counts["common cutoffs"] += 1
        counts["cutoffs losing the mean"] += (sum(a) != sum(law))

        # Different jumps, keeping the changes on both open intervals.
        d1 = {a: d[a] - pk[a] for a in SPACES}
        ys = optimizer(d1, tau, d, cut)
        majorized([tau*abs(b) for b in diff(yp, ys)],
                  add(list(map(abs, law)), list(map(abs, diff(j, k)))), True)
        counts["different changes across a cutoff"] += 1

        # The profile variation is tested on two other flags.
        l, m = sample(), sample()
        pts = sorted({t for t, _ in l + m})
        val = sum((b-a) * abs(change[step(l, b)] - change[step(m, b)])
                  for a, b in zip(pts, pts[1:]))
        rhs = sum(f*g for f, g in zip(sorted(map(abs, law)), sorted(map(abs, diff(l, m)))))
        assert val <= rhs
        counts["absolute variations"] += 1

        # One denominator. Check support on the diagonal and one axis.
        h = rng.choice(SPACES)
        vt = [(Q(0), X)] + [(s, a & h) for s, a in u if s > 0]
        assert all(s == t or t == 0 for s, t in pair(u, vt))
        for power in (1, 2, 3, 5):
            last, integral = ZERO, Q(0)
            for s, a in reversed(u):
                integral += s**power * (R[a] - R[a & h] - R[last] + R[last & h])
                last = a
            assert integral == sum(d**power for d in diff(u, vt))
            counts["quotient moments"] += 1


def response(c, d, x, tau, surcharge):
    g = {a: d[a] - c[a] for a in SPACES}
    y, z = optimizer(c, tau), optimizer(d, tau)
    law = [g[a] - g[b] for chain in CHAINS
           for a, b in zip(chain, (ZERO,) + chain[:-1])]
    bound = max(norm2(law[j:j+3]) for j in range(0, len(law), 3))
    pts = sorted({s for s, _ in y + z + x})

    def w(s):
        return tau * (tail(y, s) - tail(z, s))

    def optimum(f, u, s):
        if s is None:
            v = u
        else:
            p = {a: f[a] + surcharge * R[a] for a in SPACES}
            v = optimizer(f, tau, p, s)
        return (cost(v, f) + tau * sum(t*t for _, t in pair(x, v))/2
                + (0 if s is None else surcharge * tail(v, s)))

    area, err = Q(0), Q(0)
    pts = sorted(set(pts + [Q(0)]))
    for a, b in zip(pts, pts[1:]):
        area += (b-a)*((w(a) + w(b))/2 - (g[X] if b <= 0 else 0))
        left, right = w(a) - g[step(x, b)], w(b) - g[step(x, b)]
        if left*right < 0:
            err += (b-a)*(left*left+right*right)/(2*(abs(left)+abs(right)))
        else:
            err += (b-a)*(abs(left)+abs(right))/2
    assert area == optimum(d, z, None) - optimum(c, y, None)
    if err > bound/(2*tau):
        assert (err - bound/(2*tau))**2 <= bound*min(norm2(diff(y, x)), norm2(diff(z, x)))
    counts["signed area and error"] += 1
    counts["nonmonotone signed responses"] += (
        any(w(a) < w(b) for a, b in zip(pts, pts[1:])) and
        any(w(a) > w(b) for a, b in zip(pts, pts[1:])))

    for s in (Q(-1, 2), Q(0), Q(2, 3)):
        for f, u in ((c, y), (d, z)):
            assert -tau*tail(u, s) == min(f[a] + tau*s*R[a] for a in SPACES)
        # Integrate the derivative of the interpolated subspace minimum.
        # All pairwise crossings of its affine functions are included.
        base = {a: c[a] + tau*s*R[a] for a in SPACES}
        times = {Q(0), Q(1)}
        for a, b in combinations(SPACES, 2):
            if g[a] != g[b]:
                t = (base[a]-base[b])/(g[b]-g[a])
                if 0 < t < 1:
                    times.add(t)
        times = sorted(times)
        envelope = sum((b-a)*g[min(SPACES, key=lambda e: base[e]+(a+b)/2*g[e])]
                       for a, b in zip(times, times[1:]))
        assert envelope == w(s)
        counts["interpolated envelopes"] += 1

        # No derivatives are needed for the moving average formula.
        right = s + surcharge/tau
        knots = sorted({s, right} | {u for u in pts if s < u < right})
        area = sum((b-a)*(w(a)+w(b))/2 for a, b in zip(knots, knots[1:]))
        obs = optimum(d, z, s) - optimum(c, y, s)
        assert area == optimum(d, z, None) - optimum(c, y, None) - obs

        # Quadratic interpolation on each side recovers an exact one-sided
        # derivative even at a cutoff coincident with an optimizer height.
        eps = min([t - a for t in pts for a in (s, right) if t > a] + [Q(1)])/3
        v, u = [optimum(d, z, a) - optimum(c, y, a) for a in (s+eps, s+2*eps)]
        assert (-3*obs + 4*v - u)/(2*eps) == w(s) - w(right)
        counts["one surcharge inversions"] += 1


def signed():
    for _ in range(32):
        x = sample()
        px, pu, pv, pf = map(reward, (x, sample(), sample(), sample()))
        tau = Q(rng.randint(1, 6), 2)
        c = {a: -tau*px[a] - pu[a] - pf[a] for a in SPACES}
        d = {a: -tau*px[a] - pv[a] - pf[a] for a in SPACES}
        response(c, d, x, tau, Q(3, 2))
    assert counts["nonmonotone signed responses"] > 0


def fixed_penalty():
    """One line. Maximize by choosing a price giving exact contact."""
    lam = Q(7)
    charge = Q(3, 2)
    for x, g, t, s in product(range(-4, 5), (Q(-3), Q(1, 2), Q(4)),
                              (Q(1), Q(3, 2)), (Q(-2), Q(0), Q(1, 3))):
        y = max(x-(g+charge)/t, min(s, x-g/t))
        target = g*y + charge*max(0, y-s) + t*(y-x)**2/2
        root = t*(y-x)
        best = root-lam if root > 0 else root+lam
        assert abs(best) <= lam
        for b in {best, -lam, lam, Q(0), -lam/2, lam/2}:
            a = s-b/t
            if g+b > lam or g+b+charge < -lam:
                assert b != best
                continue
            j = min((g+b)*z + charge*max(0, z-a) + lam*abs(z-x) for z in (x, a))
            score = j - b*(x-g/t) + (b*b-lam*lam)/(2*t)
            assert score <= target
            if b == best:
                assert score == target
                counts["one penalty maxima"] += 1


def generated(gens, mod):
    elements = {(0,)*len(mod)}
    for g in gens:
        old = elements.copy()
        for v in old:
            w = tuple((x+y) % m for x, y, m in zip(g, v, mod))
            while w not in elements:
                elements.add(w)
                w = tuple((x+y) % m for x, y, m in zip(g, w, mod))
    size = len(elements)
    assert size & (size - 1) == 0
    return size.bit_length()-1


def local():
    bases = []
    for order in permutations(range(3)):
        for a, b in product((0, 1, 2), repeat=2):
            cols = ((1, a, b), (0, 1, a), (0, 0, 1))
            bases.append([cols[i] for i in order])
    for e in ((-1, 0, 2), (2, -2, 1), (-2, -1, 0), (0, 1, 2), (1, 1, 1)):
        k0 = min(0, min(e))
        mod = [2**(j-k0) for j in e]
        for cols in bases:
            prev, change = 0, []
            for i in range(1, 4):
                val = generated(cols[:i], mod) + k0*i
                change.append(val-prev)
                prev = val
            majorized(change, e)
            counts["primitive lattice chains"] += 1
        tailmass = []
        for k in range(min(e)-1, max(e)+2):
            mod = [2**max(j-k, 0) for j in e]
            g = generated(bases[-1], mod)
            assert g == sum(max(0, j-k) for j in e)
            tailmass.append(g)
        tails = [a-b for a, b in zip(tailmass, tailmass[1:])]
        for k, (a, b) in enumerate(zip(tails, tails[1:]), min(e)):
            assert a-b == e.count(k)
            counts["elementary divisor masses"] += 1
    for k in range(1, 7):
        assert generated([(2,)], (2**k,)) == k - 1
        assert generated([(1,)], (2**k,)) == k
        assert all(v % 2**k == 0 for v in range(2**(k+1)) if (2*v) % 2**(k+1) == 0)
        assert any(v != 0 and (2*v) % 2**k == 0 for v in range(2**k))
        counts["ambient image and radical tests"] += 1


def det(a):
    if not a:
        return 1
    return sum((-1)**i * c * det([row[:i]+row[i+1:] for row in a[1:]])
               for i, c in enumerate(a[0]))


def real():
    for n in range(2, 7):
        rows = [[(i+1)**j for j in range(n)] for i in range(n)]
        for k in range(1, n+1):
            for sub in combinations(rows, k):
                assert det([row[:k] for row in sub]) != 0
                counts["leading minors"] += 1
        for _ in range(20):
            b = sorted([rng.randint(-9, 9) for _ in range(n)], reverse=True)
            b = [v-Q(sum(b), n) for v in b]
            r = sorted([Q(rng.randint(0, 7), 7) for _ in range(n)], reverse=True)
            assert sum(a*t for a, t in zip(b, r)) >= 0
            tau = Q(5, 3)
            z = [-a/tau for a in b]
            assert sum(a*t for a, t in zip(b, z)) + tau/2*norm2(z) == -norm2(b)/(2*tau)
            counts["sharp mixing examples"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    compare()
    signed()
    fixed_penalty()
    local()
    real()
    for name in sorted(counts):
        print(f"{counts[name]:6d}  {name}")
