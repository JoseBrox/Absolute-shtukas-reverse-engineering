"""CP-055 finite arithmetic checks; no computed Galois cohomology or periods."""
from fractions import Fraction as F
from math import lcm
from itertools import product

counts = dict(constants=0, weights=0, measure=0, mixed=0, anchors=0)
assert 4800 * F(2, 9)**16 < F(1, 2)
assert F(133280, 2**16) < 4
assert (4 + 18*F(5, 32))*11*F(5, 2)*F(1, 128) < 4
counts['constants'] += 3
for r in range(4,100):
    for u in (r,r+1):
        assert 9*r*(1-1/F(2*u-5,2)) >= 4*F(2*u-3,2)
        counts['constants'] += 1
for p in (3,5,7):
    for N in (1,2,3):
        q=p**N; phi=(p-1)*p**(N-1)
        for k in (2,4,6,8):
            for a in range(q):
                # Nonprimitive roots at level N+1, reduced to level N.
                assert pow(2*p*a,k,q)==pow(p,k,q)*pow(2*a,k,q)%q
                if a%p:
                    assert pow(2*a,k+phi,q)==pow(2*a,k,q)
                counts['weights'] += 1
        for a in range(q):
            assert sum((-1)**(a+i*q) for i in range(p))==(-1)**a
            counts['measure'] += 1

def vp(a,p):
    if a==0: return float('inf')
    a=abs(a); v=0
    while a%p==0: a//=p; v+=1
    return v
for p in (2,3,5):
    for e in range(4):
        for z in product(range(-4,5),repeat=3):
            # Saturated quotient basis u=e_1 and a test vector z.
            b=min(vp(x,p) for x in z)
            w=min(vp(x,p) for x in z[1:])
            bm=min(vp(z[0],p)+e,w)
            assert bm==min(b+e,w)
            counts['mixed']+=1
M=2; residues=[]
for p in (7,11,13,17,19,23,29,31,37):
    N=2 if p==37 else 1
    q=p**N
    s=sum((1 if a%2==0 else -1)*pow(a,-5,q) for a in range(1,q) if a%p)%q
    s=s*pow(2,-1,q)%q
    assert (s%p!=0) if p!=37 else (s%p==0 and s!=0)
    M=lcm(M,(p-1)*p**(N-1)); residues.append((p,N,s))
    counts['anchors']+=1
assert M==2051280
print(residues,'modulus',M)
print(counts,'total',sum(counts.values()))
