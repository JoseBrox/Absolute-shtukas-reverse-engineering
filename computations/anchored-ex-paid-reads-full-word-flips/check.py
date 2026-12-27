#!/usr/bin/env python3
"""Finite arithmetic/real algebra controls, not a reconstruction of EX."""
from fractions import Fraction as Q
from itertools import product

def ch(i,j):
    return 1-2*((i&j).bit_count()%2)

checks=0
for m in range(1,6):
    n=2**m
    for i,j in product(range(n),repeat=2):
        pairing=sum(ch(i,a)*ch(j,a) for a in range(n))
        assert pairing == (n if i==j else 0)
        assert pairing*pow(n,-1,9)%9 == int(i==j)
        checks+=1
assert checks==1364
print("Literal word Walsh basis: 1364 exact Gram and inverse-mod9 checks.")

multiplets=0
for b in range(1,4):
    for d in range(1,4):
        n=2**(b*d)
        generators=[sum(1<<(j+b*h) for h in range(d)) for j in range(b)]
        group={0}
        for g in generators:
            group |= {a^g for a in group}
        assert len({min(v^a for a in group) for v in range(n)}) == 2**(b*(d-1))
        multiplets+=1
print(f"Synchronized flips: {multiplets} regular-orbit multiplicity controls.")

def hs2(A):
    return sum(x*x for row in A for x in row)

for m in range(2,6):
    n=2**m
    # Distinct Walsh characters: K goes from psi to chi, so its average is zero.
    chi,psi=1,2
    K=[[ch(chi,i)*ch(psi,j) for j in range(n)] for i in range(n)]
    average=[[sum(K[i^a][j^a] for a in range(n)) for j in range(n)] for i in range(n)]
    assert not any(map(any,average))
    squares=[hs2([[K[i^a][j^a]-K[i][j] for j in range(n)] for i in range(n)]) for a in range(n)]
    assert sum(squares)==2*n*hs2(K)
    assert hs2(K)==n*n
assert Q(8**2,256**2)<1 and 256%3!=0
print("Off-character averaging: 4 exact HS-square identities; 3-local size guard checked.")

def app(A,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
pi=((0,1),(0,1))
rho=((1,0),(1,0))
K=tuple(tuple(a-b for a,b in zip(row,col)) for row,col in zip(pi,rho))
z=(0,1); u=(1,0)
wplus=tuple(a+b for a,b in zip(z,u))
wminus=tuple(a-b for a,b in zip(z,u))
assert app(pi,z)==wplus and app(rho,z)==(0,0)
assert app(K,wminus)==tuple(2*a for a in wplus)
assert Q(sum(x*x for x in app(K,wminus)),sum(x*x for x in wminus))==4
assert all(6*a%9 for a in (1,2,4,5,7,8))
print("Third-frame two-vector control: squared quotient 4 and factor-six mod9 survives all six units.")
print("Controls only: no active Gram, faithful EX realization, or native rank computed.")
