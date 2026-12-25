#!/usr/bin/env python3
"""Exact finite checks for the full-target integral and congruence minima."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def det(a):
    a = [list(map(Q, row)) for row in a]
    v = Q(1)
    for i in range(len(a)):
        piv = next((j for j in range(i, len(a)) if a[j][i]), None)
        if piv is None:
            return 0
        if piv != i:
            a[piv], a[i] = a[i], a[piv]
            v = -v
        x = a[i][i]
        v *= x
        for j in range(i + 1, len(a)):
            y = a[j][i]/x
            for k in range(i + 1, len(a)):
                a[j][k] -= y*a[i][k]
    return v


def g(rows):
    return [[sum(row[i]*row[j] for row in rows) for j in range(len(rows[0]))]
            for i in range(len(rows[0]))]


# K's integer basis, primal and dual minima. Outside the tested ranges the
# diagonal positive norm exceeds the tested minimum directly.
KB = [[1,1,0],[1,0,1],[0,1,1]]
assert abs(det(KB)) == 2
assert det(g([KB[0],KB[1],KB[2],KB[2]])) == 8
p = [(x*x+y*y+2*z*z) for x,y,z in product(range(-3,4),repeat=3)
     if (x or y or z) and (x+y+z)%2 == 0]
assert min(p) == 2
dual = [Q(2*x*x+2*y*y+z*z,8)
        for x,y,z in product(range(-6,7),repeat=3)
        if (x or y or z) and x%2 == y%2 == z%2]
assert min(dual) == Q(1,2)
assert min(Q(2*x*x+2*y*y+z*z,8)
           for x,y,z in product(range(-5,6,2),repeat=3)) == Q(5,8)

# Stress off-diagonal exact rank-r sections constrained by the real
# BW/BY contraction U+V+S=2I, T=-S; these are not treated as actual lifts.
def section(r, uv, sv):
    U=[list(uv[r*i:r*(i+1)]) for i in range(r)]
    S=[list(sv[r*i:r*(i+1)]) for i in range(r)]
    V=[[(2 if i==j else 0)-U[i][j]-S[i][j] for j in range(r)] for i in range(r)]
    rows=U+V+S+S
    assert det(g(rows)) >= 2**r

sections=0
for tup in product(range(-1,2), repeat=8):
    section(2,tup[:4],tup[4:])
    sections += 1
rng=Random(17027)
for r in range(1,7):
    for _ in range(64):
        section(r,[rng.randint(-5,5) for _ in range(r*r)],
                  [rng.randint(-7,7) for _ in range(r*r)])
        sections += 1

# Raw full marker and real Hilbert witness. These four columns carry the
# same active and spectator tensor factors; do not strip the output.
cols=((1,0,0),(1,0,3),(1,1,1),(0,1,0))
w=(2,0,3)
bb=(1,2,0)
assert tuple(cols[0][i]+cols[1][i] for i in range(3)) == w
v=(17,20,9,-9)
assert tuple(sum(v[j]*cols[j][i] for j in range(4)) for i in range(3)) == tuple(23*a for a in w)
assert sum(Q(c,23)**2 for c in v) == Q(37,23)
assert all((w[i]+cols[0][i])%3 == 0 for i in range(3))
assert any((w[i]+cols[0][i])%9 for i in range(3))
assert sum(c*c for c in bb)*sum(c*c for c in w) == 65
q=(2,3,7,2,3,7)
assert sum(a*(b*b+5) for a,b in zip((5,1,3,1,10,1),q)) == 424
assert Q(2,1)/Q(37,23) == Q(46,37)

# Bare congruence / change of integral basis fixture, independent of geometry.
# An arbitrary det-one marking reparameterization preserves the primitive wedge.
for r in range(2,7):
    for _ in range(30):
        M=[[int(i==j) for j in range(r)] for i in range(r)]
        for _ in range(15):
            i,j=rng.sample(range(r),2)
            a=rng.randint(-9,9)
            M[i]=[x+a*y for x,y in zip(M[i],M[j])]
        assert det(M)==1 and det(g(M))==1

print('BY: exact stable block primal/dual/determinant checks; %d mixed integral section checks' % sections)
print('BY: full marker, first 3-depth and Frobenius 424; 150 oriented primitive-basis controls')
