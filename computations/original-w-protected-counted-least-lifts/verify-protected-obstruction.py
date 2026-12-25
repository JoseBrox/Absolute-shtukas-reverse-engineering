#!/usr/bin/env python3
"""Exact controls for AP28E on the inherited original protected output.

Supply ORIGINAL_W AP28B_COMPANION DJ_PRIMARY, or --stdin with JSON fields
w, b, dj. This only replays endpoint, literal row and coefficient arithmetic.
It neither constructs a real physical factor nor tests actual marked ranks.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import json
import sys

KEYS = ("w", "b", "dj")
PINS = (
    (23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1"),
    (13691, "616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49"),
    (20616, "825baf617be33d9259696deca69f985e2df9bf0069474bcca5d047acbe0a13ba"),
)
if sys.argv[1:] == ["--stdin"]:
    m = json.load(sys.stdin)
    assert set(m) == set(KEYS)
    src = [m[k].encode() for k in KEYS]
else:
    assert len(sys.argv) == 4
    src = [Path(p).read_bytes() for p in sys.argv[1:]]
assert [(len(t), sha256(t).hexdigest()) for t in src] == list(PINS)
assert b"q=(2,3,7,2,3,7)" in src[0]
assert b"(A,B,C,D,E,F)=" in src[1]
assert b"y_3=C+3E+F" in src[2]

# Relative to the actual a0 and r: same EX levels, no numerical replacement
# for a0. These finite controls stress both varying corridor endpoints.
checked = 0
for om, leave, width, pos, v, sg in product(
    (F(1,128), F(1,32), F(1,16), F(127,1024)),
    (F(1,2), F(3,4), F(99,100)),
    (F(1,8), F(1,2), F(1)),
    (F(0), F(1,5), F(1)),
    (F(0), F(1,2), F(1)),
    (-1, 0, 1),
):
    epsilon = leave / 16384
    h = om*width
    s0 = (om-h)*pos
    s = s0+h*v
    th = sg*epsilon
    A = -F(3,2) + s0
    B = F(3,2) + s0
    actual_a = -F(3,2) + s-th
    actual_b = F(3,2) + s+th
    early_lo, early_hi = A+h+epsilon, B-epsilon
    assert actual_a <= early_lo < -F(1,8)
    assert F(1,8) < early_hi <= actual_b
    assert early_hi < F(3,2)+om and early_lo < early_hi
    checked += 1
assert checked == 972
r = F(1,48000*4000)
assert F(5,12)-F(1,96000) > 4*r
print("AP28E immutable inputs and 972 rational own-frame endpoint controls passed.")

# Earlier read kills A,B,D. Check the same three row operations with and
# without reduction; F=4x does not use a division or independently chosen lift.
for modulus in (0,2,3,4,7,8,9,25,27,49):
    for x in range(-19,20):
        y1,y2,y3 = -x,0,x
        C = y2
        E = y1-C
        Z = y3-C-3*E
        assert (Z-4*x) % modulus == 0 if modulus else Z == 4*x
assert tuple((4*x*3)%9 for x in range(3)) == (0,3,6)
print("AP28E 390 forced row controls: C=0, E=-x, F=4x with the original first-3 digit.")

R = ((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
q = (2,3,7,2,3,7)
tensor = lambda u,v: tuple(a*b for a,b in product(u,v))
L = lambda j: ((1,0),(0,1),(1,1),(1,q[j]))
c = [tensor(v,l) for j,v in enumerate(R) for l in L(j)]
G = [[sum(col[i]*col[j] for col in c) for j in range(6)] for i in range(6)]
M = [[F(x) for x in line]+[F(i==j) for j in range(6)] for i,line in enumerate(G)]
for i in range(6):
    k = next(k for k in range(i,6) if M[k][i])
    M[i],M[k] = M[k],M[i]
    p = M[i][i]
    M[i] = [x/p for x in M[i]]
    for j in range(6):
        if j != i:
            a = M[j][i]
            M[j] = [x-a*y for x,y in zip(M[j],M[i])]
H = [line[6:] for line in M]
assert all(sum(G[i][k]*H[k][j] for k in range(6)) == (i==j)
           for i,j in product(range(6),repeat=2))

def det(A):
    n = len(A)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               * mul(A[i][p[i]] for i in range(n))
               for p in permutations(range(n)))

def mul(values):
    out = 1
    for v in values:
        out *= v
    return out

D = det(G)
for i,j in product(range(6),repeat=2):
    B = [[G[u][v] for v in range(6) if v != i] for u in range(6) if u != j]
    assert H[i][j] == F((-1)**(i+j)*det(B),D)

def read(r,j):
    return sum(x*H[i][j] for i,x in enumerate(c[4*r]))

alpha,beta = read(0,0),read(0,4)
term,filler = read(5,4),sum(read(2,j) for j in (0,2,4))
assert D == 116871536
assert (alpha,beta,term,filler) == (F(539327,29217884), F(-237282,7304471),
                                        F(2765979,29217884), F(4160763,29217884))
assert beta-alpha == F(-1488455,29217884)
print("AP28E original 24-column unit Gram: determinant 116871536; 36 exact inverse cofactor checks.")
print("AP28E formal 1+ read: beta-alpha=-1488455/29217884; terminal and filler factors positive.")

# The two genuine projected norm identities polarize: evaluate in exact
# abstract test forms only; no such matrix is asserted to be native.
forms = 0
for lam, mu, c0 in product(range(1,7), range(1,7), range(-5,6)):
    if c0*c0 >= lam*mu:
        continue
    for x,r0 in product(range(-2,3), repeat=2):
        nx = lam*x*x
        nr = mu*r0*r0
        nu = nx+nr+2*c0*x*r0
        assert (nu-nx-nr)+(nr-nx-nu) == -2*nx
        forms += 1
print("AP28E exact split-discrepancy identity on", forms, "formal scalar controls; no metric realization inferred.")
