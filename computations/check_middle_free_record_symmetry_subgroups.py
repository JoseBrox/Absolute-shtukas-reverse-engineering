#!/usr/bin/env python3
"""Actual marked S3 lifts and disjoint-swap obstruction controls for CP408."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
from runpy import run_path
D=run_path(str(Path(__file__).with_name('check_multi_grade_selective_window.py')))
I,tags,match,S=(D[k] for k in ('ids','tags','reps','S'))
absolute,read,expected,probe=(D[k] for k in ('absolute','read','expected','probe'))
R={'middle1':D['c2'],'middle2':D['right']}
E=tuple(combinations(I,2))
P=tuple(permutations(I))
X=tuple((s,S) for s in I)
T=tuple((s,(t,b)) for s,t,b in product(I,I,(0,1)) if s!=t)
B=X+T
raw=tuple((d,t) for d in tags for t in (S,*[(i,b) for i in I if i!=d[0] for b in (0,1)]))

def cs(p,t):return t if t is None or t==S else (p[t[0]],t[1])
def cd(p,d):return tuple(p[s] for s in d)
def cr(p,z):return cd(p,z[0]),cs(p,z[1])
def ca(p,z):return p[z[0]],cs(p,z[1])
def mm(p,F):
    M,K,i,eps=F
    d={p[s]:v for s,v in zip(K,eps)}
    H=tuple(sorted(d))
    return frozenset(frozenset(p[s] for s in e) for e in M),H,p[i],tuple(d[s] for s in H)

def add(v,z,h):
    v[z]=v.get(z,0)+h
    if not v[z]:del v[z]
def accumulate(v,w):
    for z,b in w.items():add(v,z,b)
def act(p,v,conv):return {conv(p,z):b for z,b in v.items()}
def co(z):
    d,t=z; s=d[0]
    if t!=S:return {(s,t):1}
    return {(s,S):1,**{(s,(i,1)):-1 for i in I if i!=s}}
def phi(r,z):
    d,t=z; s=d[0]
    v=co(z)
    if s!=r or t!=S:return v
    del v[r,S]
    for i in I:
        if i!=r:add(v,(i,S),-1)
    for i,j in E:
        if d.index(j)<d.index(i):i,j=j,i
        add(v,(i,(j,0)),2)
    return v
def y(v,e):return sum(v.get(z,0) for z in [(s,S) for s in e]+[(s,(t,b)) for s,t in (e,e[::-1]) for b in (0,1)])

F=(next(M for M in match if frozenset((0,1)) in M),(0,1),2,(1,-1))
seeds=F,probe(0,1,1,1),probe(1,0,0,-1)
m=n=0
for r in I:
    G=[p for p in P if p[r]==r]
    assert len(G)==6
    for z in raw:
        v=phi(r,z); c=co(z)
        assert (r,S) not in v and all(y(v,e)==y(c,e) for e in E)
        assert all((v.get(w,0)-c.get(w,0))%2==0 for w in T)
        for p in G:
            assert act(p,v,ca)==phi(r,cr(p,z))
            n+=1
    for p,F0,d in product(G,seeds,tags):
        F1=mm(p,F0); d1=cd(p,d)
        v,l=absolute(d,*F0); w,l1=absolute(d1,*F1)
        assert w=={cs(p,t):b for t,b in v.items()} and l1==cs(p,l)
        for reg,clock in R.items():
            x,K,t=read(v,l,clock,True)
            assert (x,K,t)==expected(d,*F0,reg)
            assert read(w,l1,clock,True)==(x,frozenset(cs(p,j) for j in K),cs(p,t))
            m+=1
    a,b,c=[s for s in I if s!=r]
    d0,d1=(r,a,b,c),(r,b,a,c)
    assert co((d0,S))==co((d1,S))
    assert phi(r,(d0,S))!=phi(r,(d1,S))
    for w in B:
        s,t=w
        if w==(r,S):continue
        d=next(d for d in tags if d[0]==s)
        v=phi(r,(d,t))
        if t==S:
            for i in I:
                if i!=s:accumulate(v,phi(r,(d,(i,1))))
        assert v=={w:1}

def mul(a,b):return tuple(a[b[s]] for s in I)
def subgens(S):
    U=set(S)
    while True:
        V=U|{mul(a,b) for a,b in product(U,repeat=2)}
        if V==U:return frozenset(U)
        U=V
sub={frozenset((I,))}; queue=list(sub)
while queue:
    G=queue.pop()
    for p in P:
        if p in G:continue
        H=subgens(set(G)|{p})
        if H not in sub:sub.add(H);queue.append(H)
assert len(sub)==30
ds={p for p in P if p!=I and all(p[s]!=s for s in I) and mul(p,p)==I}
assert len(ds)==3
for G in sub:
    small=len(G)%4!=0
    assert small==(any(all(p[s]==s for p in G) for s in I) or (len(G)==2 and len(G&ds)==1))
    if not small:assert any(H<=G and len(H)==4 for H in sub)
assert Counter(len(G) for G in sub if len(G)%4)=={1:1,2:9,3:4,6:4}

unit={z:1<<i for i,z in enumerate(B)}
eta=sum(unit[z] for z in X)
def norm(x):return x^eta if x&1 else x
def perm(p,x):return sum(unit[ca(p,z)] for z in B if x&unit[z])
def val(x,e):return y({z:1 for z in B if x&unit[z]},e)%2
for g in ds:
    a,b=0,g[0]; c,d=[s for s in I if s not in (a,b)]
    a0=tuple(b if s==a else a if s==b else s for s in I)
    e,f=tuple(sorted((a,b))),tuple(sorted((c,d)))
    w=unit[a,S]^unit[c,S]
    assert norm(perm(g,w)^w)==0
    assert norm(perm(a0,w)^w)==norm(perm(g,unit[a,S])^unit[a,S])
    assert (val(unit[a,S],e),val(unit[a,S],f))==(1,0)
    piv={}; ker=[]
    for z in B[1:]:
        q=unit[z]; r=norm(perm(g,q)^q)
        while r and r.bit_length() in piv:
            s,t=piv[r.bit_length()];r^=s;q^=t
        if r:piv[r.bit_length()]=r,q
        else:ker.append(q)
    assert len(piv)==13 and len(ker)==14
    assert {(val(q,e),val(q,f)) for q in ker}=={(0,0),(1,1)}

assert (n,m)==(4032,3456)
print(f'{n} S3 equivariant raw basis cases, {m} actual carried wall profiles, onto and nonfactor controls, and all 30 physical subgroups checked.')
