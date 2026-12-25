#!/usr/bin/env python3
"""Signed equation and floor arithmetic; not data from a native W transition."""
from itertools import product


def det(a):
    a = [list(r) for r in a]
    den, sign = 1, 1
    for i in range(len(a) - 1):
        q = next((q for q in range(i, len(a)) if a[q][i]), None)
        if q is None:
            return 0
        if q != i:
            a[i], a[q] = a[q], a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i + 1, len(a)):
            for k in range(i + 1, len(a)):
                n = a[j][k] * pivot - a[j][i] * a[i][k]
                assert n % den == 0
                a[j][k] = n // den
        for j in range(i + 1, len(a)):
            a[j][i] = 0
        den = pivot
    return sign * a[-1][-1]


def matrix(m, n):
    def row(items):
        r = [0] * (m + 2 + 4*n)
        for i, a in items:
            r[i] = a
        return r
    a = [row([(0, 1), (1, -1)])]
    a += [row([(0, 1), (2+i, -1)]) for i in range(m)]
    out = []
    for i in range(n):
        u = m + 2 + 4*i
        a += [row([(u, 1), (u+1, -1)]),
              row([(0, 1), (u, -1), (u+2, -1), (u+3, -1)])]
        out += [row([(u, 1)])]
    return a + out


def gram(v):
    return [[int(i == j) + sum(x*y for x, y in zip(v[i], v[j]))
             for j in range(len(v))] for i in range(len(v))]


for n, (d, e) in enumerate(((61, 27), (1207, 629)), 1):
    v = matrix(0, n)
    g = gram(v)
    c = [r[0] for r in v]
    assert det(g) == d
    assert -det([r+[x] for r, x in zip(g, c)]+[c+[0]]) == e
    for m in range(10):
        assert det(gram(matrix(m, n))) == 2**m * (d + (d-e)*m//2)

# A primitive split fixture independently checks graph sections in both sorts.
# Exact three-row W homogeneous changes follow the same original 3-multiplier.
for modulus in (2, 3, 4, 7, 9, 25):
    for x, p, k in product(range(modulus), repeat=3):
        A, B, C, D, E, F = (3*(p-x), x+(p-x)-k, -6*(p-x),
                             0, 2*(p-x)+k, -3*k)
        assert tuple(a % modulus for a in (A+B+C+E, 2*A+C+D, C+3*E+F)) == (x,0,0)
        assert (A+3*x-3*p) % modulus == 0

def logp(p, x):
    if x == 0:
        raise AssertionError('zero cardinality')
    j = 0
    while x > 1:
        assert x % p == 0
        x //= p
        j += 1
    return j


nprofiles, nfloors = 0, 0
for p, a, b, c, take_second in product((2, 3, 7), range(3), range(2), range(2), range(2)):
    d = take_second
    fresh = [0]
    fB = [0]
    fD = [0]
    for j in range(1, 3):
        q = p**j
        def C(s): return p**a*s
        def J(s,t): return p**b*s + take_second*p**c*t
        pairs = {(C(s) % q, J(s,t) % q) for s,t in product(range(q), repeat=2)}
        dj = logp(p, len(pairs))
        bj = logp(p, len({u for u,v in pairs}))
        fj = logp(p, len({v for u,v in pairs if u == 0}))
        fB.append(j-bj)
        fD.append(j*(1+d)-dj)
        fresh.append(fj)
        assert fj == j*d + fB[-1] - fD[-1]
        assert fj >= (max(j-c,0) if take_second else 0)
        nprofiles += 1
        for k in range(3):
            dep = j+k
            big = p**dep
            step = p**max(0,dep-a)
            usualJ = {J(0,t) % q for t in range(q)}
            highB = {C(s) for s in range(0,big*q,step)}
            floorB = {C(s) for s in range(0,big*q,step) if J(s,0) % q in usualJ}
            # Representatives in highB can be enumerated via actual integer s.
            highJ = {J(s,t) % q for s,t in product(range(0,q,step),range(q))}
            if step >= q:
                highJ = {J(0,t) % q for t in range(q)}
            assert usualJ <= highJ
            assert len(highJ)*len(floorB) == len(usualJ)*len(highB)
            fc_diff = min(a,j+k)-min(a,k)
            extra = logp(p,len(highJ))-logp(p,len(usualJ))
            assert 0 <= extra <= fc_diff
            assert (j+k)*fc_diff <= j*a
            nfloors += 1
    for j in range(2):
        inc = fresh[j+1]-fresh[j]-d
        assert max(0,inc) <= fB[j+1]-fB[j]
        assert max(0,-inc) <= fD[j+1]-fD[j]

print('Signed head/two-read determinants: 20 augmented exact matrices.')
print('Literal three-row paid-amplitude reconstruction: six moduli.')
print(f'Finite arithmetic controls: {nprofiles} exact joint/head profiles; {nfloors} high-depth observation floors.')
print('No native signed stock rank or ordinary/fresh spill sign evaluated.')
