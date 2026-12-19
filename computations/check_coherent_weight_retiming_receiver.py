#!/usr/bin/env python3
"""Exact physical, inherited-cutoff checks for the five-word retiming receiver."""

from itertools import product

from check_literal_bit_pasting import P, E, mask0, mask3


def layers(s, k, cap, embedded):
    if not embedded:
        return set(range(s * k, cap))
    return {s * (k + j) + 7 * m for j in range(7) for m in range(max(0, cap))
            if s * (k + j) + 7 * m < cap}


def length_formula(s, k, cap, embedded):
    if not embedded:
        return max(0, cap - s * k)
    return sum(max(0, (cap - s * (k + j) + 6) // 7) for j in range(7))


def mon(n):
    q, r = divmod(n, 7)
    return tuple(6 ** q if j == r else 0 for j in range(7))


def plus(*v):
    return tuple(map(sum, zip(*v)))


def scale(v, m):
    return tuple(m * x for x in v)


def shift(v, n):
    return plus(*(scale(mon(j + n), x) for j, x in enumerate(v)))


def expo(v, p):
    """Least live physical exponent in each occupied coefficient lane."""
    out = set()
    for r, x in enumerate(v):
        if x:
            h = 0
            while x % p == 0:
                x //= p
                h += 1
            out.add(r + 7 * h)
    return out


def van(v, p, cap):
    return all(n >= cap for n in expo(v, p))


def master(s, p, N, a, b, B, d, S, embedded):
    # Use actual raw lifts: e4=e5=0, f4=S; missing words recovered by total.
    lo, hi = N + s * min(a, b), N + s * max(a, b)
    Bs, Bl = shift(B, s * a), shift(B, s * b)
    x, X = shift(d, s * a), shift(S, s * a)
    t, T = shift(d, s * b), shift(S, s * b)
    dl = shift(plus(scale(B, 2), scale(shift(B, 2*s), 2),
                    scale(shift(d, 2*s), -1)), s*b)
    Sl = shift(plus(B, shift(B, 2*s), scale(shift(S, 2*s), -1)), s*b)
    Bdiff = plus(Bs, scale(Bl, -1))
    hdiff = shift(plus(x, scale(t, -1)), 2*s)
    pdiff = shift(plus(X, scale(T, -1)), 2*s)
    overlap = all(van(v, p, lo) for v in (Bdiff, hdiff, pdiff))
    if a >= b:
        # Fill the actual higher long word values from the actual higher short layer.
        dl_wanted = plus(scale(Bs, 2), scale(shift(Bs, 2*s), 2),
                         scale(shift(x, 2*s), -1))
        Sl_wanted = plus(Bs, shift(Bs, 2*s), scale(shift(X, 2*s), -1))
        actual = all(van(v, p, lo) for v in
                     (Bdiff, plus(dl, scale(dl_wanted, -1)), plus(Sl, scale(Sl_wanted, -1))))
    else:
        # Enumerate the actual high kernel by physical monic coefficient layers.
        high_src = {k+s*a for k in layers(s, 4, hi-s*a, embedded)}
        kern_low = {k for k in high_src if k < lo and van(shift(mon(k), 2*s), p, hi)}
        actual = van(Bdiff, p, lo) and all(
            {k for k in expo(plus(q, scale(r, -1)), p) if k < lo} <= kern_low
            for q, r in ((x, t), (X, T)))
    if a == b:
        assert overlap and actual
    else:
        assert overlap == (van(B, p, N) and van(d, p, N-2*s) and van(S, p, N-2*s))
        M = N-2*s if a > b else min(N, N+s*(b-a-2))
        assert actual == (van(B, p, N) and van(d, p, M) and van(S, p, M))
    return overlap, actual


def run():
    assert mask0 == {9, 10, 12} and mask3 == {3, 5, 9} and mask0 & mask3 == {9}
    assert [j for j, words in enumerate(E) if words <= mask0 | mask3] == [1, 2]
    assert P[(0, 1, 2, 3)][0, 4][1] == 9  # actual d, short slot 10
    for p, s, embedded in ((2,1,False),(3,1,False),(2,2,True),(2,2,False),
                           (3,3,True),(3,3,False)):
        z = (0,) * 7
        for N in range(1, 50):
            for k in (4, 5, 6, 7):
                assert len(layers(s, k, N, embedded)) == length_formula(s, k, N, embedded)
            # Test all shift orders and independent obstruction generators at fractional cutoffs.
            for a,b in ((0,0),(1,0),(0,1),(1,2),(0,2),(0,3),(2,1)):
                caps = {N, N-1, N-2*s, N-s, N+s}
                for n in sorted(layers(s, 4, N, embedded)):
                    if any(abs(n-j) <= 1 for j in caps) or n == 4*s:
                        master(s,p,N,a,b,z,mon(n),z,embedded)
                        master(s,p,N,a,b,z,z,mon(n),embedded)
                for n in sorted(layers(s, 7, N, embedded)):
                    if n >= N-2 or n == 7*s:
                        master(s,p,N,a,b,mon(n),z,z,embedded)
            # The fixed common-cap loss is exactly the kernel of actual multiplication.
            K = {k for k in layers(s,4,N,embedded) if van(shift(mon(k),s),p,N)}
            assert K == (layers(s,4,N,embedded)-layers(s,4,N-s,embedded))
            if K:
                tops = layers(s,4,N,embedded)
                restore = max(tops) + s + 1
                assert all(not van(shift(mon(k),s),p,restore) for k in tops)
                assert van(shift(mon(max(tops)),s),p,restore-1)
        N = 5*s+1
        assert master(s,p,N,0,1,z,mon(4*s),z,embedded) == (True,False)
        losses = [len(layers(s,4,7*h-s,embedded)-layers(s,4,7*h-2*s,embedded))
                  for h in range(1,10)]
        if s == 1:
            assert losses == [1]*9
        elif p == 2:
            assert losses == ([0,1]+[2]*7 if embedded else [0]+[2]*8)
        else:
            assert losses == ([0,0,1,2]+[3]*5 if embedded else [0,0]+[3]*7)
    print('Actual cuts, exact master/overlap profiles, coefficient gaps and fixed-read augmentation verified.')


if __name__ == '__main__':
    run()
