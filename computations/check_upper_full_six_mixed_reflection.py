"""Actual upper six-word profiles and ring-independent image certificates."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from pathlib import Path
from runpy import run_path
D=run_path(str(Path(__file__).with_name('check_multi_grade_selective_window.py')))
ids,tags,reps,expected,S=(D[k] for k in ('ids','tags','reps','expected','S'))
d0={s:next(d for d in tags if d[0]==s) for s in ids}
coords=[(s,t) for s in ids for t in (S,*[(i,b) for i in ids if i!=s for b in (0,1)])]
idx={z:i for i,z in enumerate(coords)}
n=len(coords)
E6=list(combinations(ids,2))
obs=[tuple(idx[u,(v,b)] for u,v in ((s,i),(i,s)) for b in (0,1)) for s,i in E6]
side_idx={j for j,(s,t) in enumerate(coords) if t!=S}
origin_idx=[tuple(idx[u,(v,b)] for b in (0,1)) for s,i in E6 for u,v in ((s,i),(i,s))]
assert len({x for p in origin_idx for x in p})==24 and len(origin_idx)==12

def shape(M,E,c,eps):
    rows=[]
    for s in ids:
        x,Z,L=expected(d0[s],M,E,c,eps,'upper')
        i=idx[s,S]
        if not x: rows.append((i,n))
        rows.extend((idx[s,t],n) for t in Z)
        if L is not None: rows.append((idx[s,L],i))
    return tuple(sorted(rows))

stages=sorted({shape(M,E,c,eps) for M in reps for E in combinations(ids,2)
               for c in set(ids)-set(E) for eps in product((-1,1),repeat=2)})
assert len(stages)==85
pins=[sum(1<<i for i in {x for x,y in F}&side_idx) for F in stages]
mask_w=[sum(1<<i for i in e) for e in obs]

def image_columns(forms,words):
    p=list(range(n+1))
    def root(x):
        while p[x]!=x:x=p[x]
        return x
    for A in forms:
        for i,j in A:p[root(i)]=root(j)
    g={}
    zero=root(n)
    for h,E in enumerate(words):
        for i in E:
            j=root(i)
            if j!=zero:g.setdefault(j,[0]*len(words))[h]+=1
    return tuple(g.values())

def cart_two(A):
    a=gcd(*(x for x,y in A)); b=gcd(*(y for x,y in A))
    d=gcd(*(x*w-y*z for (x,y),(z,w) in combinations(A,2)))
    return not(a and b) or d==a*b

counts={}
forms3=Counter()
for q in (1,2,3):
    R=Counter()
    for I in combinations_with_replacement(range(len(stages)),q):
        p=0
        for i in I:p|=pins[i]
        rigid=[e for e,w in zip(obs,mask_w) if p&w==w]
        R[len(rigid)]+=1
        assert len(rigid)<q
        A=image_columns([stages[i] for i in I],rigid)
        if len(rigid)==2:assert cart_two(A)
        if q==3:
            ds=[gcd(*(v[j] for v in A)) for j in range(len(rigid))]
            forms3[tuple(sorted(d for d in ds if d!=1))]+=1
    counts[q]=dict(R)
assert counts[1]=={0:85}
assert counts[2]=={0:3535,1:120}
assert counts[3]=={0:95531,1:10128,2:336}
assert forms3=={():97739,(0,):7968,(0,0):24,(2,):168,(0,2):96}

# Named three-stage failure after recording all origin sums and singleton sums.
probe=D['probe']
B=shape(*probe(0,1,1,1,3))
G=shape(*probe(0,1,0,-1,3))
M=frozenset((frozenset((0,2)),frozenset((1,3))))
Z=shape(M,(0,2),3,(1,-1))
assert not image_columns((B,G,Z),(obs[0],))
k=[0]*(n+1)
k[idx[0,(2,0)]]=1
k[idx[0,(2,1)]]=-1
v=[0]*(n+1)
v[idx[0,S]]=v[idx[0,(1,1)]]=-1
vm=[a-b for a,b in zip(v,k)]
assert all(k[a]+k[b]==0 for a,b in origin_idx) and all(k[idx[s,S]]==0 for s in ids)
assert all(v[a]==v[b] for a,b in (*B,*G)) and all(vm[a]==vm[b] for a,b in Z)
assert [sum(v[i] for i in E) for E in obs]==[-1,0,0,0,0,0]
assert [len(obs),len(origin_idx),len(coords)]==[6,12,28]
print(f'85 genuine upper signatures; rigid multiplicities {counts}; all true images Cartesian through arity 3.')
print(f'Triple ideal shapes {forms3}; signed three-stage counterexample and ranks 6/12/28 verified.')
