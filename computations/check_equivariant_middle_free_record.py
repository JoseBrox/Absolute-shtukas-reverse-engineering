#!/usr/bin/env python3
"""Actual CP399/406 carrier controls and mod-two free-rank obstruction."""
from itertools import combinations, permutations
from pathlib import Path
from runpy import run_path
D=run_path(str(Path(__file__).with_name('check_multi_grade_selective_window.py')))
ids,tags,reps,S=(D[k] for k in ('ids','tags','reps','S'))
absolute,read,expected,probe=(D[k] for k in ('absolute','read','expected','probe'))
clocks={'middle1':D['c2'],'middle2':D['right'],'upper':D['top']}
perms=tuple(permutations(ids)); edges=tuple(combinations(ids,2))

def move_mark(p,F):
    M,E,k,signs=F
    sig={p[j]:a for j,a in zip(E,signs)}
    E1=tuple(sorted(sig))
    return frozenset(frozenset(p[j] for j in block) for block in M),E1,p[k],tuple(sig[j] for j in E1)

def move_slot(p,t):
    return t if t is None or t==S else (p[t[0]],t[1])

F=(next(M for M in reps if frozenset(edges[0]) in M),edges[0],2,(1,-1))
profiles=0
for F in (F,probe(0,1,1,1),probe(1,0,0,-1)):
    for p in perms:
        F1=move_mark(p,F)
        for tag in tags:
            tag1=tuple(p[j] for j in tag)
            v,low=absolute(tag,*F); w,low1=absolute(tag1,*F1)
            assert w=={move_slot(p,t):a for t,a in v.items()}
            assert low1==move_slot(p,low)
            for region,T in clocks.items():
                x,E,t=read(v,low,T,True)
                assert (x,E,t)==expected(tag,*F,region)
                assert (x,frozenset(move_slot(p,j) for j in E),
                        move_slot(p,t))==read(w,low1,T,True)
                assert (x,E,t)==expected(next(j for j in tags if j[0]==tag[0]),*F,region)
                profiles+=1

A=[(s,S) for s in ids]+[(s,(t,b)) for s in ids for t in ids if t!=s for b in (0,1)]
unit={u:1<<j for j,u in enumerate(A)}
def rank(vecs):
    piv={}
    for u in vecs:
        while u:
            i=u.bit_length()
            if i not in piv:
                piv[i]=u
                break
            u^=piv[i]
    return len(piv)

def carry(p,u):
    return p[u[0]],move_slot(p,u[1])

def incidence(u,edge):
    s,t=u
    return s in edge if t==S else s in edge and t[0] in edge

def ybit(x,edge):
    return sum(incidence(u,edge) for u in A if unit[u]&x)%2

def y(v,edge):
    return sum(a for u,a in v.items() if incidence(u,edge))

eta=sum(unit[s,S] for s in ids)
def quotient(x):
    return x^eta if x&1 else x

assert rank(quotient(unit[u]) for u in A)==27
assert [x for x in range(16) if all(ybit(x,e)==0 for e in edges)]==[0,eta]
dx={(s,S):1 for s in ids}
pivot={(s,(t,0)) for s,t in edges}
dx.update({u:-2 for u in pivot})
assert all(y(dx,e)==0 for e in edges)
for p in perms:
    for u in A:
        for e in edges:
            assert incidence(carry(p,u),tuple(sorted(p[s] for s in e)))==incidence(u,e)
double=[p for p in perms if all(p[s]!=s and p[p[s]]==s for s in ids)]
assert len(double)==3
for g in double:
    norms=[unit[u]^unit[carry(g,u)] for u in A]
    assert rank(norms)==rank(norms+[eta])==14
    assert rank(map(quotient,norms))==13
    a,b=0,g[0]
    c,d=(s for s in ids if s not in (a,b))
    assert g[c]==d
    edge=tuple(sorted((a,b)))
    v=unit[a,S]^unit[c,S]
    assert ybit(v,edge)==1
    assert (unit[a,S]^unit[b,S]^unit[c,S]^unit[d,S])==eta
    assert all(ybit(z,edge)==0 for z in norms)
    assert any(all(h[h[s]]==g[s] for s in ids) for h in perms)
    gline={(a,S):1,(b,S):-1,(c,S):1,(d,S):-1,(a,(c,0)):-2,(b,(d,0)):2}
    assert all(y(gline,e)==0 for e in edges)
    assert {carry(g,u):v for u,v in gline.items()}=={u:-v for u,v in gline.items()}
assert profiles==5184 and (27+3)%4 and 13%2
print(f'PASS: {profiles} carried absolute middle/upper profiles and all three double-transposition controls')
