#!/usr/bin/env python3
"""Actual many-root matrices, tracked Apéry image maps and sign branches."""
from itertools import product
from math import lcm,prod
from heapq import heappush,heappop
from sympy import zeros
from relative_native_frobenius_square import smith
def valuation(d, p):
    k = 0
    while d % p == 0:
        k += 1
        d //= p
    return k

def apery(A,L):
    out=[None]*L;todo=[(0,0)]
    while todo:
        d,i=heappop(todo)
        if out[i] is not None:continue
        out[i]=d
        for a in A:
            if out[(i+a)%L] is None:heappush(todo,(d+a,(i+a)%L))
    assert all(x is not None for x in out)
    return out

def cartesian(p,N,m):
    J=lcm(*m);L=N*J
    a=[J//x for x in m]
    src=N*prod(m)
    T=zeros(L,src)
    rr=[range(N*m[0])]+[range(x) for x in m[1:]]
    for col,c in enumerate(product(*rr)):
        q,j=divmod(sum(i*x for i,x in zip(a,c)),L)
        T[j,col]=p**q
    s=apery(a,L)
    expected=sorted(p**(z//L) for z in s)
    actual=smith(T)
    assert actual==expected
    assert max(s)//L<=(N-1+len(m)-sum(1/x for x in m))//N
    return s,actual

def tests():
    count=0
    for p,N,m in product((2,3,5),range(1,4),((2,2,2),(2,2,3),(2,3,3),(2,3,5),(2,3,6),(2,3,7),(2,4,6),(3,4,5),(2,2,3,3))):
        s,d=cartesian(p,N,m)
        if m==(2,3,7) and N==1:
            assert d==[1]*21+[p]*20+[p**2]
            assert max(s)-42+1==44
            A=(21,14,6);L=42
            for i,j,k in ((0,1,2),(0,2,1),(1,2,0)):
                t=apery([L//lcm(m[i],m[j]), A[k]],L)
                assert all((q-r)%42==0 and q>=r for q,r in zip(s,t))
                assert s[1]==85 and t[1]==43
        if m==(2,3,6):assert all(x==1 for x in d)
        count+=1
    return count

def colon():
    cases=0
    for p,N,ratios in product((2,3,5),range(1,3),((2,3),(3,4),(2,3,5),(2,3,7),(2,3,6),(2,4,6))):
        J=lcm(*ratios);L=N*J;A=[J//m for m in ratios]
        s=apery(A,L)
        for d in (1,2,3,4):
            exps=[max(0,(s[(j+d)%L]-s[j]-d)//L) for j in range(L)]
            # Independently compute membership by brute semigroup up to the
            # largest basis-plus-conductor power and test successive p multiples.
            M=max(s)+L+d
            seen={0}
            for i in range(1,2*M+1):
                if any(i-a in seen for a in A):seen.add(i)
            exps2=[next(k for k in range(4) if j+d+k*L in seen) for j in s]
            assert exps==exps2
            assert sum(exps)<=sum(v//L for v in s)
            if ratios==(2,3,7) and N==1 and d==1:
                assert sorted(exps)==[0]*32+[1]*9+[2]
            cases+=1
    return cases

def branches(p,N,k):
    L=2*N;labels=list(product((0,1),repeat=k-1))
    s=L*len(labels);T=zeros(s,s)
    for i,sgn in enumerate(labels):
        for j,b in enumerate(labels):
            sig=(-1)**sum(s*t for s,t in zip(sgn,b)); a=sum(b)
            for c in range(L):
                q,r=divmod(a+c,L)
                T[L*i+r,L*j+c]=sig*p**q
    S=smith(T)
    exps=sorted((sum(b) if p==2 else 0)+(sum(b)+L-1-r)//L for b in labels for r in range(L))
    assert [valuation(v,p) for v in S]==exps
    if p==2 and N==1 and k==3:assert S==[1,1,2,2,4,4,8,8]

if __name__=='__main__':
    print(tests(),'actual selected-branch Cartesian Smith, conductor and tracked-comparison cases')
    count=0
    for p,N,k in product((2,3,5),range(1,4),range(2,6)):
        branches(p,N,k)
        count+=1
    print(count,'actual joint sign-branch integer Smith forms')
    print(colon(),'exact marked multi-root parity-saturation domain checks')
