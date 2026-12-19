"""Actual middle-grade shared-record restriction controls."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from pathlib import Path
from runpy import run_path
D=run_path(str(Path(__file__).with_name('check_multi_grade_selective_window.py')))
ids,tags,reps,expected,probe,S=(D[k] for k in ('ids','tags','reps','expected','probe','S'))
d0={s:next(d for d in tags if d[0]==s) for s in ids}
coords=[(s,t) for s in ids for t in (S,*[(i,b) for i in ids if i!=s for b in (0,1)])]
idx={z:i for i,z in enumerate(coords)}
n=len(coords)
E6=list(combinations(ids,2))
obs=[tuple(idx[u,(v,b)] for u,v in ((s,i),(i,s)) for b in (0,1)) for s,i in E6]
side_idx={j for j,(s,t) in enumerate(coords) if t!=S}
masks=[sum(1<<j for j in w) for w in obs]

def shape(M,E,c,eps,region):
    rows=[]
    for s in ids:
        x,Z,L=expected(d0[s],M,E,c,eps,region)
        i=idx[s,S]
        if not x: rows.append((i,n))
        rows.extend((idx[s,t],n) for t in Z)
        if L is not None: rows.append((idx[s,L],i))
    return tuple(sorted(rows))

def columns(forms,words):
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

summary={}
for region in ('middle0','middle1','middle2'):
    stages=sorted({shape(M,E,c,eps,region) for M in reps for E in combinations(ids,2)
                   for c in set(ids)-set(E) for eps in product((-1,1),repeat=2)})
    pins=[sum(1<<i for i in {x for x,y in F}&side_idx) for F in stages]
    for q in (2,3) if region!='middle0' else (2,3,4):
        counts=Counter()
        for I in combinations_with_replacement(range(len(stages)),q):
            p=0
            for i in I:p|=pins[i]
            rigid=[w for w,m in zip(obs,masks) if p&m==m]
            assert len(rigid)<=1
            g=gcd(*(v[0] for v in columns([stages[i] for i in I],rigid))) if rigid else 1
            counts[g]+=1
        summary[region,q]=dict(counts)
    print(region,len(stages),'middle signatures',{q:v for (r,q),v in summary.items() if r==region})
assert summary['middle0',2]=={1:1225}
assert summary['middle1',2]=={1:1891}
assert summary['middle2',2]=={1:2701}
assert summary['middle0',3]=={1:20825}
assert summary['middle1',3]=={1:39699,2:12}
assert summary['middle2',3]=={1:67501,2:24}
assert summary['middle0',4]=={1:270701,2:18,0:6}

assert {tuple((x[i]+x[j])%2 for i,j in E6) for x in product(range(2),repeat=4)}=={
    (a,b,c,a^b,a^c,b^c) for a,b,c in product(range(2),repeat=3)}

def internal(s,t,c):
    M=next(M for M in reps if frozenset((s,t)) in M)
    E=tuple(sorted((s,t)))
    return M,E,c,tuple(1 if j==s else -1 for j in E)
both=(internal(0,1,3),internal(1,0,3),internal(0,2,3),internal(2,0,3))
G=[columns([shape(*F,r) for F in both],obs[:2]) for r in ('middle1','middle2')]
assert [1,0] in G[0] and [0,1] in G[0]
assert G[1]==([1,1],)

s,r=0,1
M=next(M for M in reps if frozenset((s,r)) in M)
I=M,(s,r),2,(1,-1)
FH=probe(s,r,0,1); FL=probe(s,r,1,1)
GH=probe(s,r,0,-1); AH=probe(r,s,0,-1); AL=probe(r,s,1,-1)
rows={d:[S]+[(i,b) for i in ids if i!=d[0] for b in (0,1)] for d in tags}
def zero():return {d:dict.fromkeys(rows[d],0) for d in tags}
def sub(v,k,m):return {d:{z:(v[d][z]-k[d][z])%m for z in rows[d]} for d in tags}
def word(v):
    return sum(v[d][r,b] for d in tags if d[0]==s for b in (0,1))+sum(
               v[d][s,b] for d in tags if d[0]==r for b in (0,1))
def inside(v,F,region,m):
    for d in tags:
        x,Z,L=expected(d,*F,region)
        if (not x and v[d][S]%m) or any(v[d][t]%m for t in Z):return False
        if L is not None and (v[d][L]-v[d][S])%m:return False
    return True
q=0
for mod in (2,3,4,6,9):
    for region in ('middle1','middle2'):
        a0=d0[s]; b0=d0[r]
        k=zero(); k[a0][r,1]=1; k[b0][s,0]=-1
        assert word(k)==0
        v=zero(); v[a0][r,1]=1
        assert inside(v,I,region,mod) and inside(v,AH,region,mod)
        assert inside(sub(v,k,mod),FL,region,mod) and word(v)==1
        v=zero(); v[b0][s,0]=-1
        assert inside(v,I,region,mod) and inside(v,FL,region,mod)
        assert inside(sub(v,k,mod),AH,region,mod) and word(v)==-1
        k=zero(); k[a0][S]=1
        v=zero(); v[a0][S]=v[a0][r,1]=1
        assert all(inside(v,J,region,mod) for J in (GH,FL,AH))
        assert inside(sub(v,k,mod),I,region,mod) and word(v)==1
        q+=3
    k=zero(); k[d0[s]][S]=1
    v=zero(); v[d0[s]][S]=v[d0[s]][r,1]=1
    assert all(inside(v,J,'middle0',mod) for J in (GH,FL,AH,AL))
    assert inside(sub(v,k,mod),FH,'middle0',mod)
    q+=1
print(f'{q} exact displaced-port/source fixtures, first outside-anchor coupling and K4 parity rank three checked.')
