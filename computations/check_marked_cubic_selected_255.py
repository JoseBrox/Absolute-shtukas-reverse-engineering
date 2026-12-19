#!/usr/bin/env python3
"""Exact cubic source controls; does not evaluate the enormous source cutoff."""
from fractions import Fraction as Q
from math import factorial,isqrt

def f(x): return x**3+x*x-2*x-1
def mul(A,B):
    z=[a*b for a in A for b in B]
    return min(z),max(z)
def add(A,B):return A[0]+B[0],A[1]+B[1]
def fixed(x):return Q(x),Q(x)
def norm(a,b,c):
    return (a**3-a*a*b+5*a*a*c-2*a*b*b-a*b*c+6*a*c*c
            +b**3-b*b*c-2*b*c*c+c**3)
def least(n):return next((d for d in range(2,isqrt(n)+1) if n%d==0),n)

lo=[Q(n,10**18) for n in (1246979603717467061,-445041867912628809,-1801937735804838253)]
hi=[t+Q(1,10**18) for t in lo]
assert all(f(x)*f(y)<0 for x,y in zip(lo,hi))
a,b,c=30471190,85378376,37996952
v,s,t=[add(fixed(a),mul(X,add(fixed(b),mul(fixed(c),X)))) for X in zip(lo,hi)]
for X,L,H in ((v,196019952,196019954),(s,Q(411,1000),Q(412,1000)),(t,Q(611,1000),Q(612,1000))):
    assert L<X[0]<X[1]<H
assert (a%4,b%4,c%4)==(2,0,0) and all(f(j)%2 for j in (0,1))
assert (a+2*b+4*c+1)%7==0 and (b+4*c)%7==6 and norm(-2,1,0)==-7
for p,roots,expected,r0 in [(13,(34,140,163),(108,87,39),7),(29,(409,511,761),(232,553,571),3)]:
    assert least(p)==p and len({r%p for r in roots})==3
    assert all(f(r)%(p*p)==0 and (3*r*r+2*r-2)%p for r in roots)
    residues=tuple((a+b*r+c*r*r)%(p*p) for r in roots)
    assert residues==expected
    for r,y in zip(roots,residues):
        assert (y%p==0)==(r%p==r0) and y!=0
N=[norm(a,b,c),norm(a+1,b,c),norm(2*a+1,2*b,2*c)]
assert N==[8*13*29*16339,7*547*116411,2141*741721]
ps=(13,29,16339,7,547,116411,2141,741721)
assert len(set(ps))==len(ps) and all(least(p)==p for p in ps)
E=8*(N[0]*N[1]*N[2])**2
B=mul(add(v,fixed(1)),mul(add(s,fixed(1)),add(t,fixed(1))))
W=mul(fixed(4),mul(v,t))
hy=mul(B,W)
assert 147**3<min(B[0],W[0])<min(B[1],W[1])<98**6  # toy A=1 only
assert E>hy[1] and hy[1]<20*v[0]**2
r=Q(1259,1000)
assert r**3<2 and (1+r+7/r)**3<480
assert 7*481==3367
for M in range(3,8):
    n=factorial(M); p=least(f(n))
    assert p>M and f(n%p)%p==0
print('PASS: cyclic cubic CRT, two short intervals, exact cap and endpoint constants')
