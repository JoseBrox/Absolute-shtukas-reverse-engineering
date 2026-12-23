#!/usr/bin/env python3
"""Exact finite verification of strict crossed clock coordinates and corner surcharge."""

from itertools import product
from fractions import Fraction as F
from math import gcd, lcm
from sympy import Matrix, eye, zeros, diag
from sympy.matrices.normalforms import hermite_normal_form as hnf

n = 18
I = eye(n)
basis = I.copy()
r = {j: I[:, j] + I[:, 17-j] for j in range(10, 18)}
r[13] += I[:, 10]
r[15] += I[:, 13] + I[:, 11]
for j in range(10, 17):
    basis[:, j] = r[j]
inverse = basis.inv()
E = range(13, 17)
G = Matrix.hstack(*(inverse*I[:, j] for j in E))
T, K, kappa = G[13:17, :], G[10:12, :], G[:10, :]
assert abs(basis.det()) == 1 and T.det() == 1
assert T[0, 2] == -1 and K[0, 2] == 1 and K[1, 2] == -1
free = [0, 5, 6, 7, 8, 9]
BF = Matrix.hstack(kappa, *(eye(10)[:, j] for j in free))
Fi = BF.inv()
assert abs(BF.det()) == 1

def chart(column):
    x, y = column[:n, 0], column[n:, 0]
    spill = x[17]*I[:, 0]
    x, y = inverse*(x-spill), inverse*(y-spill)
    yf = Fi*y[:10, 0]
    z = yf[:4, 0]
    t = z-T.inv()*(y[13:17, 0]-x[13:17, 0])
    eta = y[10:12, 0]-K*z
    return Matrix(list(x)+list(z)+list(t)+list(eta)+list(yf[4:, 0])
                  +[y[12], y[17]])

Z = Matrix.hstack(*(chart(eye(2*n)[:, j]) for j in range(2*n)))
assert abs(Z.det()) == 1

def source(a, v, q):
    groups = [
        ([I[:, j] for j in range(a)], (1, 0)),
        ([I[:, j] for j in range(a, n)], (0, 1)),
        ([r[j] for j in range(v, n)], (1, 1)),
        ([I[:, j] for j in range(v)], (1, q)),
    ]
    return Matrix.hstack(*(Matrix.vstack(x*z, y*z)
                           for band, (x, y) in groups for z in band))

for q in (2, 7, 14):
    for a, v in product((13, 15, 17), (10, 11, 12)):
        W = source(a, v, q)
        axes = (set(range(28, 34)) | set(range(26, 26+v-10)) |
                {18+i if j<a else 22+i for i, j in enumerate(E)})
        assert hnf(Z*W) == diag(*(q if j in axes else 1 for j in range(2*n)))
        for p, h in product((2, 3, 7), range(1, 5)):
            projected = Matrix.hstack(W[n:, :], p**h*I)
            assert hnf(projected).det() == gcd(q, p**h)**(a+v-n)
    print(q, "9 full HNFs and 108 projected ordinary caps")

for p, mu_u, mu_v, early, late in [
    (2, F(1,5760), F(7,43200), F(7,86400), F(1,115200)),
    (7, F(1,1920), F(7,86400), F(7,172800), F(1,38400)),
]:
    R = (F(2,3), F(1,4), F(5,6)) if p == 2 else (F(1,3), F(3,4), F(1,6))
    b = F(1,4800)
    assert sum(a*d for a,d in zip(R,(7,-2,-5))) == 0
    assert R[1]*F(1,240)/6 == mu_u and R[0]*7*b/6 == mu_v
    assert R[0]*7*b/12 == early and R[1]*2*b/12 == late
    def exponent(v):
        return int(v>b/4)+int(v<3*b/4)
    assert [exponent(v) for v in (0,b/2,b)] == [1,2,1]
    # The upper parameter does not enter these two central axes.
    corners = [p**exponent(v) for _,v in product((F(404,480),F(406,480)), (0,b))]
    interior = p**exponent(b/2)
    assert lcm(*corners) == p
    assert lcm(*corners, interior) == p**2
    for h in range(1,5):
        assert gcd(lcm(*corners, interior),p**h)//gcd(lcm(*corners),p**h) == (p if h>=2 else 1)
    print(p, "pi_U", 2*mu_u, "pi_V", 2*mu_v, "positive corner-witness ranks", early, late)
print("Nonzero upper/crossed spill verified:", T[0,2], K[0,2], K[1,2])
