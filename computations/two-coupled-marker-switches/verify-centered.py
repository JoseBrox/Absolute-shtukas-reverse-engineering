#!/usr/bin/env python3
"""Exact finite checks for the original two-marker summed cutoff.

The analytic proof supplies actual marked physical charts, the same-word
score cut and the ordinary-to-fresh depth transition. This program checks
rational constants, literal coefficient reachability, and the lattice laws.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random

d = Q(1, 48_000_000)  # sigma = 1
G = Q(5, 24)
curve_min = (3 - Q(45, 80) - Q(51, 100)) / (Q(68, 100) + Q(3, 20))
curve_max = (3 - Q(49, 100)) / Q(65, 100)
assert 2 < curve_min < curve_max < 4
assert 4 * d * Q(2, 5) < Q(1, 48_000)
assert G / 2 > 4 * d
assert -G / 2 + (4 + Q(17, 16) + Q(169, 16)) * d < Q(155, 16) * d
assert G - Q(65, 16)*d - Q(17, 16)*d + Q(21, 2)*d > Q(165, 16)*d

signs = ((-1,-1), (-1,1), (1,-1), (1,1))
def score_margin(s, x, xi, zeta, omega, e, f):
    return s + e*(xi+x) + f*(zeta+x) - (10-omega+x/4)

trace = {}
for (e, f), label in zip(signs, ("aa", "ab", "ba", "bb")):
    for x in (-1,1):
        nums = [score_margin(s,Q(x),xi,ze,om,e,f)
            for s,xi,ze,om in product((Q(21,2),Q(169,16)), *([(-Q(1,16),Q(1,16))]*3))]
        trace[label,x] = min(nums),max(nums)
    if e != f:
        assert min(trace[label,x][0] for x in (-1,1)) == Q(1,16)
    else:
        assert trace[label,e][0] > 0
        assert trace[label,-e][1] <= -1
assert {label for label in ("aa","ab","ba","bb")
        if all(trace[label,x][0] > 0 for x in (-1,1))} == {"ab","ba"}

# Literal W columns, in the untransformed full physical coefficient rows.
e1, e2, e3 = (1,0,0), (0,1,0), (0,0,1)
b1, b2, b3 = (1,2,0), (1,1,1), (1,0,3)
j,a,b,g = e1,e2,b2,b3

def kron(u,v):
    return tuple(x*y for x in u for y in v)

def det(cols):
    A = [list(row) for row in zip(*cols)]
    n, sign, prev = len(A), 1, 1
    for i in range(n-1):
        if not A[i][i]:
            k = next((k for k in range(i+1,n) if A[k][i]), None)
            if k is None:
                return 0
            A[i],A[k] = A[k],A[i]
            sign = -sign
        cur = A[i][i]
        for k in range(i+1,n):
            for l in range(i+1,n):
                num = A[k][l]*cur - A[k][i]*A[i][l]
                assert num % prev == 0
                A[k][l] = num//prev
            A[k][i] = 0
        prev = cur
    return sign*A[-1][-1]

def lc(B,t):
    D = det(B)
    out = []
    for i in range(len(B)):
        c = det(B[:i]+[t]+B[i+1:])
        if c % D:
            return None
        out.append(c//D)
    assert tuple(sum(c*v[k] for c,v in zip(out,B)) for k in range(len(B))) == t
    return out

assert abs(det([j,a,b])) == 1
assert det([(1,0),(1,1)]) == 1
assert lc([j,a,b],g) == [-2,-3,3]
B0 = [kron(s,t) for s,t in ((j,j),(j,a),(j,b),(a,j),(b,j),(a,b),(b,a))]
bases = {
 "minus": B0+[kron(a,a),kron(g,b)],
 "plus": B0+[kron(g,a),kron(b,b)],
 "common": B0+[kron(g,a),kron(g,b)],
}
pairs = {k:[(s,t) for s,t in product((j,a,b,g),repeat=2)
            if s in (j,g) or t in (j,g) or s != t
                or (k == "minus" and s == a)
                or (k == "plus" and s == b)] for k in bases}
allcols = {k:[kron(s,t) for s,t in pairs[k]] for k in bases}
for k,B in bases.items():
    assert all(v in allcols[k] for v in B)
    assert all(lc(B,v) is not None for v in allcols[k])
assert [abs(det(B)) for B in bases.values()] == [3,3,9]

# Independent direct modulo-three reachable spaces, from all literal columns.
def code(v):
    return sum((x%3)*3**i for i,x in enumerate(v))

def decode(c):
    return tuple(c//3**i%3 for i in range(9))

def span3(C):
    R={0}
    for v in C:
        R={code(tuple(x+t*y for x,y in zip(decode(u),v)))
           for u in R for t in (0,1,2)}
    return R

images={k:span3(v) for k,v in allcols.items()}
assert [len(v) for v in images.values()] == [6561,6561,2187]
assert images["common"] == images["minus"] & images["plus"]
assert code(kron(a,b)) in images["common"]
assert code(kron(a,a)) not in images["common"]
assert code(kron(b,b)) not in images["common"]

# Explicit modular lifting in the untransformed 9 rows via independently
# chosen literal pivot matrices and fraction-free Cramer determinants.
# Change-of-basis coordinates of the decoded a and b are y2-y3 and y3.
fa,fb = (0,1,-1),(0,0,1)
def dot(u,v):
    return sum(x*y for x,y in zip(u,v))

rng=Random(270202)
samples=0
for p,h in product((2,3,5,7),range(1,5)):
    m=p**h
    for _ in range(50):
        t = tuple(rng.randrange(m) for __ in range(9))
        expected={"minus":p!=3 or dot(kron(fb,fb),t)%3==0,
                  "plus":p!=3 or dot(kron(fa,fa),t)%3==0}
        expected["common"]=expected["minus"] and expected["plus"]
        for k,B in bases.items():
            direct = code(t) in images[k] if p==3 else True
            assert direct == expected[k]
            if direct:
                # A multiple of the modulus with the correct 3-residue can be
                # added, using an integer multiple coprime to p, away from 3.
                u = t if p==3 else tuple((3*pow(3,-1,m)*v) for v in t)
                coeff=lc(B,u)
                assert coeff is not None
                rebuilt=tuple(sum(c*v[i] for c,v in zip(coeff,B))%m for i in range(9))
                assert rebuilt == t
            else:
                assert lc(B,t) is None
            samples+=1
assert samples == 2400
print("exact curve and coupled signs: mixed slack >= d/16, wrong equal-sign gap >= d")
print("literal full-row lattice indices minus/plus/common: 3 3 9")
print("independent first-three reachable sizes minus/plus/common: 6561 6561 2187")
print("explicit modular membership/representative checks:",samples)
print("exact two coupled full-marker clocks: PASS")
