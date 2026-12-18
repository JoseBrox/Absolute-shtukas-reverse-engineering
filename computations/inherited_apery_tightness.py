#!/usr/bin/env python3
"""Exact inherited semigroup persistence, depth and sharp root branches."""
from itertools import combinations,product
from math import gcd
from multi_root_tracked_branch_prices import apery

def gaps(A,L):
    s=apery(A,L)
    F=max(s)-L
    G={i for i in range(1,F+1) if i<s[i%L]}
    assert len(G)==sum(v//L for v in s)
    assert max(s)//L<=(F+L)//L
    if G:assert 2*len(G)>=F+1
    return G

def sharp():
    c=0
    for m in range(3,32,2):
        L=6*(m+2);Lp=m*L
        G=gaps([2,3],L)
        P=gaps([2,m+2,3*m],Lp)
        assert G=={1}
        assert {x//m for x in P if x%m==0}==G
        assert len(P)==(m+1)//2
        c+=1
    return c

def finite():
    c=0
    for a,b,d in combinations(range(2,17),3):
        if gcd(a,gcd(b,d))>1:continue
        L=a*b*d; G=gaps([a,b,d],L)
        for m in range(2,16):
            old={x//m for x in G if x%m==0}
            if old:assert 2*len(G)>=m*max(old)+1>=m*len(old)
            c+=1
    return c

def cartesian():
    c=0
    for p,n,m,N in product((2,3,5,7),(1,8,12,18),range(1,21),range(1,4)):
        if gcd(p,n)>1 or m%p!=1:continue
        G=gaps([p,n],p*n*N)
        G2=gaps([p,m*n],p*m*n*N)
        assert {x//m for x in G2 if x%m==0}==G
        assert len(G)==(p-1)*(n-1)//2
        assert len(G2)==(p-1)*(m*n-1)//2
        c+=1
    return c

if __name__=='__main__':
    print(sharp(),'sharp marked root semigroup branches')
    print(finite(),'finite exact genus/depth/quotient tests')
    print(cartesian(),'exact whole-Cartesian inherited normalized branch orders')
