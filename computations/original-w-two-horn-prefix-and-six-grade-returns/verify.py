#!/usr/bin/env python3
"""Formal prefix/return algebra and exact paid-layer controls, not W rank data."""
from fractions import Fraction as Q
from itertools import product
from sympy import eye, expand, symbols, zeros

# Formal coordinates of two arbitrary shared-prefix decompositions. Unit
# diagonals mean the actual grade quotients have already been identified;
# every remaining off-diagonal entry is an independent indeterminate.
U = eye(6)
for i in range(6):
    for j in range(i+1, 6):
        U[i, j] = symbols(f'u{i}{j}')
V = U.inv()

def L(k):
    return eye(6)[:, :k] * eye(6)[:k, :]

def K(k):
    return U * L(k) * V

def eq(A, B):
    assert (A-B).applyfunc(expand) == zeros(*A.shape)

H = K(2)-K(1)
Cminus, Cplus = eye(6)[:, 3:4], eye(6)[:, 5:6]
F = H*Cplus
S = (L(4)-L(3))*K(4)*Cplus
R = H*L(3)*K(4)*Cplus
eq(L(4)*S, S)
eq(L(3)*S, zeros(6,1))
eq(F, H*S+R)
eq(R, -H*L(3)*(eye(6)-K(4))*Cplus)
eq(H*K(4), H)
eq(H*K(3), H)
R2 = H*L(3)*K(5)*Cplus
eq(R2-R, H*L(3)*(K(5)-K(4))*Cplus)
eq((K(5)-K(4))**2, K(5)-K(4))
N2, N4 = K(2)-L(2), K(4)-L(4)
eq(N4*N2, zeros(6))
eq(N2*N4-N2*(eye(6)-L(4)), L(2)*(eye(6)-K(4)))

# Reciprocal six-grade elimination in the same symbolic coordinates
# (scalar entries here, no extraction of physical numerical ranks).
F0 = U[1,3]-U[1,2]*U[2,3]
G0 = U[1,5]-U[1,4]*U[4,5]-U[1,2]*(U[2,5]-U[2,4]*U[4,5])
B0 = U[3,5]-U[3,4]*U[4,5]
assert expand(V[1,3]+F0) == 0
assert expand(V[1,5]+G0-F0*B0) == 0
eq(V*H*Cminus, (L(2)-L(1))*V*Cminus)
eq(V*H*Cplus, (L(2)-L(1))*V*Cplus)
print("14 formal prefix, noncommutation, and reciprocal Schur identities passed.")

# Control the exact sequence in scalar residue groups only. These are not
# examples of geometrical flags and are not used to evaluate a native rank.
controls = 0
for mod, g, coeff in product((3,4,7,9,27,49), (1,2,3,6),
                             ((0,1,1,2),(1,3,1,0),(2,3,0,1),
                              (3,1,2,2),(1,0,3,-2))):
    a,b,s,t = coeff
    I = {3*g*x % mod for x in range(mod)}
    values = [(3*(a*x+b*y+g*(s*x+t*y)) % mod, 3*(a*x+b*y) % mod)
              for x,y in product(range(mod),repeat=2)]
    F = {f for f,r in values}
    R = {r for f,r in values}
    assert all((f in I)==(r in I) for f,r in values)
    K = {f for f,r in values if not r}
    R0 = {r for f,r in values if not f}
    obs = F & I
    assert R0 <= R & I and K <= obs
    assert len(obs)+len(R)==len(F)+len(I & R)
    assert len(obs)*len(R0)==len(K)*len(R & I)
    for f in obs:
        residues = {frozenset((r+t)%mod for t in R0) for z,r in values if z==f}
        assert len(residues)==1
        assert (f in K)==(next(iter(residues))==frozenset(R0))
    p = 3 if mod in (3,9,27) else (2 if mod==4 else 7)
    jmod = mod//p if p==3 else mod
    embed = lambda x: 3*x % mod
    Ilow = {g*x % jmod for x in range(jmod)}
    Flow = {(a*x+b*y+g*(s*x+t*y)) % jmod for x,y in product(range(jmod),repeat=2)}
    assert obs == {embed(z) for z in Flow & Ilow}
    controls += 1
print(f"{controls} finite exact-sequence and primitive paid-layer identity controls.")

r = Q(1,10**6)
a0,t0 = Q(43,100), Q(97,100)
s0 = r/64
for th in (-s0/8,0,s0/8):
    a,b = a0-r/2-th,a0+r/2+th
    l,c = t0-7*r/8+th,t0-r/2-th
    d,u = t0+r/2+th,t0+7*r/8-th
    assert 0<a<b<l<c<d<u
    for ts in (c,(2*c+d)/3,(c+d)/2,(c+2*d)/3,d):
        assert c<=ts<=d
        assert (b-a)+(l-b)+(c-l)+(ts-c)+(d-ts)+(u-d)==u-a
print("15 exact held-phase and physical-gap relay endpoint controls.")
print("No genuine common class, strict deficiency, or native rank evaluated.")
