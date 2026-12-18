#!/usr/bin/env python3
"""Independent SNF computation for weighted mask and parity columns, r=4."""
from itertools import combinations
from random import Random
from sympy import Matrix,zeros
from check_parity_weighted import high_columns,smith,components

vertices=list(range(4));edges=list(combinations(vertices,2));N=16
cols={e:high_columns(*e,4) for e in edges}
def groups(G):
    p=[{i} for i in vertices]
    for i,j in G:
        u=next(x for x in p if i in x);v=next(x for x in p if j in x)
        if u!=v:p.remove(u);p.remove(v);p.append(u|v)
    return p

def vp(n,p):
    if not n:return 10000
    v=0
    while not n%p:n//=p;v+=1
    return v

def check(weights,masks):
    A=[w*x for e,w in zip(edges,weights) if w for x in cols[e]]
    for mask,k,w in masks:
        for S in range(N):
            if w and (mask&S).bit_count()>=k:
                v=zeros(N,1);v[S]=w;A.append(v)
    ds=smith(Matrix.hstack(*A) if A else zeros(16,0))
    for p in (2,3,5):
        n=0;old=[]
        for t in range(4):
            G=[e for e,w in zip(edges,weights) if vp(w,p)<=t];parts=groups(G)
            pin=[(m,k) for m,k,w in masks if vp(w,p)<=t];survive=0
            for j in range(1<<len(parts)):
                sel=[C for i,C in enumerate(parts) if j>>i&1]
                if any(sum(any(m>>x&1 for x in C) for C in sel)>=k for m,k in pin):continue
                peek=old if p==2 else G
                if all(len(set(components(sorted(C),[e for e in peek if e[0] in C])))==1 for C in sel):survive+=1
            n+=N-survive;assert n==sum(max(0,t+1-vp(x,p)) for x in ds)
            old=G

rng=Random(139140);weights=[0,1,-2,3,4,6,9,-10,12]
for _ in range(150):
    W=[rng.choice(weights) for e in edges];M=[]
    for j in range(rng.randrange(1,5)):
        mask=rng.randrange(16);k=rng.randrange(0,mask.bit_count()+2);M.append((mask,k,rng.choice(weights)))
    check(W,M)
print('All 1800 prime-depth readings for 150 weighted parity + mask families agree with directly computed integer Smith forms.')
