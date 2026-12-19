#!/usr/bin/env python3
"""Exact monic and named-slot checks for the generated retiming comparison."""

from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_literal_bit_pasting import P, E, mask0, mask3

I = sp.eye(7)
U = sp.Matrix([[int(i == j + 1) if j < 6 else 6 * int(i == 0)
                for j in range(7)] for i in range(7)])
e = I[:, 0]


def valuation(x, p):
    x = abs(int(x))
    assert x
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def cok_length(m, p):
    return sum(valuation(x, p)
               for x in smith_normal_form(m, domain=ZZ).diagonal())


def image(base, added, p):
    return cok_length(base, p) - cok_length(base.row_join(added), p)


def cutoff(p, n):
    return sp.diag(*(p ** max(0, (n-r+6)//7) for r in range(7)))


def supports(s, k, n, emb):
    if not emb:
        return set(range(s*k, n))
    return {s*(k+j)+7*h for j in range(7) for h in range(max(0, n))
            if s*(k+j)+7*h < n}


def correction_masks(p, s, n, emb):
    q = 7 if p == 2 else 0
    return tuple(
        {x+q for x in supports(s, 2*k, n-q, emb)} |
        supports(s, k+7, n, emb)
        for k in (4, 5))


def tag_masks(p, s, n, emb, a, b):
    j4, j5 = correction_masks(p, s, n, emb)
    m = min(a, b)
    A = supports(s, 7+m, n, emb) - j5
    D = A - j4
    rel = {x+s*a for x in correction_masks(p, s, n-s*a, emb)[0]} - j5
    return A, D, rel


def matrix_check(p, s, N, emb, a, b):
    w = U**s
    B = sp.Matrix.hstack(*((w**j)*e for j in range(7))) if emb else I
    j4 = (2*w**8*B).row_join(w**11*B)
    j5 = (2*w**10*B).row_join(w**12*B)
    n = N+s*min(a,b)
    ns = N+s*a
    G = cutoff(p,n)
    C = j5.row_join(G)
    D = j4.row_join(G)
    Cs = j5.row_join(cutoff(p,ns))
    c = (w**a-w**b)*w**7*B
    z = w**a*j4
    A_mask, D_mask, rel = tag_masks(p,s,n,emb,a,b)
    _, _, rels = tag_masks(p,s,ns,emb,a,b)
    assert image(C,c,p) == len(A_mask)
    assert image(D,c,p) == len(D_mask)
    assert image(C,z,p) == len(rel)
    assert image(Cs,z,p) == len(rels)
    # Independent first-and-difference representation checked by a physical block Smith calculation.
    image_pair = c.col_join(c).row_join(z.col_join(sp.zeros(*z.shape)))
    image_pair = image_pair.row_join(sp.zeros(*z.shape).col_join(z))
    assert image(sp.diag(C,C), image_pair, p) == len(A_mask)+len(rel)
    assert cok_length(sp.diag(Cs,Cs),p)-cok_length(
        sp.diag(Cs,Cs).row_join(sp.diag(z,z)),p) == 2*len(rels)
    assert (len(A_mask)+2*len(rels))-(len(A_mask)+len(rel)) == len(rels)+len(rels-rel)
    # Check the monic intersection lifting lemma on physical coefficient ideals.
    masks = [min(valuation(x,p) for x in A.row(i) if x)
             for A in (j4,j5,w**(7+min(a,b))*B) for i in range(7)]
    for k in range(2):
        for i in range(7):
            u,v,g = masks[7*k+i],masks[14+i],max(0,(n-i+6)//7)
            assert max(min(u,g),min(v,g))==min(max(u,v),g)


def witness(p, s, N, emb, L, zs):
    j4,j5 = correction_masks(p,s,N,emb)
    def live(v, ideal):
        for i,x in enumerate(v):
            if x:
                k=i+7*valuation(x,p)
                if k<N and k not in ideal:
                    return True
        return False
    c = (U**s-I)*L
    gammas = [U**s*z for z in zs]
    return (not live(c,j4), not live(c,j5), all(not live(c+y,j5) for y in gammas))


def run():
    assert mask0 == {9,10,12} and mask3 == {3,5,9} and mask0 & mask3 == {9}
    assert [j for j,v in enumerate(E) if v <= mask0|mask3] == [1,2]
    assert P[(0,3,1,2)][2,4] == (5,10)  # actual short be, e in slot 10
    cases = ((2,1,False),(3,1,False),(2,2,True),
             (2,2,False),(3,3,True),(3,3,False))
    expected = (set(),{9},{25},set(),{27,34,41},{27,28,29})
    for (p,s,emb),stable in zip(cases,expected):
        for N in range(1,56):
            _,_,lo=tag_masks(p,s,N,emb,1,0)
            _,_,hi=tag_masks(p,s,N+s,emb,1,0)
            assert lo == {i for i in stable if i < N}
            assert hi-lo == {i for i in stable if N <= i < N+s}
        for N in (7,10,21,28,35,42):
            for a,b in ((1,0),(0,1),(2,1)):
                matrix_check(p,s,N,emb,a,b)
    z = sp.zeros(7,1)
    J = 2*U**8*e
    assert witness(3,1,9,False,J,(z,z)) == (True,False,False)
    assert witness(3,1,9,False,z,(z,J)) == (True,True,True)
    assert witness(3,1,10,False,z,(z,J)) == (True,True,False)
    assert witness(3,1,10,False,2*U**9*e,(J,J)) == (True,False,True)
    J_shift = 2*U**16*e
    assert witness(2,2,25,True,z,(z,J_shift)) == (True,True,True)
    assert witness(2,2,26,True,z,(z,J_shift)) == (True,True,False)
    assert witness(2,2,26,False,z,(z,J_shift)) == (True,True,True)
    assert tag_masks(3,3,31,False,1,0)[2] - tag_masks(3,3,28,False,1,0)[2] == {28,29}
    assert not (tag_masks(3,3,31,True,1,0)[2] - tag_masks(3,3,28,True,1,0)[2])
    print("Actual five-word slots, 108 Smith profiles, all fractional tag masks, and asymmetric witnesses verified.")


if __name__ == "__main__":
    run()
