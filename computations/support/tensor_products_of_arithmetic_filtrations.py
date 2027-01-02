#!/usr/bin/env python3
"""AP-007.34x8j32. Finite tests, Python 3.11+ with assertions enabled.

All decisions use integers or fractions. The rank tests enumerate spaces,
including subspaces not spanned by pure tensors. They do not model number
field limit arguments or the infinite conditioned walk.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, permutations, product

hits = Counter()
ZERO = frozenset([0])
X = frozenset(range(4))
Z = frozenset(range(16))


def rank(a):
    assert len(a) in (1, 2, 4, 8, 16)
    return len(a).bit_length() - 1


@cache
def join(a, b):
    return frozenset(i ^ j for i in a for j in b)


def span(vectors):
    a = ZERO
    for v in vectors:
        if v not in a:
            a = join(a, frozenset([0, v]))
    return a


def spaces(full):
    out = {ZERO}
    for v in full:
        out |= {join(a, frozenset([0, v])) for a in out}
    return sorted(out, key=lambda a: (rank(a), sorted(a)))


def vector(x, y):
    return (x & 1) * y + (x >> 1) * (y << 2)


@cache
def box(a, b):
    return span(vector(x, y) for x in a for y in b)


XS, ZS = spaces(X), spaces(Z)
LINES = XS[1:-1]
assert (len(XS), len(ZS)) == (5, 67)


def reward(a, weighted_basis):
    # Filter by weights in a concrete basis and intersect actual subspaces.
    total, d, step = 0, 0, ZERO
    for height, v in sorted(weighted_basis, reverse=True):
        step = join(step, frozenset([0, v]))
        fresh = rank(a & step)
        total += (fresh - d) * height
        d = fresh
    assert a <= step
    return total


def axes(line, upper, lower):
    return ((upper, next(iter(line - ZERO))), (lower, min(X - line)))


def tensor(x, y):
    return tuple((i + j, vector(a, b)) for i, a in x for j, b in y)


def rewards(flag, subs):
    return {a: reward(a, flag) for a in subs}


def slopes(cost, bot, top):
    # Start below all knots, then take the first competing larger step,
    # including the final tie. Verify all competing spaces at every knot.
    allowed = [a for a in cost if bot <= a <= top]
    v = bot
    result = []
    while v < top:
        price = min(Q(cost[a] - cost[v], rank(a) - rank(v))
                    for a in allowed if v < a)
        values = {a: cost[a] - price * rank(a) for a in allowed}
        assert values[v] == min(values.values())
        w = ZERO
        for a in allowed:
            if values[a] == values[v]:
                w = join(w, a)
        assert values[w] == values[v] and v < w
        assert not result or result[-1][0] < price
        result.append((price, w))
        v = w
    return result


INTERVALS = [(a, b) for a in XS for b in XS if a < b]


def check_product(f, g, h):
    # Compare every original product interval and its induced subspaces
    # directly. No tensor calculation is used in the two calls on h.
    sx = {(a, b): slopes(f, a, b) for a, b in INTERVALS}
    sy = {(c, d): slopes(g, c, d) for c, d in INTERVALS}
    for (a, b), (c, d) in product(INTERVALS, repeat=2):
        bottom = join(box(a, d), box(b, c))
        top = box(b, d)
        actual = slopes(h, bottom, top)
        x, y = sx[a, b], sy[c, d]
        expect = []
        w = bottom
        for t in sorted({i + j for i, _ in x for j, _ in y}):
            for (i, u), (j, v) in product(x, y):
                if i + j == t:
                    w = join(w, box(u, v))
            expect.append((t, w))
        assert actual == expect
        hits["product intervals"] += 1
        hits["slope knots"] += len(actual)


def tests():
    # The two lists have no common basis within either factor.
    for lines in permutations(LINES):
        for sizes in ((1, 1, 1), (2, 3, 5), (1, 6, 2), (6, 1, 1)):
            for powers in ((1, 1, 1), (3, 1, 2), (4, 2, 1)):
                xs = [axes(l, a - i, -i) for i, (l, a)
                      in enumerate(zip(LINES, sizes))]
                ys = [axes(l, a + 1, 1) for l, a in zip(lines, powers)]
                pairs = list(zip(xs, ys))
                if powers[0] != 1:
                    pairs.append((axes(lines[0], 4, -2), axes(lines[1], 0, 0)))
                f = {a: -sum(reward(a, x) for x, _ in pairs) for a in XS}
                g = {a: -sum(reward(a, y) for _, y in pairs) for a in XS}
                h = {a: -sum(reward(a, tensor(x, y)) for x, y in pairs)
                     for a in ZS}
                check_product(f, g, h)
                yield f, g, h


def controls():
    e1, e2 = 1, 2
    a = span([vector(e1, e2) ^ vector(e2, e1)])
    x = ((1, e1), (0, e2))
    o = ((0, e1), (0, e2))
    assert reward(a, tensor(x, x)) == 1
    assert reward(a, tensor(x, o)) == reward(a, tensor(o, x)) == 0
    # After multiplying by four and exponentiating, the bad inequality
    # on the union of mass 3/4 is precisely (4/3)^3 < 4.
    assert Q(4, 3) ** 3 < 4
    hits["strict controls"] += 2


def supporting(g, mark):
    # Return two basis vectors weighted by COST slopes. Mark is a
    # prescribed proper step or ZERO when the target is constant.
    if mark == ZERO:
        first_price, first = slopes(g, ZERO, X)[0]
        if first == X:
            return axes(LINES[0], first_price, first_price)
    else:
        first = mark
        first_price = g[mark]
    return axes(first, first_price, g[X] - first_price)


def norm2(x):
    return sum(i * i for i, _ in x)


def check_minimal():
    for full in range(-3, 4):
        # Twice integer costs, so the slope list has integer entries.
        choices = [axes(l, j, 2 * full - j)
                   for l in LINES for j in range(full, 17)]
        by_total = [(e, rewards(e, XS)) for e in choices]
        for vals in product(range(-3, 5), repeat=3):
            if sum(vals) - max(vals) < full:
                continue
            g = {ZERO: 0, X: 2 * full,
                 **{l: 2 * v for l, v in zip(LINES, vals)}}
            feasible = [(e, p) for e, p in by_total
                        if all(p[a] <= g[a] for a in XS)]
            for mark in XS[:-1]:
                b = supporting(g, mark)
                assert reward(mark, b) == g[mark]
                assert all(reward(a, b) <= g[a] for a in XS)
                possible = [norm2(e) for e, p in feasible if p[mark] == g[mark]]
                assert possible and norm2(b) == min(possible)
                hits["least corrections"] += 1


def optimal(cost, target, tau, top):
    charged = {a: cost[a] - tau * reward(a, target) for a in cost}
    flag, previous, mass = [], ZERO, 0
    for p, sub in slopes(charged, ZERO, top):
        v = (rank(sub) - rank(previous)) * (-p / tau)
        mass += v
        flag.append((-p / tau, sub))
        previous = sub
    assert mass == sum(i for i, _ in target) - Q(cost[top], tau)
    # Integrate the actual piecewise-constant steps and the target reward.
    result = Q(tau, 2) * norm2(target)
    prior = ZERO
    for h, sub in flag:
        result += h * (charged[sub] - charged[prior])
        result += Q(tau, 2) * (rank(sub) - rank(prior)) * h * h
        prior = sub
    return flag, result


def step(flag, t):
    return next((a for u, a in reversed(flag) if u >= t), ZERO)


def profile(flag, t):
    ans, i = 0, 0
    for u, a in flag:
        ans += max(u - t, 0) * (rank(a) - i)
        i = rank(a)
    return ans


def compare(f, g, h):
    # The extra scalar flag is lifted paired with zero. The initial charged
    # conditions do not have to be diagonal in its basis.
    zero = axes(LINES[0], 0, 0)
    x = axes(LINES[1], 3, -2)
    for mark in XS[:-1]:
        b = supporting(g, mark)
        y = axes(mark, 2, -1) if mark != ZERO else zero
        price = tensor(zero, b)
        corrected = {a: h[a] - reward(a, price) for a in h}
        for tau in (1, 3):
            row, val = optimal(f, x, tau, X)
            z, e = optimal(corrected, tensor(x, y), tau, Z)
            assert e == 2 * val + f[X] * sum(i for i, _ in y)
            levels = {u + j for u, _ in row for j, _ in y}
            assert levels == {u for u, _ in z}
            for t in levels:
                pred = ZERO
                for shift, v in y:
                    pred = join(pred, box(step(row, t - shift), span([v])))
                assert step(z, t) == pred
                assert profile(z, t) == sum(profile(row, t - j) for j, _ in y)
            hits["corrected optima"] += 1


def variance():
    # Exhaust the local estimate for these rational block data. Select
    # the least allowed semistability error from all the prefix inequalities.
    for sizes in product((1, 2, 4), repeat=3):
        p = [Q(t, sum(sizes)) for t in sizes]

        def mean(v):
            return sum(q * b for q, b in zip(p, v))

        def center(v):
            u = mean(v)
            return tuple(b - u for b in v)

        for ds in combinations_with_replacement((-2, 0, 1, 4), 3):
            d = center(ds)
            a = mean([v * v for v in d])
            for qs in product((-3, 0, 2), repeat=3):
                q = center(qs)
                for delta in (-1, 1):
                    eps = 0
                    for i in (1, 2):
                        v = sum(p[:i])
                        err = -sum(p[j] * (d[j] + delta * q[j])
                                   for j in range(i))
                        eps = max(eps, err / min(v, 1 - v))
                    b = mean([v * v for v in q])
                    # Check sqrt(a) <= sqrt(b) + eps without irrational arithmetic.
                    assert max(0, a - b - eps**2)**2 <= 4 * b * eps**2
                    hits["variance bounds"] += 1


if __name__ == "__main__":
    assert __debug__, "run with assertions enabled"
    controls()
    for costs in tests():
        compare(*costs)
    check_minimal()
    variance()
    print("All checks passed.")
    for name in sorted(hits):
        print(f"{name}: {hits[name]:,}")
