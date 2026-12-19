#!/usr/bin/env python3
"""Check the exact seven-row transition arithmetic; standard library only."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, gcd

R=tuple(range(7))
def basis(i):return tuple(int(i==j) for j in R)
def gamma(m,x):return tuple(comb(j,m)*x[j-m] if j>=m else 0 for j in R)
def vals(a,p):
    def v(n):
        k=0
        while n%p==0:n//=p;k+=1
        return k
    a=Q(a)
    return v(a.numerator)-v(a.denominator)
def mod(x,n):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,n)%n

count=0
for i,m,n in product(R,repeat=3):
    assert gamma(m,gamma(n,basis(i)))==tuple(comb(m+n,m)*v for v in gamma(m+n,basis(i)))
    count+=1
for p,expected in [(2,[0,0,0,1,1,2]),(3,[0,0,0,0,1,1])]:
    diag=tuple(gamma(1,basis(i))[i+1] for i in range(6))
    assert sorted(vals(k,p) for k in diag)==expected
    for h in range(1,8):
        N=p**h
        for i,j in product(R,repeat=2):
            if j<i:continue
            fact=factorial(j)//factorial(i); b=comb(j,j-i)
            ideal=gcd(fact,N)
            assert (b%ideal==0)==(vals(factorial(j-i),p)==0 or vals(b,p)>=h)

# Compute the exact coefficient ideal on the actual i->j degree path,
# permitting the rowwise diagonal actions and selected gamma steps.
@lru_cache(maxsize=None)
def paths(i,j,steps):
    if i==j:return 1
    if i>j:return 0
    g=0
    for m in steps:
        if i+m<=j:g=gcd(g,comb(i+m,m)*paths(i+m,j,steps))
    return g
def usable(steps,p=0):
    for i,j in product(R,repeat=2):
        if i>=j:continue
        g=paths(i,j,steps)
        if not g:return False
        b=comb(j,j-i)
        assert not g%b
        v=g//b
        if p:
            if not v%p:return False
        else:
            while not v%5:v//=5
            if v!=1:return False
    return True
# Check sets in the localization A with 5 inverted and at the two primes.
tested=0
for k in range(7):
    for T in combinations(range(1,7),k):
        # For a p-local test, admissibility means ratio g/b is a p-unit.
        def local(p):
            return all((d:=paths(i,j,T)) and vals(d,p)==vals(comb(j,j-i),p)
                       for i in R for j in R if i<j)
        assert usable(T)==(set((1,2,3,4))<=set(T))
        assert local(2)==(set((1,2,4))<=set(T))
        assert local(3)==(set((1,3))<=set(T))
        tested+=1
assert all(paths(i,j,(1,))==factorial(j)//factorial(i) for i in R for j in R if i<=j)

# Genuine CP363 named input; tests of first detectable odd rows at both primes.
w=(Q(0),Q(0),Q(-4,5),Q(0),Q(-48,125),Q(0),Q(-2496,625))
gw=gamma(1,w)
assert gw[3]==Q(-12,5) and gw[5]==Q(-48,25)
assert mod(gw[3],8)==4 and mod(gw[5],32)==16
assert mod(gw[3],9)==3 and mod(gw[5],9)==6
assert all(not w[j] for j in (1,3,5))
ordinary=tuple(d/factorial(j) for j,d in enumerate(gw))
assert ordinary[3]==Q(-2,5) and ordinary[5]==Q(-2,125)
assert all(not a or vals(a,3)>=0 for a in ordinary)
assert vals(w[6]/factorial(6),3)==-1

# Actual scalar Witt power inside the new pointed row transfer, not a
# ghost argument. Coefficients of curve products computed using integers.
def mul(A,B):
    return [sum(A[i]*B[j-i] for i in range(j+1)) for j in range(len(A))]
def power(A,k):
    z=[1]+[0]*(len(A)-1)
    for _ in range(k):z=mul(z,A)
    return z
def V(A,p):
    return [A[i//p] if i%p==0 else 0 for i in range(len(A))]
def red(A,N):return [z%N for z in A]
checks=0
for m,j,p,h in product(R,R,(2,3),range(1,5)):
    if j+m>6:continue
    k=comb(j+m,m)
    A=[1,2,-1,3,4,-2,1];B=[1,-1,0,4,0,2,2]
    N=p**h
    assert red(power(mul(A,B),k),N)==red(mul(power(A,k),power(B,k)),N)
    assert red(V(power(A,k),p),N)==red(power(V(A,p),k),N)
    assert power(A,k)[1]==k*A[1]
    checks+=1
print(count,'exact divided action relations; seven depths at each prime for gamma1-only path ideals.')
print(tested,'indexed subsets classified over A, at 2, and at 3.')
print('Fixed CP363 w: exact degree-3/5 digits; degree-six source pole not recovered.')
print(checks,'truncated actual Witt curve power checks over the same 2/3 moduli.')
