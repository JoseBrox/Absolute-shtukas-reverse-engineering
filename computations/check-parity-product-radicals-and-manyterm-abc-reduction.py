#!/usr/bin/env python3
"""Exact arithmetic for the parity packet and the many-term zero-sum frame."""

from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd, prod


def v(n,p):
    n=abs(n)
    assert n
    j=0
    while n%p==0:
        j+=1; n//=p
    return j


def fold(cells,n,p,cap=None):
    use=lambda x:min(v(x,p),cap) if cap is not None else v(x,p)
    old={i:use(n+i) for i in range(1,17)}
    new=[sum(old[i] for i in cell) for cell in cells]
    powerful=lambda exps:sum(t for t in exps if t>=2)
    return max(new)-max(old.values()),powerful(new)-powerful(old.values())


def crt(xs,ps):
    M=prod(ps)
    return sum(a*(M//p)*pow(M//p,-1,p) for a,p in zip(xs,ps))%M


def parity_checks():
    one=[(i+1,i+4) for i in range(0,16,4)]+[(i+2,i+3) for i in range(0,16,4)]
    both=((1,4,13,16),(5,8,9,12),(2,3,14,15),(6,7,10,11))
    assert fold(one,2,3)==(1,3)
    table=[]; moduli=[]; cases=0
    primes=(2,3,5,7,11,13)
    residues=(0,5,4,2,8,11)
    for p in primes:
        L=1
        while p**L<=15:
            L+=1
        data=[fold(both,n,p,L) for n in range(p**L)]
        table.append(tuple(max(pair[i] for pair in data) for i in range(2)))
        moduli.append(p**(L+1))
        cases+=len(data)
    assert table==[(2,4),(4,4),(1,4),(1,2),(1,2),(1,2)]
    n=crt(residues,moduli)
    assert [fold(both,n,p) for p in primes]==table
    assert {p for p in (2,3,5,7,11,13,17,19)
            if any((i-j)%p==0 for C in both for i in C for j in C if i!=j)}==set(primes)
    # Actual unit alpha->beta jump; beta mate is neutral and unaffected.
    x,y=(F(1),F(1)),(F(3),F(1,3))
    assert prod(x)==prod(y)==1
    c=1; targets=(2**5-c,1)
    assert [v(int((targets[0]+c*source[0])*targets[1]),2) for source in (x,y)]==[5,1]
    return cases,n,table


def det(A):
    A=[list(row) for row in A]; s=1; p=1
    for k in range(len(A)-1):
        if not A[k][k]:
            i=next(i for i in range(k+1,len(A)) if A[i][k])
            A[i],A[k]=A[k],A[i];s=-s
        q=A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                t=q*A[i][j]-A[i][k]*A[k][j]
                assert t%p==0
                A[i][j]=t//p
            A[i][k]=0
        p=q
    return s*A[-1][-1]


def coeff_frames():
    tests=0
    for n in range(2,16):
        forms=[[1]*n]+[[int(i==j) for j in range(n)] for i in range(n)]
        for j in range(n+1):
            assert abs(det(forms[:j]+forms[j+1:]))==1
            tests+=1
    return tests


def pfs(m):
    m=abs(m)
    out=[]
    for p in range(2,m+1):
        if m%p==0:
            out.append(p)
            while m%p==0:
                m//=p
        if m==1:
            break
    return out


def frame_identities():
    checked=0
    for y in product(range(-4,5),repeat=3):
        x=(-sum(y),)+y
        if any(t==0 for t in x):
            continue
        if any(sum(t*keep for t,keep in zip(x,mask))==0 for mask in product((0,1),repeat=4)
               if 0<sum(mask)<4):
            continue
        g=reduce(gcd,x); z=tuple(t//g for t in x)
        M=max(map(abs,z)); delta_product=F(1)
        for omitted in range(len(z)):
            tail=z[:omitted]+z[omitted+1:]
            assert reduce(gcd,tail)==1
            My=max(map(abs,tail)); delta_product*=F(M,My)
            at_inf=prod(F(My,abs(t)) for i,t in enumerate(z) if i!=max(range(len(z)),key=lambda i:abs(z[i])))
            finite=1
            for p in set(p for t in z for p in pfs(t)):
                orders=[v(t,p) for t in z]
                m0=min(orders); i0=orders.index(m0)
                caps=[i-m0 for i in orders]
                finite*=p**sum(a for i,a in enumerate(caps) if i!=i0)
                assert min(v(t,p) for t in tail)==m0
            assert at_inf*finite==M*My**len(tail)
            checked+=1
        assert delta_product<=len(y)
        assert delta_product==F(M,sorted(map(abs,z))[-2])
    # Irreducible cubic x^3-3x-1, units alpha and alpha+1, and a unique
    # infinity maximum on a different marked label in each isolating interval.
    f=lambda z:z**3-3*z-1
    assert (f(-2),f(-1),f(0),f(1),f(2))==(-3,1,-1,-3,1)
    assert -f(0)==1 and -f(-1)==-1
    return checked


if __name__=='__main__':
    print('parity counts, CRT witness and exact orders:',parity_checks(),
          '; integral simplex frames:',coeff_frames(),'; exact multiplicative height reductions:',frame_identities())
