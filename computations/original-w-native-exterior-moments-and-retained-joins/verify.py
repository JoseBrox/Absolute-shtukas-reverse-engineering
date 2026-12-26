#!/usr/bin/env python3
"""Check AP28AB's literal shared signed matrix and cofinal scale arithmetic."""
from fractions import Fraction as Q
from itertools import product

def det(a):
    a=[row.copy() for row in a]
    q=1
    for i in range(len(a)-1):
        p=a[i][i]
        assert p>0
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                w=a[j][k]*p-a[j][i]*a[i][k]
                assert w%q==0
                a[j][k]=w//q
        for j in range(i+1,len(a)): a[j][i]=0
        q=p
    return a[-1][-1]

def matrix(n,g):
    L=4*n+4+g
    rows=[]
    def add(data):
        v=[0]*L
        for j,x in data:v[j]=x
        rows.append(v)
    for k in range(n):
        i=4*k
        add([(i,1),(i+1,-1)])
        add([(i,1),(i+2,-1),(i+3,-1)])
    k=4*n
    add([(k,1),(k+1,-1)])
    add([(4*i,1) for i in range(n)]+[(k,-1),(k+2,-1),(k+3,-1)])
    for i in range(g):add([(k,1),(k+4+i,-1)])
    add([(k,1)])
    assert len(rows)==2*n+3+g
    return rows

detchecks=0
for n,g in product((1,2,3,4,7,10),range(6)):
    R=matrix(n,g)
    M=[[int(i==j)+sum(a*b for a,b in zip(u,v)) for j,v in enumerate(R)]
       for i,u in enumerate(R)]
    bracket=11*(3*g+17)+6*n*(g+5)
    assert det(M)==2**g*11**(n-1)*bracket
    assert bracket<=n*(11*(3*g+17)+6*(g+5))
    detchecks+=1
print("exact shared signed Gram determinants",detchecks)

scales=0
for n,h,D,j in product((9,27,81,243,729),(1,3,11,95),(Q(1,317),Q(5,13),Q(1),Q(29,13)),range(1,18)):
    x=h*D/n/Q(j)
    m=n
    while m<2*h*D/x:m*=3
    assert m>=2*n and h*D/m<=x/2
    assert n+m+1<=2*m and m<6*h*D/x
    assert 2*(n+m+1)/x<=24*h*D/x**2
    scales+=1
print("exact cofinal threshold arithmetic controls",scales)
print("scope: moments of normalized capped deficits, not native prime evaluations or a weighted L1 bound")
