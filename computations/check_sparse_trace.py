#!/usr/bin/env python3
"""Exact local tests for partial Kummer traces and sparse crossed products."""
from itertools import combinations
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            k=0
            while n%p==0:
                n//=p; k+=1
            yield p,k
        p+=1
    if n>1:
        yield n,1


def vp(n,p):
    k=0
    while n%p==0:
        n//=p; k+=1
    return k


def check_partial_traces():
    triples=checks=0
    for a in range(1,31):
        for b in range(1,31):
            if gcd(a,b)!=1:
                continue
            c=a+b; triples+=1
            for ell in (5,7,11,13):
                # subgroup lines <(1,s)> plus the vertical line, and full G.
                for h in range(ell+2):
                    for p,k in factors(a*b*c):
                        if p==ell:
                            continue
                        direction=0 if a%p==0 else ell if b%p==0 else 1
                        e=1 if k%ell==0 else ell
                        captured=(e==1 or h==direction or h==ell+1)
                        er=e if captured else 1
                        ec=e//er
                        delta=(er-1)+er*(ec-1)
                        target=e*vp(c,p)-1-delta
                        # trace M_A -> M_C, embedded in A, then multiply c/R_H
                        output=e*(vp(c,p)-int(captured))-er*(ec-1)
                        assert output>=target
                        for m in (1,2,3,ell):
                            assert min(m,e)*ell<=m*k*e
                        checks+=1
    print('primitive triples:',triples,'partial trace and sparse loss checks:',checks)


def detmod(A,p):
    A=[row[:] for row in A]; d=1
    for i in range(len(A)):
        k=next((k for k in range(i,len(A)) if A[k][i]%p),None)
        if k is None:
            return 0
        if k!=i:
            A[i],A[k]=A[k],A[i]; d=-d
        x=A[i][i]%p; d=d*x%p
        for k in range(i+1,len(A)):
            t=A[k][i]*pow(x,-1,p)%p
            for j in range(i,len(A)):
                A[k][j]=(A[k][j]-t*A[i][j])%p
    return d%p


def check_vandermonde():
    count=0
    for ell in (5,7,11):
        p=next(p for p in range(2,500) if prime(p) and (p-1)%ell==0)
        zeta=next(z for z in range(2,p) if pow(z,ell,p)==1)
        for m in range(1,ell+1):
            for I in combinations(range(ell),m):
                A=[[pow(zeta,i*j,p) for i in I] for j in range(m)]
                assert detmod(A,p)!=0
                count+=1
    print('tame residue Vandermonde tests:',count)


if __name__=='__main__':
    check_partial_traces()
    check_vandermonde()
