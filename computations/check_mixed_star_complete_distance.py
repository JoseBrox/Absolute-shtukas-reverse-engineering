#!/usr/bin/env python3
"""Independent circular tree and exact weighted observer-row lattice checks."""
from itertools import combinations
from collections import Counter
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form as snf

def dist(d,a,b):
    v=(a-b)%d
    return min(v,d-v)
def tree(d,ps):
    p=sorted(range(len(ps)),key=lambda i:ps[i])
    gaps=[ps[p[j+1]]-ps[p[j]] for j in range(len(p)-1)]
    gaps.append(d+ps[p[0]]-ps[p[-1]])
    pivot=max(range(len(p)),key=lambda j:gaps[j])
    p=p[pivot+1:]+p[:pivot+1]
    return p,gaps
def drop(d,ps):
    hj=[max((j-v)%d for v in ps) for j in range(d)]
    return min(hj),sum(v-j for j,v in enumerate(hj))
def xpow(d,m,r):
    X=s.zeros(d)
    for j in range(d):X[(j+r)%d,j]=m**((j+r)//d)
    return X
def weighted_rows(d,m,ps,pairs):
    out=[]
    for i,j in pairs:
        e=s.Matrix([int(k==i)-int(k==j) for k in range(1,len(ps))])
        out.append(s.kronecker_product(e,xpow(d,m,dist(d,ps[i],ps[j]))))
    return s.Matrix.hstack(*out)

n=0
for d in range(2,20):
    for a0 in range(d):
        for a1 in range(d-a0):
            for b0 in range(d-a0-a1):
                for b1 in range(d-a0-a1-b0):
                    ps=[0,a0+b0,a0+b1,a1+b0,a1+b1]
                    p,g=tree(d,ps)
                    w=[dist(d,ps[i],ps[j]) for i,j in zip(p,p[1:])]
                    for u,v in combinations(range(len(p)),2):
                        assert max(w[u:v])<=dist(d,ps[p[u]],ps[p[v]])
                    ds,rv=drop(d,ps)
                    assert sum(w)==ds and rv==(d*d-sum(x*x for x in g))//2
                    n+=1

rows=[]
for sh,expect in [((0,0,1,2),(2,7,[0,0,1,1])),((0,0,1,3),(3,8,[0,0,1,2]))]:
    a,b,c,e=sh
    ps=[0,a+c,a+e,b+c,b+e]
    K=sum(min(x,5-x) for x in sh)
    near=[dist(5,0,x) for x in ps[1:]]
    raw=[x*(5-x) for x in ps[1:]]
    assert K==3 and near==[1,2,1,2] and raw==[4,6,4,6]
    p,_=tree(5,ps)
    ws=sorted(dist(5,ps[i],ps[j]) for i,j in zip(p,p[1:]))
    assert (*drop(5,ps),ws)==expect
    for m in (6,12,24):
        A=hnf(weighted_rows(5,m,ps,combinations(range(5),2)))
        T=hnf(weighted_rows(5,m,ps,zip(p,p[1:])))
        assert A==T
        B=snf(A,domain=s.ZZ)
        assert Counter(abs(int(B[i,i])) for i in range(A.rows))[m]==expect[0]
    rows.append((ps,expect))
print(n,'actual no-carry circular bottleneck cases; six exact mixed-prime weighted lattice checks; identical separate four profiles but different joint profiles')
