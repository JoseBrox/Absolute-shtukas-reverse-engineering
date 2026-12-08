#!/usr/bin/env python3
"""Exact checks for the augmented-defect comparison (standard library only)."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt


def rad(n):
    r, p = 1, 2
    while p*p <= n:
        if n % p == 0:
            r *= p
            while n % p == 0:
                n //= p
        p += 1
    return r*n


def egcd(a,b):
    if not b:
        return a,1,0
    g,x,y=egcd(b,a%b)
    return g,y,x-(a//b)*y


def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def row(a,b,m):
    c=a+b
    return [a**m//rad(a),b**m//rad(b),-c**m//rad(c)]


def trans(a,b,m,n,q):
    alpha=sum(q**(m*i) for i in range(n))
    beta=alpha*(a+b)**(m*(n-1))
    dm,dn=row(a,b,m),row(a,b,m*n)
    M=[[alpha*int(i==j) for j in range(3)]+[0] for i in range(3)]
    M.append([alpha*x-beta*y for x,y in zip(dn,dm)]+[beta])
    return M,beta


def check_complex():
    triples=checks=0
    for a,b in product(range(1,26),repeat=2):
        if gcd(a,b)!=1 or a+b==2:
            continue
        c=a+b
        ra,rb,rc=map(rad,(a,b,c))
        R=ra*rb*rc
        g,x,y=egcd(rb,ra)
        assert g==1
        la=Q(x*(c//rc),ra)
        lb=Q(-y*(c//rc),rb)
        lc=(a*la+b*lb)/c
        assert la-lb==Q(c,R) and (lc*rc).denominator==1
        triples+=1
        for m in (1,2,3):
            assert gcd(*row(a,b,m))==1
            for n,k in ((2,3),(3,2),(2,2),(3,3)):
                for q in (-2,0,1,2):
                    M,B=trans(a,b,m,n,q)
                    N,C=trans(a,b,m*n,k,q)
                    P,D=trans(a,b,m,n*k,q)
                    assert matmul(N,M)==P and C*B==D
                    assert matmul([[-x for x in row(a,b,m*n)]+[1]],M)==[[B*x for x in [-z for z in row(a,b,m)]+[1]]]
                    checks+=1
    print('primitive triples:',triples,'exact chain/cocycle checks:',checks)


def power_graph(P,n):
    a,b,c,z=P
    s=2*c+z-a-b
    A,B,C=a**n,b**n,c**n
    return A,B,C,A+B-2*C+s**n


def check_scheme():
    count=0
    for P in product(range(-2,3),repeat=4):
        for n,k in ((2,3),(3,2),(2,2),(3,3)):
            assert power_graph(power_graph(P,n),k)==power_graph(P,n*k)
            count+=1
        for p in (2,3,5,7):
            assert all((u-pow(v,p))%p==0 for u,v in zip(power_graph(P,p),P))
            count+=1
    print('polynomial graph composition/Frobenius evaluations:',count)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def check_splittings():
    squares=0
    for m in range(2,42,2):
        a,b,c=(m*m-1)**2,(2*m)**2,(m*m+1)**2
        assert a+b==c and gcd(a,b)==1
        assert max(map(rad,(a,b,c)))<=isqrt(c)
        squares+=1
    # H is the inverse metric matrix; these are all positive definite.
    forms=([[1,0,0],[0,1,0],[0,0,1]],[[2,0,0],[0,3,0],[0,0,5]],[[2,1,0],[1,3,1],[0,1,2]])
    count=0
    for H in forms:
        def den(b):
            w=[1,b,-1-b]
            return dot(w,[dot(row,w) for row in H])
        for p in range(5,250):
            if any(p%d==0 for d in range(2,isqrt(p)+1)) or den(0)*den(-1)%p==0:
                continue
            for r in range(1,p-1):
                if den(r)%p or (den(r+1)-den(r)-(den(2)-2*den(1)+den(0))//2)%p==0:
                    continue
                b=next(x for x in (r+p,r+2*p) if den(x)%(p*p))
                w=[1,b,-1-b]
                Hw=[dot(row,w) for row in H]
                if all(x%p==0 for x in Hw):
                    continue
                assert p<=b<3*p and (b*(b+1))%p and den(b)%p==0
                s=[Q(x,den(b)) for x in Hw]
                assert dot(w,s)==1 and any(x.denominator%p==0 for x in s)
                count+=1
    print('Pythagorean tests:',squares,'new-prime orthogonal splitting tests:',count)


if __name__=='__main__':
    check_complex()
    check_scheme()
    check_splittings()
