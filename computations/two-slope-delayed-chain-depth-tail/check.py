#!/usr/bin/env python3
"""Integer nullspace/read checks and rational timing checks for a literal #86 block.
This does not reconstruct the native EX source."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

def det(A):
    if not A: return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in A[1:]]) for j,x in enumerate(A[0]) if x)

def release(A,m,c,b):
    # Build literal integral source vectors, then apply A; do not solve mod p.
    seq=[]
    if c==0:
        for j in range(1,b+1):
            y=[0]+[int(i==j) for i in range(1,m+1)]
            x=[0]*(m+1)
            for i in range(m,1,-1):x[i-1]=2*x[i]-y[i]
            x[0]=y[1]-2*x[1]
            seq.append(x)
    elif c<=b:
        for j in range(c,b):
            x=[0]*(m+1);x[j]=1;seq.append(x)
        x=[0]*(m+1);x[m]=1
        for i in range(m,b,-1):x[i-1]=2*x[i]
        seq.append(x)
    out=[]
    for x in seq:
        assert all(v==0 for v in x[:c])
        y=tuple(sum(a*v for a,v in zip(row,x)) for row in A)
        assert not any(y[b:]);out.append(y)
    return out

states=words=smith_checks=0
for m in range(1,5):
    A=[[int(i==1 and j==0)+(2 if j==i else 0)-(1 if i>1 and j==i-1 else 0)
         for j in range(m+1)] for i in range(1,m+1)]
    for points in combinations(range(2*m+1),m):
        P=set(points); b=c=0; observed={(0,)*m}; birth=[]; roots=[]; live=[]
        for i in range(-1,2*m+1):
            if i>=0:
                if i in P:
                    b+=1; birth.append(c)
                    if c<=b: live.append(b-1)
                    if c==b: roots.append(m-b+1)
                else:c+=1
            observed.update(release(A,m,c,b));states+=1
        assert all(all(v[j]==0 for j in range(m) if j not in live) for v in observed)
        cols=list(set(tuple(v[j] for j in live) for v in observed if any(v)))
        n=len(live); want=sorted([0]*(n-len(roots))+roots)
        for k in range(1,n+1):
            d=0
            for I in combinations(range(n),k):
                for columns in combinations(cols,k):
                    d=gcd(d,det([[v[j] for v in columns] for j in I]))
            assert d==2**sum(want[:k]);smith_checks+=1
        words+=1

checks=0
for m in range(1,7):
    donors=[F(1,4)+F((j+1)*(j+2),2*(m+1)*(m+2)) for j in range(m+1)]
    for b0,b1 in product((F(1,20),F(1,10),F(1,4)),(F(0),F(1,16),F(1,8))):
        births=[F(1,4)+b0+F(j,3*m)+b1*F(j*j,m*m) for j in range(1,m+1)]
        if births[-1]>F(7,8):continue
        lo,hi=-F(1,64),F(1,64)
        # Native endpoint equations: earlier a, lower terminal f, upper terminal e.
        a,f,e=F(10),F(29),F(31)
        ear=[a+x for x in births]
        term=[(f+d/16 if (j%2)==0 else e-d/16) for j,d in enumerate(donors)]
        walls=sorted(set([lo,hi]+[min(hi,max(lo,(d-b)/17)) for d in donors for b in births]))
        integral=F(0)
        for left,right in zip(walls,walls[1:]):
            th=(left+right)/2
            live_d=[min(16*(v-f-th),16*(e-v-th)) for v in term]
            live_r=[u-a+th for u in ear]
            assert live_d==[d-16*th for d in donors] and live_r==[b+th for b in births]
            assert all(0<u<1 for u in live_d+live_r)
            roots=[j for j,R in enumerate(live_r,1) if sum(D<=R for D in live_d)==j]
            integral+=(right-left)*sum(m-j+1 for j in roots)
            checks+=1
        split=sum((m-j+1)*max(F(0),min(hi,(donors[j]-births[j-1])/17)-max(lo,(donors[j-1]-births[j-1])/17))
                  for j in range(1,m+1))
        assert integral==split and integral<=m*(donors[-1]-donors[0])/17

print("exact integer event orders",words,"source states",states,"Smith determinantal checks",smith_checks)
print("exact native affine endpoint and timing window cells",checks)
print("scope: controls of the literal chain transfer only; no computation of the native common-limit charge")
