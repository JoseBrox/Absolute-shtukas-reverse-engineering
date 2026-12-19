#!/usr/bin/env python3
"""Independent CP404 coefficient and phase controls, no geometric extrapolation.

A monic lane is (slot j, coefficient p-valuation v). V^7=6^p adds
p per exponent wrap in the embedded/native changed order. T uses U^7=6.
"""
from itertools import product


def profile(p, mode):
    s = 1 if mode == "old" else p
    emb = mode == "embedded"
    phase = (lambda q: s*q[0]+7*q[1]) if emb else (lambda q: q[0]+7*q[1])
    val = int(p == 2)

    def I(k):
        g = k if emb else s*k
        return {(j, (p if emb else 1)*((g-j+6)//7)+v)
                for j in range(7) for v in range(10)
                if (g-j+6)//7 >= 0}

    def mul(a, b, d=0):
        q, r = divmod(a[0]+b[0], 7)
        return r, a[1]+b[1]+(p if emb else 1)*q+d

    def J(k):
        return {(j,v+val) for j,v in I(2*k)} | I(k+7)

    C = I(7)-J(5)
    K = J(4)&C
    K = sorted((q for q in K if phase(q)<55), key=phase)
    pairs = list(product(I(4), I(4)))
    anchor = list(product(I(7), I(4)))
    out = {}
    for q in K:
        xs = {x for x,y in pairs if mul(x,y,val)==q}
        hs = {x for x,y in anchor if mul(x,y)==q}
        xs |= {y for x,y in anchor if mul(x,y)==q}

        def maxima(pairs, v):
            return max((v(x)+1 for x in pairs), default=0)

        out[phase(q)] = (
            maxima(xs, phase), maxima(hs, phase),
            q[1]+1, maxima(xs, lambda x:x[1]), maxima(hs, lambda x:x[1])
        )
        for h,e in product(range(8),range(56)):
            assert any(x[1]>=h for x in xs) == (0 <= h < out[phase(q)][3])
            assert any(phase(x)>=e for x in hs) == (0 <= e < out[phase(q)][1])
    return out


if __name__ == "__main__":
    expect = {
        (2,"old"): {11:(5,8)},
        (2,"embedded"): {22:(9,15),23:(9,0),25:(11,0)},
        (2,"saturated"): {22:(9,15),23:(10,16)},
        (3,"old"): {8:(5,0),9:(6,0)},
        (3,"embedded"): dict(zip((24,27,31,34,38,41),
                                 ((x,0) for x in (13,16,20,23,27,30)))),
        (3,"saturated"): {e:(e-11,0) for e in range(24,30)},
    }
    for (p,mode), ref in expect.items():
        out=profile(p,mode)
        assert {k:v[:2] for k,v in out.items()}==ref, (p,mode,out)
        if mode=="embedded":
            native=[v[2:] for v in out.values()]
            if p==2:
                assert native==[(3,1,3),(4,1,0),(4,1,0)], native
            else:
                assert native==list(zip((4,4,5,5,6,6),(1,1,2,2,3,3),(0,)*6)), native
        print(p,mode,out)
    print("PASS: CP404 six local clocks; changed-order native vs inherited masks")
