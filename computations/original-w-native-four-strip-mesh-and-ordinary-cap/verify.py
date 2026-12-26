#!/usr/bin/env python3
"""Exact geometry and double-monotone telescope controls for AP28Z."""
from fractions import Fraction as Q
from itertools import product

kap=Q(1,16)
def geometry():
    checks=0
    for omega,lam,n in product((Q(1,100),Q(1,16),Q(1,9)),
                               (Q(1,129),Q(1,256),Q(1,999)),(9,27,81,243)):
        eta=lam/32
        t=n*4//9
        assert Q(t,n)==Q(4,9)
        assert Q(n-t,n)==Q(5,9)
        d=omega/n
        theta=(-eta/8,0,eta/8)
        a=lambda i,j: Q(-3,2)+i*d-j
        b=lambda i,j: Q(3,2)+i*d+j
        f=lambda i,j: -1+kap*i*d+j
        e=lambda i,j: 1-kap*i*d-j
        assert max(a(n,j) for j in theta)<min(b(0,j) for j in theta)
        for i,j in product(range(n),theta):
            assert b(i+1,j)>b(i,j) and a(i+1,j)>a(i,j)
            assert f(i+1,j)>f(i,j) and e(i+1,j)<e(i,j)
            assert f(n,j)<e(n,j)
            assert f(n,j)<-lam/2+j<lam/2-j<e(n,j)
            # Fine cell i sits in one actual coarser native wide cell.
            if n>9:
                k=i//3
                assert f(i,j)>=f(3*k,j) and e(i,j)<=e(3*k,j)
                assert a(i+1,j)<=a(3*(k+1),j) and b(i,j)>=b(3*k,j)
            checks+=1
        for i in range(n+1):
            for sd,td in ((kat,0) for kat in (0,1)):
                assert f(i,0)+kap*sd+td>=f(i,0)
                assert e(i,0)-kap*sd-td<=e(i,0)
                assert b(i,0)+sd+td>=b(i,0)
            for s,t0 in zip(theta,theta[1:]):
                assert b(i,s)<b(i,t0) and f(i,s)<f(i,t0) and e(i,s)>e(i,t0)
    return checks
print("exact fixed-special native endpoint and nested-grid controls",geometry())

# Step-density checks of the order lemma on rational controls;
# q(a;s,theta) is nonincreasing separately in s and theta.
def telescope():
    rows=0
    for n,off,scale in product((3,5,9,27),(Q(-2,7),Q(1,11),Q(8,9)),(1,2,7)):
        d=Q(1,n)
        ts=[off+i*d for i in range(n+1)]
        items=[(Q((7*j)%31,31),Q((11*j)%37,37)-Q(1,3),Q(j+1,231))
               for j in range(21)]
        D=Q(9,7)
        lo=Q(-5,9);hi=Q(7,8)
        length=lambda a,b,c,d:max(Q(0),min(b,d)-max(a,c))
        total=Q(0)
        q=lambda s,theta:sum(w for u,v,w in items if s<u and theta<v)
        for i in range(n):
            gap=q(i*d,ts[i])-q((i+1)*d,ts[i+1])
            assert gap>=0
            raw=Q(0)
            for u,v,w in items:
                if i*d<u<=(i+1)*d:
                    left=max(ts[i],lo);right=min(ts[i+1],hi,v)
                    raw+=w*length(left,right,lo,hi)
            assert raw<=d*gap
            total+=D*scale*raw
        assert total<=D*scale*d*(q(0,ts[0])-q(1,ts[-1]))
        assert total<=D*scale*d
        rows+=1
    return rows
print("exact bounded-density two-variable telescope controls",telescope())
print("native bounds measure rank and fresh finite width, not a weighted prime sum")
