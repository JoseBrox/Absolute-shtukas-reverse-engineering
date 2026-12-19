#!/usr/bin/env python3
"""Independent monic phase check for the CP402 whole fixed-word swap.

A lane threshold is a p-adic divisibility in the indicated O coefficient,
not an assumption that O/p is a field. Finite tests model physical images.
"""
from itertools import product


def membership(e, s, embedded):
    return e >= 0 and (not embedded or any(
        (e - 7*j) % s == 0 for j in range(e//7 + 1)
    ))


def phase_masks(p, mode, cap):
    s = 1 if mode == "old" else p
    emb = mode == "embedded"
    val = 7 if p == 2 else 0
    i = lambda k, e: membership(e - s*k, s, emb)
    j = lambda k, e: i(2*k, e - val) or i(k+7, e)
    es = range(cap)
    C = {e for e in es if i(7, e) and not j(5, e)}
    D = {e for e in es if i(7, e) and not j(4, e)}
    K = {e for e in es if j(4, e) and not j(5, e)}
    ov = {e for e in es if i(7, e) and not i(8, e)}
    return s, C, D, K, ov


def coefficient_masks(p, mode, cap):
    """Independent coefficient bounds using actual seven-slot reduction."""
    s = 1 if mode == "old" else p
    emb = mode == "embedded"
    val = int(p == 2)
    I = {}
    for k in (7, 8, 10, 11, 12):
        # In B use seven V slots: physical exponent s*r+7*a;
        # in T use seven U slots: physical exponent r+7*a.
        step = s if emb else 1
        g = k if emb else k*s
        I[k] = {}
        for j in range(7):
            q, r = divmod(g + j, 7)
            I[k][r] = (q*s if emb else q)
    J4 = {r: min(I[8][r]+val, I[11][r]) for r in range(7)}
    J5 = {r: min(I[10][r]+val, I[12][r]) for r in range(7)}

    def segment(A, B):
        return {step*r+7*v for r in range(7) for v in range(A[r], B[r])
                if step*r+7*v < cap}
    return s, segment(I[7], J5), segment(I[7], J4), segment(J4, J5), segment(I[7], I[8])


EXPECTED = {
    (2, "old"): ((), (7,8,9,10)),
    (3, "old"): ((9,), (7,9)),
    (2, "embedded"): ((25,), (14,16,18,20,21,25)),
    (2, "saturated"): ((), tuple(range(14,22))),
    (3, "embedded"): ((27,34,41), (21,27,28,34,35,41)),
    (3, "saturated"): ((27,28,29), (21,22,23,27,28,29)),
}


def poly_mul(a, b, mod):
    out = [0]*15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    phi15 = [1,-1,0,1,-1,1,0,-1,1]
    for i in range(14,7,-1):
        for j, y in enumerate(phi15):
            out[i-8+j] -= out[i]*y if j != 8 else out[i]
    return tuple(x % mod for x in out[:8])


def main():
    phase_checks = 0
    for (p, mode), (want_k, want_clock) in EXPECTED.items():
        s,C,D,K,ov = phase_masks(p, mode, 56)
        if p == 3 and mode != "old":
            assert tuple(sorted(ov)) == ((21,28,35) if mode == "embedded"
                                         else (21,22,23))
        W = {e+s for e in K} & C
        assert tuple(sorted(W)) == want_k
        recorded = {e for e in C if e in D or e+s in C}
        clock = [min(e if e in D else 1000, e+s if e+s in C else 1000)
                 for e in recorded]
        assert tuple(sorted(clock)) == want_clock
        for a,b in product(range(57), repeat=2):
            assert phase_masks(p,mode,b) == coefficient_masks(p,mode,b)
            _,Cb,Db,Kb,_ = coefficient_masks(p,mode,b)
            _,Ca,Da,Ka,_ = coefficient_masks(p,mode,a)
            reads = Da | {e for e in C if e+s in Cb}
            kernel = {e for e in C if e not in Da and e+s not in Cb}
            assert C-kernel == reads
            assert len(reads)-len(Da) == len({e for e in C-Da if e+s in Cb})
            if a == b:
                assert len(reads) == sum(t < a for t in want_clock)
                assert {e+s for e in Kb} & Cb == {e for e in want_k if e < b}
            phase_checks += 1

    eps = (-1,0,0,0,0,1,0,0)
    assert any(v % 3 for v in eps) and not any(poly_mul(eps,eps,3))
    # V^8=6^3*V so V^8, V^9 are at phases 24 and 27. 9 raises by 14.
    assert 8*3+14 == 38 and 9*3+14 == 41
    assert 38 in phase_masks(3,"embedded",39)[3]
    assert 41 not in phase_masks(3,"embedded",41)[1]
    assert 41 in phase_masks(3,"embedded",42)[1]
    assert 41 not in phase_masks(3,"saturated",42)[1]
    assert {25,26} <= phase_masks(3,"saturated",30)[3]
    assert not {25,26} & phase_masks(3,"embedded",30)[3]
    print(f"PASS: {phase_checks} unequal cap/order checks; six stable clocks; the actual cyclotomic nilpotent tip")


if __name__ == "__main__":
    main()
