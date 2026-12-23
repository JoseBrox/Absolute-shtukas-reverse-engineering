#!/usr/bin/env python3
"""Exact finite integer-score controls for W's projected terminal row.

These are controls of the literal scalar/threshold algebra, not numerical
evaluations of the Gaussian law or a substitute for the ordinary model proof.
Python 3.10+; standard library only.
"""
from functools import reduce
from itertools import product
from math import gcd
from random import Random

RIGHT = ((1, 2, 0), (1, 0, 0), (1, 1, 1),
         (0, 1, 0), (1, 0, 3), (0, 0, 1))
QUOTAS = (2, 3, 7, 2, 3, 7)
UPPER = (105, 100, 95)
C = tuple(a-UPPER[-1] for a in UPPER)
FIXTURES = (((43, 66, 97), (44, 41, 43)),
            ((44, 68, 96), (42, 44, 45)))
PRIMES = (2, 3, 5, 7)


def literal_options(x, y, t, v):
    for r, column_R in enumerate(RIGHT):
        j = r // 2
        q = QUOTAS[r]
        cols_L = ((1, 0), (0, 1), (1, 1), (1, q))
        # The discarded S3-minus and left S2 score values are not used.
        right_score = None if r in (1, 3) else (x+t[j] if r % 2 == 0 else -x-t[j])
        for i, col_L in enumerate(cols_L):
            a = column_R[2] * col_L[0]
            if not a:
                continue
            assert right_score is not None
            left_score = (y+UPPER[j]+C[j], None, -y-v[j]+C[j], y+v[j]+C[j])[i]
            assert left_score is not None
            yield a, right_score, left_score


def literal_words(xs, ys, t, v):
    for word in product(*(literal_options(x, y, t, v) for x, y in zip(xs, ys))):
        coefficient = 1
        for a, _, _ in word:
            coefficient *= a
        yield coefficient, sum(w[1] for w in word), sum(w[2] for w in word)


def count_top(gains, deficit):
    if deficit <= 0:
        return 0
    for k, gain in enumerate(sorted(gains, reverse=True), 1):
        deficit -= gain
        if deficit <= 0:
            return k
    return None


def envelopes(xs, ys, t, v):
    d = t[2]-t[1]
    units = [max(x+t[1], -x-t[2]) for x in xs]
    highs = [abs(x+t[2]) for x in xs]
    gains = [min(d, max(0, 2*(x+t[2]))) for x in xs]
    assert gains == [p-q for p, q in zip(highs, units)]
    b2 = [C[1]+max(y+UPPER[1], -y-v[1]) for y in ys]
    b3 = [C[2]+max(y+UPPER[2], -y-v[2]) for y in ys]
    cost = [a-b for a, b in zip(b2, b3)]
    assert min(cost) >= 0
    return d, units, highs, gains, b2, b3, cost


def exact_screen(xs, ys, t, v, tr, tl):
    d, units, highs, gains, b2, _, cost = envelopes(xs, ys, t, v)
    nr = count_top(gains, tr-sum(units))
    m = gains.count(d)
    if tr-sum(units) <= m*d:
        assert nr == (max(0, tr-sum(units))+d-1)//d
    base = sum(x+t[1] for x in xs)
    q = [-2*x-t[1]-t[2] for x in xs]
    candidates = []
    for mask in range(1 << len(xs)):
        selected = [i for i in range(len(xs)) if mask >> i & 1]
        if sum(cost[i] for i in selected) > sum(b2)-tl:
            continue
        k = count_top([max(0, d-q[i]) for i in selected],
                      tr-base-sum(q[i] for i in selected))
        if k is not None:
            candidates.append(k)
    return nr, min(candidates, default=None)


def gcd_at(rows, tr, tl=None):
    return reduce(gcd, (a for a, r, l in rows
                        if r >= tr and (tl is None or l >= tl)), 0)


def length_from_gcd(d, p, h):
    # This is the exact length of the image of the scalar multiples mod p^h.
    size = p**h // gcd(d, p**h)
    length = 0
    while size > 1:
        assert size % p == 0
        size //= p
        length += 1
    return length


def run():
    rng = Random(27029)
    fibers = screens = layer_checks = cube_meet_checks = constrained = 0
    counts = set()
    for n in range(1, 5):
        specimens = [([-63]*n, [-69]*n), ([-96]*n, [-110]*n)]
        specimens += [(rng.choices(range(-138, 30), k=n),
                       rng.choices(range(-130, 55), k=n)) for _ in range(8)]
        for xs, ys in specimens:
            all_rows = [list(literal_words(xs, ys, *f)) for f in FIXTURES]
            ds = envelopes(xs, ys, *FIXTURES[0])
            _, units, highs, _, b2, b3, _ = ds
            tr_list = set((sum(units)-1, sum(units), sum(units)+1,
                           (sum(highs)+sum(units))//2, sum(highs), sum(highs)+1))
            tl_list = set((sum(b3)-1, sum(b3), (sum(b2)+sum(b3))//2,
                           sum(b2), sum(b2)+1))
            fibers += 1
            for tr, tl in product(sorted(tr_list), sorted(tl_list)):
                paired = []
                for fixture, rows in zip(FIXTURES, all_rows):
                    nr, k = exact_screen(xs, ys, *fixture, tr, tl)
                    ar, a = gcd_at(rows, tr), gcd_at(rows, tr, tl)
                    assert ar == (0 if nr is None else 3**nr)
                    assert a == (0 if k is None else 3**k)
                    screens += 1
                    counts.add(k if k is not None else "absent")
                    constrained += k != nr
                    for p, h in product(PRIMES, range(1, n+3)):
                        layer = length_from_gcd(a, p, h)-length_from_gcd(a, p, h-1)
                        assert layer == int(k is not None and (p != 3 or k < h))
                        layer_checks += 1
                    paired.append((a, k))
                (a0, k0), (a1, k1) = paired
                meet_generator = 0 if not a0 or not a1 else (a0*a1)//gcd(a0, a1)
                assert meet_generator == (0 if k0 is None or k1 is None else 3**max(k0, k1))
                cube_meet_checks += 1
    assert {0, 1, 2, 3, 4, "absent"} == counts
    print(f"{fibers} deterministic fibers; {screens} exact two-cut literal-word screens")
    print(f"{constrained} screens where the left cut changes the paid minimum or makes it absent")
    print(f"{layer_checks} finite p/depth scalar layer checks; {cube_meet_checks} paired projected meet checks")
    print("observed all exact paid counts 0,1,2,3,4 and absent")


if __name__ == "__main__":
    run()
