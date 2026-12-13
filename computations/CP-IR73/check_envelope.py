"""Finite exact dyadic checks for IR73.

Use characteristic-two matrices on k[T]/T^e.  For residue field F_2 all
units modulo 2 in degrees below e are included.  This verifies the inequalities
on the residue iteration and the different bound, not the general proof.
"""

from itertools import product

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CP-IR55"))

from check_qwitt import direct_smith


def echelon(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = (value & -value).bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return basis

def square(x):
    return sum(1 << (2*i) for i in range(x.bit_length()) if (x >> i) & 1)

def multiply(x, y):
    result = 0
    while x:
        if x & 1:
            result ^= y
        y <<= 1
        x >>= 1
    return result

def different(e, u):
    # For T^e-2u, with u having only zero and one as coefficients, the
    # nonzero derivative terms have distinct valuations modulo e.
    def v2(x):
        return (x & -x).bit_length() - 1
    terms = [v2(e)*e + e-1]
    terms += [(1+v2(i))*e + i-1 for i in range(1, e) if (u >> i) & 1]
    return min(terms)

def verify(e, u, depth):
    mask = (1 << e) - 1
    D = different(e, u)
    odd = next((i for i in range(1, e, 2) if (u >> i) & 1), e+1)
    loss = 0 if e & 1 else (odd-1)//2
    Y = {i:1 << i for i in range(e)}
    H = []
    for _ in range(depth):
        # The echelon vectors with leading degree at least ceil(e/2) form
        # a basis of the kernel of squaring on this subspace.
        images = [square(x) for x in Y.values()]
        ordinary = [x & mask for x in images if x & mask]
        divided = [multiply(x >> e, u) & mask for x in images if not x & mask]
        H.append(len(ordinary))
        new = echelon(ordinary+divided)
        assert len(new) >= len(Y)-loss
        if len(H) == 1:
            assert len(new) == e-loss
        assert H[-1] >= H[0] - (len(H)-1)*loss
        Y = new
    cumulative = 0
    for i in range(1, depth+1):
        totients = [1 << max(i-2-j,0) for j in range(i)]
        assert sum(totients) == 1 << (i-1)
        assert sum(j*v for j,v in enumerate(totients)) == (1 << (i-1))-1
        q = sum((e-H[j])*v for j,v in enumerate(totients))
        cumulative += q
        assert 2*q <= D << (i-1)
        assert 2*cumulative <= D*((1 << i)-1)
        if e % 2:
            assert 2*q == D << (i-1)
        # A rank-one Vandermonde orbit has E_i=e*(2^i-1)-sum q.
        assert 0 <= cumulative <= e*((1 << i)-1)
    return H

def cubic_example():
    """Compute all three socles from integral ghost columns at level four."""
    # Ghost order: q=1, -1, i. Each coefficient uses 1, pi, pi^2.
    # A level-r generator has the extra factor 2^(2-r) from V.
    basis = []
    for r in range(3):
        for a in range(2 if r == 2 else 1):
            for b in range(3):
                col = [0]*12
                for level in range(r+1):
                    qpos = a if level == 2 else 0
                    digit, exp = divmod(b << (r-level), 3)
                    pos = (0, 3, 6)[level]+3*qpos+exp
                    sign = -1 if a and level == 1 else 1
                    col[pos] = sign << (digit+2-r)
                basis.append(col)

    def coordinates(ghost):
        x = list(ghost)
        coeffs = [0]*12
        for i in reversed(range(12)):
            coeffs[i], rem = divmod(x[i], basis[i][i])
            if rem:
                return None
            x = [v-coeffs[i]*w for v, w in zip(x, basis[i])]
        assert not any(x)
        return sum((c % 2) << i for i,c in enumerate(coeffs))

    def t(v):
        return ([0]*3+[-2*x for x in v[3:6]]
                +[-x-y for x,y in zip(v[6:9], v[9:])]
                +[x-y for x,y in zip(v[6:9], v[9:])])

    def span(xs):
        a = {0}
        for v in xs:
            a |= {x ^ v for x in a}
        return a

    # A_0=4C, A_1=2(2,2pi,pi^2), A_2=(2,t pi,t pi^2) over S_2.
    # The indices of the three displayed sublattices are 6,5,4.
    # Their sum is 2*3*(4-1)-(1+2), proving equality by (5).
    assert sum(direct_smith(2, 3, 0, j, 1)[1] for j in (0, 1)) == 3
    spaces = []
    for lev in range(3):
        S = []
        for b in range(3):
            c = [0]*12
            c[lev*3+b] = (4, (4,4,2)[b], (2,1,1)[b])[lev]
            if lev == 2 and b:
                c = t(c)
            assert coordinates(c) is not None
            if lev == 2:
                c = t(c)
            assert coordinates(t(c)) == 0
            S.append(coordinates(c))
        assert None not in S and len(span(S)) == 8
        spaces.append(span(S))
    common = spaces[0] & spaces[1] & spaces[2]
    all_vectors = set.union(*spaces)
    assert len(common) == 4 and len(all_vectors) == 16
    assert span(all_vectors) == all_vectors
    # In a 4-space every linear map to dimension 3 has a nonzero
    # kernel vector, and here the union contains all 15 of them.
    planes = [span([1,4,z]) for z in (2, 2 ^ 32, 32)]
    assert planes == spaces
    print("Cubic example: common dimension 2, union fills dimension 4.")
    print("Cofiber sum 3, simultaneous bases impossible over F_2.")


if __name__ == "__main__":
    count = 0
    depth = 14
    for e in range(1, 13):
        for u in range(1, 1 << e, 2):
            verify(e, u, depth)
            count += 1
    assert verify(8, 1+(1 << 3), depth)[:5] == [4, 3, 3, 2, 2]
    print(f"{count} dyadic units, {depth} depths, {count*depth} cofiber tests")
    print("All different bounds and tame equalities passed.")
    cubic_example()
