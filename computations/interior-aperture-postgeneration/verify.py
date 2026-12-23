"""Exact coefficient checks for an interior aperture in separate supporting images."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from sympy import Matrix, ZZ, diag, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

# AP26V primitive coordinate specimen, refined to add the exact middle mass.
n, V, A, C, B = 480, 320, 404, 405, 406
basis = eye(2)
lo, hi = basis[:, 0], basis[:, 1]
V0 = zeros(2, 1)
def pair(a, b):
    return Matrix.vstack(a, b)
chart = Matrix([[1,0,0,0], [0,0,1,0], [0,-1,1,0], [0,0,1,-1]])
assert abs(chart.det()) == 1
num = 0
for j, a, q in product(range(n//2, n), (A,C,B), (2,7)):
    label1 = [pair(lo,V0)] + ([pair(hi,V0)] if j < a else [])
    label2 = [pair(V0,hi)] if j >= a else []
    label3 = [pair(lo+hi,lo+hi)] if j >= V else []
    label4 = [pair(lo,q*lo)] + ([pair(hi,q*hi)] if j < V else [])
    X = Matrix.hstack(*(label1+label2+label3+label4))
    if j < V:
        D = diag(1,1,q,q)
    else:
        X = chart * X
        D = diag(1,1,q,1) if j >= a else diag(1,1,1,q)
    assert hermite_normal_form(X) == D
    num += 1
print(num, 'exact original-source left HNF comparisons')
# Original cyclic right generators, including the actual R3 spill for minus 1,2.
m = 12
E = [eye(m)[:,j] for j in range(m)]
Bplus = [Matrix([1,2,0]), Matrix([1,1,1]), Matrix([1,0,3])]
Bminus = [eye(3)[:,j] for j in range(3)]
def tens(a,b):
    return Matrix.vstack(*(x*b for x in a))
cols = []
for r, a in enumerate((8,9,10)):
    cols += [tens(Bplus[r],E[j]) for j in range(a)]
    cols += [tens(Bminus[r],E[j]+(E[m-1-j] if r<2 else zeros(m,1)))
             for j in range(a,m)]
R = Matrix.hstack(*cols)
D = smith_normal_form(R,domain=ZZ)
assert tuple(sorted(abs(D[j,j]) for j in range(36))) == (1,)*34+(3,3)
print('right Smith: 1^34,3^2, so integral local inverse only at p not 3')
for p, r in [(2,Fraction(1,4)),(7,Fraction(3,4))]:
    d = 1/(r*Fraction(1,480)/6)
    assert d.denominator==1
    d=int(d)
    states={(0,0):1}
    for N in range(1,13):
        new=defaultdict(int)
        for (x,y), count in states.items():
            for dx,dy,k in [(0,0,d-4),(1,0,1),(-1,0,1),(0,1,1),(0,-1,1)]:
                new[x+dx,y+dy] += count*k
        states=new
        assert sum(states.values())==d**N
        avg=Fraction(sum(max(0,min(x,y))*count for (x,y),count in states.items()),d**N)
        if N==1: assert avg==0
        if N==2: assert avg==Fraction(2,d**2); print('p',p,'two-slot mean relative deficit',avg)
        assert avg**2<=Fraction(2*N,d)
    assert (max(1,1),2)==(1,2)
    assert min(1,2)-min(1,1)==0 and min(2,2)-min(2,1)==1
    assert min(1,2-1)==1
