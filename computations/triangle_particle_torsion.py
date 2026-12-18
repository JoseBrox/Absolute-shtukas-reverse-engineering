#!/usr/bin/env python3
"""Independent exact controls for the sparse triangle vacancy encoder."""
from check_parity_weighted import smith
from check_parity_two_row import manual_smith
from four_edge_parity_torsion import relation_columns
from math import prod


def partitions(rows):
    n=len(rows)
    def slot(i):
        d={}
        for j,r in enumerate(rows):d.setdefault(r[i],[]).append(j)
        return list(map(tuple,d.values()))
    zero=[(i,) for i in range(n)]
    # physical 01,02,03,12,13,23; triangle on 0,1,2.
    return [slot(2),slot(1),zero,slot(0),zero,zero]


def check(rows,q):
    p=partitions(rows)
    observed=[]
    expected=[[1]]*5
    cyclic=[q] if q>1 else []
    even=[2] if q%2==0 else []
    expected=[[],even,sorted(cyclic+even),cyclic,[]]
    for k in range(5):
        M=relation_columns(len(rows),p,k)
        s=smith(M);assert s==manual_smith(M)
        observed.append([d for d in s if d!=1])
    assert observed==expected,(len(rows),q,observed,expected)
    assert prod(prod(d) for d in observed)==q*q*(4 if even else 1)


def double(m,cyclic):
    rows=[(0,0,0)]
    for i in range(m):
        z=i+1
        e=((i+1)%m+1) if cyclic else (i+2 if i+1<m else 0)
        rows.extend([(z,0,z),(0,z,z),(z,z,e)])
    return rows,(2**m-int(cyclic))


def recur(N):
    rows=[(0,0,0)];c=[1,0,0,0,0]
    for j in range(5,N+1):
        a=[0,0,0]
        for k in [j,j-1,j-5]:a[k%3]=k+1
        rows.append(tuple(a));c.append(c[j-1]+c[j-5])
    for j in [1,2,3,4,N]:
        a=[0,0,0];a[j%3]=j+1;rows.append(tuple(a))
    return rows,c[N]


if __name__=='__main__':
    for m in range(1,8):
        for cyclic in (False,True):check(*double(m,cyclic))
    for N in (5,8,12,17,25,32):check(*recur(N))
    print('100 exact occupancy Smith checks agree in two algorithms: 14 doubling and 6 sparse recurrence profiles.')
