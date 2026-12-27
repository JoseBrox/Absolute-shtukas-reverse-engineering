#!/usr/bin/env python3
"""Exact controls for the anchored paid-image transfer obstruction."""
from fractions import Fraction as F
from itertools import product

# Physical units sigma=1. Strict bounds are deliberately conservative.
n, t = 27, 12
Delta, r = F(1, 48000), F(1, 192000000)
assert r == Delta / 4000
omega, lam, eta = r / 8, r / 128, r / 2048
theta = eta / 8
alpha0 = F(41, 100) - 3*r/2 - theta
beta0 = F(41, 100) + 3*r/2 - theta
betan = F(45, 100) + 3*r/2 + omega + theta
f_min = F(967, 1000) - Delta/2 - lam/2 - theta
e_max = F(968, 1000) - Delta/2 + lam/2 + theta
assert F(2, 5) < alpha0 < beta0 < betan < F(1, 2)
assert F(24, 25) < f_min < e_max < F(49, 50)
assert F(0) < f_min - betan < e_max - alpha0 < 1
assert F(t, n) == F(4, 9)
q_bound = F(2, 5) * (F(1, 2) - F(2, 5))
assert q_bound == F(1, 25) and F(1, 2) - 2*q_bound == F(21, 50)
assert F(39, 100) * F(7, 8) > F(1, 3)
q_sharp = F(2, 5)*(F(t,n)*omega + eta/4)
assert q_sharp == F(821, 7077888000000) < F(1, 8000000000)
print("EX(27,12): earlier envelope (2/5,1/2], terminal inside (24/25,49/50), collar width 4*omega/9")
print("Gaussian envelopes: 1/25 and 821/7077888000000; simple chart-excess coefficient 21/50")

# Original DJ amplitudes as formal coefficient vectors in (x,z,q).
A, B, C = (0,0,3), (-1,1,1), (0,0,-6)
D, E, G = (0,0,0), (0,-1,2), (0,3,0)
def combine(*terms):
    return tuple(sum(a*v[i] for a,v in terms) for i in range(3))
assert combine((1,A),(1,B),(1,C),(1,E)) == (-1,0,0)
assert combine((2,A),(1,C),(1,D)) == (0,0,0)
assert combine((1,C),(3,E),(1,G)) == (0,0,0)
assert G == (0,3,0)
print("DJ literal six-tag synthesis (-x,0,0); last-minus amplitude 3z")

def add(u,v,m):
    return tuple((a+b)%m for a,b in zip(u,v))

def span(elements, m, d):
    out = {tuple([0]*d)}
    for v in elements:
        out = {add(w,tuple(k*a%m for a in v),m) for w in out for k in range(m)}
    return frozenset(out)

def length(U):
    m, l = len(U), 0
    while m > 1:
        assert m % 3 == 0
        m //= 3
        l += 1
    return l

def dist(U,V):
    return length(U)+length(V)-2*length(U&V)

# Independent finite control of the chart over two central cells.
x,y,z = ((1,0,0),(0,1,0),(0,0,1))
R3, K3, zero3 = span([x,y,z],3,3), span([x],3,3), span([],3,3)
for I1,I2 in product([zero3,K3], repeat=2):
    vals = []
    for Y1,Y2 in product([zero3,R3], repeat=2):
        d = dist(I1,Y1)+dist(I2,Y2)
        assert d >= length(I1)+length(I2)+F(1,3)*(length(Y1)+length(Y2))
        vals.append(d)
    assert min(vals) == length(I1)+length(I2)

R9,K9 = span([x,y,z],9,3), span([x],9,3)
def paid(v):
    return tuple(3*a%9 for a in v)
I9 = frozenset(paid(v) for v in K9)
paid_R = frozenset(paid(v) for v in R9)
assert I9 == frozenset(map(paid,K3)) and paid_R == frozenset(map(paid,R3))
assert len(I9)==3 and len(paid_R)==27
assert [dist(I9,Y) for Y in [span([],9,3),paid_R,R9]] == [1,2,5]
print("Finite algebra controls: two cells, 16 chart tests; mod9 last-layer distances 1,2,5")

# Exhaust projection of finite relations, not a reconstruction of actual ranks.
F4 = list(product(range(3),repeat=4))
bottom = span([],3,4)
seen, queue = {bottom}, [bottom]
for U in queue:
    for v in F4:
        if v in U:
            continue
        V = frozenset(add(w,tuple(k*a%3 for a in v),3) for w in U for k in range(3))
        if V not in seen:
            seen.add(V)
            queue.append(V)
images = {U:frozenset(v[:3] for v in U) for U in queue}
count = sum(1 for U,V in product(queue,repeat=2) if dist(images[U],images[V]) <= dist(U,V))
assert len(queue)==212 and count==212**2
print("Paid-coordinate projection nonexpansive: 44944 ordered finite relation pairs")
print("Controls only: no native rank, measured Gram, or finite realization simulated")
