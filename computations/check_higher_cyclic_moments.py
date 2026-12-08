#!/usr/bin/env python3
"""A17: exact higher weighted norm, shift, tower and effective-order identities.
The tests use integer exponent lattices; they do not prove cohomological descent.
"""
from math import comb, factorial


def poly(i,j):
    return i**j  # including 0**0=1 for the norm


def shift(e,a=1):
    n=len(e)
    return [e[(i-a)%n] for i in range(n)]


def c(j,l,a=1):
    return comb(j,l)*(-a)**(j-l)


def ce(n,j):
    z=(n-1)**j-(-1)**j
    assert z%n==0
    return z//n


def add(a,b):
    return [x+y for x,y in zip(a,b)]


def mul(A,B,n):
    return [[sum(a*b for a,b in zip(row,col))%n for col in zip(*B)] for row in A]


def check_shifts():
    count=0; groups=0
    for p,r in ((5,1),(5,2),(5,3),(7,1),(7,2),(11,1),(11,2)):
        n=p**r
        for k in range(1,min(p-2,8)+1):
            es=[[poly(i,j) for i in range(n)] for j in range(k+1)]
            for j in range(k+1):
                for a in (0,1,2,n-1,n,n+1):
                    rhs=[]
                    for i in range(n):
                        numerator=poly((i-a)%n,j)-poly(i-a,j)
                        assert numerator%n==0
                        rhs.append(sum(c(j,l,a)*es[l][i] for l in range(j+1))+numerator)
                    assert shift(es[j],a)==rhs
                    count+=1
            # Pascal translation has exact nilpotence index k+1.
            A=[[c(i,j) if j<=i else 0 for j in range(k+1)] for i in range(k+1)]
            B=[[(A[i][j]-int(i==j))%n for j in range(k+1)] for i in range(k+1)]
            C=B
            for _ in range(k-1): C=mul(C,B,n)
            assert C[k][0]%n==(-1)**k*factorial(k)%n and C[k][0]%p
            assert mul(C,B,n)==[[0]*(k+1) for _ in range(k+1)]
            groups+=1
    print('weighted shift identities:',count,'exact nilpotence cases:',groups)


def check_towers():
    count=0
    for p,r in ((5,1),(5,2),(7,1),(11,1)):
        n=p**r;N=p*n
        k=min(p-2,8)
        hs=[]
        for j in range(k+1):
            h=[(poly(i,j)-poly(i%n,j))//n for i in range(N)]
            assert [n*x for x in h]==[poly(i,j)-poly(i%n,j) for i in range(N)]
            hs.append(h)
            rhs=[sum(c(j,l)*hs[l][i] for l in range(j+1))+
                 p*ce(N,j)*int(i==0)-ce(n,j)*int(i%n==0) for i in range(N)]
            assert shift(h)==rhs
            count+=1
            # Adjacent transitions telescope with the correct n-th root powers.
            M=p*N
            for i in range(M):
                h_direct=(poly(i,j)-poly(i%n,j))//n
                h_1=(poly(i,j)-poly(i%N,j))//N
                h_2=hs[j][i%N]
                assert h_direct==p*h_1+h_2
                count+=1
    print('auxiliary tower weighted transition cases:',count)


def check_effective():
    count=0;collapse=0
    for p in (5,7,11):
        for r in range(1,4):
            n=p**r
            for a in range(r+1):
                g=p**a;d=n//g
                hs=[]
                for j in range(0,min(p-2,8)+1):
                    W=[sum(poly(i+h*d,j) for h in range(g)) for i in range(d)]
                    dif=[W[i]-g*poly(i,j) for i in range(d)]
                    assert all(x%n==0 for x in dif)
                    h=[x//n for x in dif]
                    hs.append(h)
                    rhs=[sum(c(j,l)*hs[l][i] for l in range(j+1))+
                         (ce(n,j)-ce(d,j))*int(i==0) for i in range(d)]
                    assert shift(h)==rhs
                    count+=1
            for j in range(1,2*p+2):
                assert sum(i**j for i in range(n))%n==((-n//p)%n if j%(p-1)==0 else 0)
                collapse+=1
    print('effective-order integral regrouping and shift cases:',count,
          'collapsed power-sum cases:',collapse)


if __name__=='__main__':
    check_shifts();check_towers();check_effective()
