#!/usr/bin/env python3
"""Check exact cyclic cokernels and comparison maps on actual K4 tags."""
from itertools import product,combinations
from math import gcd
from sympy import Matrix,zeros
from cyclotomic_bit_atlas import smith
from two_row_parity import manual_smith
from k4_pinned_transfer import layer

E=list(combinations(range(4),2))


def make(q):
    R=[(a,b,c,(-a-b-c)%q) for a,b,c in product(range(q),repeat=3)]
    P=[]
    for f in E:
        d={}
        for i,r in enumerate(R):
            d.setdefault(tuple(r[j] for j in range(4) if j not in f),[]).append(i)
        P.append(list(d.values()))
    return R,P


def compressed(q):
    Q=zeros(4*(q-1),q**3)
    records,_=make(q)
    for k,r in enumerate(records):
        for i,g in enumerate(r):
            if g:Q[i*(q-1)+g-1,k]=1
    cols=[]
    def tag(i,j,g):
        v=zeros(6*(q-1),1)
        if g:v[E.index(tuple(sorted((i,j))))*(q-1)+g-1]=1
        return v
    for i,j in E:
        for l in range(4):
            if l in (i,j):continue
            for s,t,d in product(range(q),repeat=3):
                if d:cols.append(tag(i,l,(s+d)%q)-tag(i,l,s)+tag(j,l,(t-d)%q)-tag(j,l,t))
    R=Matrix.hstack(*cols)
    return Q,R


def full(q):
    r,p=make(q);n=len(r)
    pin={e:[15^((1<<e[0])|(1<<e[1]))] for e in E}
    for k in (2,3):
        M=layer(n,p,k,pin)
        z=smith(M);assert z==manual_smith(M);assert [v for v in z if v!=1]==[q]


def test(q):
    Q,R=compressed(q)
    for M in (Q,R):
        d=smith(M);assert d==manual_smith(M)
        assert [x for x in d if x!=1]==[q] and len(d)==M.rows
    records,_=make(q)
    for r in records:
        for i in range(4):
            s=sum((r[i]+r[j])%q for j in range(4) if i!=j)%q
            assert s==2*r[i]%q
        for i,j in E:
            assert (r[i]+r[j])%q==(r[i]%q+r[j]%q)%q
    assert len({2*s%q for s in range(q)})==q//gcd(q,2)
    if q<=4:full(q)
    print(q,'canonical vacancy transfer image order',q//gcd(q,2),'exact controls passed',flush=True)


if __name__=='__main__':
    for q in (2,3,4,8):test(q)
