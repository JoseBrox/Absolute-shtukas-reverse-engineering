#!/usr/bin/env python3
"""Independent CP405 exact monic masks and small coefficient receiver replay."""
from itertools import product


def masks(p, mode):
    s = 1 if mode == "old" else p
    emb = mode == "embedded"
    lim = 70
    semi = ({s*i+7*j for i in range(lim//s+1) for j in range(lim//7+1)}
            if emb else set(range(lim+1)))
    I = lambda k: {s*k+e for e in semi if s*k+e<lim}
    shift = lambda S, v: {e+v for e in S if e+v<lim}
    two = 7 if p == 2 else 0
    j4 = shift(I(8), two)|I(11)
    j5 = shift(I(10),two)|I(12)
    K = j4-j5
    H = shift(I(8),two)-j5
    wH = shift(H,s)&K
    width = I(9)-I(10)

    # Recompute in finite actual seven-slot coefficient ideals, rather
    # than assuming the two semigroup masks share their finite profiles.
    step = s if emb else 1
    ik={}
    for k in (8,9,10,11,12):
        start = k if emb else s*k
        ik[k]={r:(s if emb else 1)*((start-r+6)//7) for r in range(7)}
    OJ5={r:min(ik[10][r]+int(p==2),ik[12][r]) for r in range(7)}
    OJ4={r:min(ik[8][r]+int(p==2),ik[11][r]) for r in range(7)}
    seg=lambda a,b: {step*r+7*v for r in range(7) for v in range(a[r],b[r])}
    assert width == seg(ik[9],ik[10])
    assert H == seg({r:ik[8][r]+int(p==2) for r in range(7)},OJ5)
    assert wH == shift(H,s)&seg(OJ4,OJ5)
    return s,H,wH,width


EXPECTED = {
    (2,"old"): ((),(),(9,)),
    (2,"embedded"): ((23,25),(25,),(18,25)),
    (2,"saturated"): ((23,),(),(18,19)),
    (3,"old"): ((8,9),(9,),(9,)),
    (3,"embedded"): ((24,27,31,34,38,41),(27,34,41),(27,34,41)),
    (3,"saturated"): (tuple(range(24,30)),(27,28,29),(27,28,29)),
}


def clipped_receiver(H, W, s, p):
    H, W = tuple(sorted(H)), tuple(sorted(W))
    caps = sorted({0, *(e+1 for e in H), *(e+1 for e in W)})
    vectors = list(product(list(product(range(p),repeat=len(W))),
                           list(product(range(p),repeat=len(H)))))
    ixH = {e:i for i,e in enumerate(H)}

    def cut(vec, support, cap):
        return tuple(v for v,e in zip(vec,support) if e<cap)

    for A,B,C,D in product(caps,repeat=4):
        U, V = max(A,B), max(C,min(A,B))
        to_shear, from_shear = {}, {}
        for u,d in vectors:
            wd=tuple(d[ixH[e-s]] for e in W)
            z=tuple((a-b)%p for a,b in zip(u,wd))
            once=(cut(z,W,A),cut(u,W,B),cut(wd,W,C))
            quad=cut(d,H,D)
            direct=(once,quad)
            shear=(cut(u if A<=B else z,W,U),quad,cut(wd,W,V))
            assert to_shear.setdefault(direct,shear)==shear
            assert from_shear.setdefault(shear,direct)==direct
        h4={e for e in H if e<D or (e+s in W and e+s<V)}
        assert len(to_shear)==p**(sum(e<U for e in W)+len(h4))
    return len(caps)**4*len(vectors)


if __name__ == "__main__":
    for (p,mode), expect in EXPECTED.items():
        s,H,W,width=masks(p,mode)
        assert tuple(tuple(sorted(S)) for S in (H,W,width))==expect
    n=clipped_receiver({23,25},{25},2,2)
    n+=clipped_receiver({8,9},{9},1,3)
    n+=clipped_receiver({38,41},{41},3,3) # highest actual two-lane slice
    n+=clipped_receiver({23},set(),2,2)
    assert 11 not in masks(2,"old")[1] and 22 not in masks(2,"embedded")[1]
    assert 7+4==11 and 8+4==12 and 14+8==22 and 15+8==23
    print(f"PASS: six monic phase profiles and {n} separate-clip exact image checks")
