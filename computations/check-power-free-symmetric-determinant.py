#!/usr/bin/env python3
"""Exact determinant root counts, finite squarefree box, and paired-shear controls."""
from fractions import Fraction as Q
from itertools import product
from math import gcd,isqrt


def primes(n):
    a=bytearray(b"\1")*(n+1)
    if n<2:
        return []
    a[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if a[p]:
            a[p*p:n+1:p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]


def root(p,k):
    if k==0:
        return 1
    if k==1:
        return p*p
    return (p*p-1)*p**(2*k-2)+p**3*root(p,k-2)


def root_independent(q,c=0):
    # For fixed x,z the affine linear y fibre has gcd(x,q) solutions or none.
    return sum(gcd(x,q) for x,z in product(range(q),repeat=2)
               if (z*z-c*x*x)%gcd(x,q)==0)


def root_checks():
    choice=[(2,k) for k in range(1,10)]+[(3,k) for k in range(1,6)]+[
        (5,k) for k in range(1,4)]+[(7,k) for k in range(1,4)]+[(11,k) for k in range(1,3)]
    for p,k in choice:
        q=p**k
        assert root_independent(q)==root(p,k)
        assert root_independent(q,-17)==root_independent(q,17)==root(p,k)
        assert root(p,k)<=2*q*q
        if q<=17:
            assert sum((x*y-z*z)%q==0 for x,y,z in product(range(q),repeat=3))==root(p,k)
    return len(choice)


def squarefree_mask(n):
    a=bytearray(b"\1")*(n+1)
    a[0]=0
    for p in primes(isqrt(n)):
        q=p*p
        a[q:n+1:q]=b"\0"*((n-q)//q+1)
    return a


def box(B):
    Y=4*B*B
    sf=squarefree_mask(Y)
    multiplicity=[0]*(Y+1)
    for x,y in product(range(B,2*B+1),repeat=2):
        multiplicity[x*y]+=1
    terms=[(n,j) for n,j in enumerate(multiplicity) if j]
    return sum(j*sf[n-z*z] for z in range(1,B) for n,j in terms)


def brute(B):
    pp=[p*p for p in primes(2*B)]
    count=0
    for x,y,z in product(range(B,2*B+1),range(B,2*B+1),range(1,B)):
        n=x*y-z*z
        if n>0 and all(n%d for d in pp):
            count+=1
    return count


def density(z):
    scale=10**36
    lo=hi=scale
    for p in primes(z):
        n,d=p**4-p*p-p+1,p**4
        lo,hi=lo*n//d,-((-hi*n)//d)
    # Sum_{n>z} (n^-2+n^-3); the negative p^-4 improves the tail.
    return Q(lo,scale)-Q(1,z)-Q(1,2*z*z),Q(hi,scale)


def crt(a,M,b,N):
    assert gcd(M,N)==1
    return a+M*((b-a)*pow(M,-1,N)%N),M*N


def shear_checks():
    # Exact plus-shear kill and verification of the full minus-shear local
    # survival at the specified and bad primes; large-prime survival proved
    # separately by progression counting, not by factoring giant values here.
    B,k=3,2
    M=2**8*3**5*5**3*7
    points=list(product(range(B,2*B+1),range(B,2*B+1),range(1,B)))
    T=len(points)
    R=max(8*T,4*B*B)
    P=M
    for p in primes(R):
        q=p**k
        P=P*q//gcd(P,q)
    chosen=[p for p in primes(20000) if p>32*B**4 and M%p]
    assert len(chosen)>=T
    assigned={}
    c=0
    for (x,y,z),p in zip(points,chosen):
        q=p**k
        v=x*y-z*z
        c,P=crt(c,P,-v*pow(x*x,-1,q)%q,q)
        assigned[(x,y,z)]=p
    assert c>4 and c%M==0
    for x,y,z in points:
        v=x*y-z*z
        fplus,fminus=v+c*x*x,v-c*x*x
        assert (fplus-v)%M==(fminus-v)%M==0
        assert fplus>0 and fplus%assigned[(x,y,z)]**k==0
        assert all(fminus%p for p in assigned.values())
        assert all(fminus%p**k==v%p**k for p in primes(R))
    # At t<=W, nonzero absolute values <=12 B^2 P W; hence the
    # explicit union-bound threshold W yields <=W/8 new-prime exceptions.
    W=(8*T)**2*12*B*B*P
    assert T*T*12*B*B*P*W <= (W//8)**2
    return T,c.bit_length(),P.bit_length()


if __name__=="__main__":
    print(f"PASS: {root_checks()} all-prime recurrence/brute-census controls")
    for B in (3,5,12,24,32):
        assert box(B)==brute(B)
    B=512
    n=box(B)
    assert n==72080150
    frac=Q(n,(B+1)**2*(B-1))
    lo,hi=density(1_000_000)
    assert Q(53589,100000)<lo<hi<Q(53590,100000) and lo>Q(1,2)
    assert Q(97,10**6)<frac-hi<frac-lo<Q(99,10**6)<Q(1,10000)
    t,cb,pb=shear_checks()
    print(f"PASS: 72,080,150 k-free determinants out of {(B+1)**2*(B-1)}; "
          f"error <1/10000; {t} genuine paired-shear pointwise controls "
          f"({cb}-bit CRT representative, {pb}-bit period)")
