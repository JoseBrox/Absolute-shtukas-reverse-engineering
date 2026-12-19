"""Actual CP283 active descriptors, mixed lift and shared physical cut."""
from itertools import permutations, combinations
from pathlib import Path
from runpy import run_path
import sympy as sp

B=run_path(str(Path(__file__).with_name('check_full_six_disjoint_folded_rechart.py')))
L,D8=B['ledger'],B['D8']
wm,km=B['wmap'],B['kmap']
group,mate,inc=B['group'],B['mate'],B['inc']
ids=tuple(range(4))
tags=tuple(permutations(ids))
edges=tuple(combinations(ids,2))
z=(1,1,1)
M0=frozenset((frozenset((0,1)),frozenset((2,3))))

def mat(d):
    s,m,j,k=d
    return frozenset((frozenset((s,m)),frozenset((j,k))))
def mw(M,p):
    return frozenset(frozenset(p[i] for i in e) for e in M)
def w(*plus):
    return tuple(1 if i in plus else -1 for i in ids)
def src(m,outs,o):
    return (w(mate[m]),('src',group[m],-1,outs,0,z),o)
def tgt(m,outs,o,side):
    return (w(m,mate[m]),('tgt',m,-1,outs,0,z,side),o)
def co(E,m,o):
    return (w(*E),('co',m,-1),o)
def act(row,p):
    word,key,o=row
    return wm(word,p),km(key,p),o
def exists(row):
    word,key,o=row
    return key in L[word] and o<L[word][key][0]
def packed(d):
    s,m,j,k=d
    u=mate[s]
    if m==u:
        return [src(m,(j,k),0),tgt(m,(j,k),0,-1),tgt(m,(j,k),0,1)]
    return [src(u,(m,mate[m]),1+(j!=u))]+[co((s,m),m,2*(j!=mate[m])+b) for b in (0,1)]
def supp(d,b):
    s,m,j,k=d
    u=mate[s]
    return co((s,u),u,2*(j!=u)+b)
def own_old(d,b):
    s,m,j,k=d
    u=mate[s]
    return tgt(u,(m,mate[m]),1+(j!=u),1 if b else -1)
Mats={mat(d) for d in tags}
reps={M:next(p for p in tags if mw(M0,p)==M) for M in Mats}
def ip(p):
    return tuple(p.index(i) for i in ids)
def native(d,a):
    p=reps[mat(d)]
    s,m,j,k=tuple(ip(p)[v] for v in d)
    t=src(m,(j,k),0) if a==0 else tgt(m,(j,k),0,1 if a==2 else -1)
    assert exists(t)
    if a:
        assert L[t[0]][t[1]][1][inc.index((m,s))]==(2 if a==1 else -2)
    return act(t,p)

assert len({r for d in tags for r in packed(d)})==72
for d in tags:
    for a,r in enumerate(packed(d)):
        assert exists(r) and r[0]==native(d,a)[0]
    for p in D8:
        dd=tuple(p[v] for v in d)
        assert [act(r,p) for r in packed(d)]==packed(dd)
        if mat(d)!=M0:
            for b in (0,1):
                assert act(supp(d,b),p)==supp(dd,b) and act(own_old(d,b),p)==own_old(dd,b)
for M in Mats:
    D=[d for d in tags if mat(d)==M]
    f=[(native(d,a),packed(d)[a]) for d in D for a in range(3)]
    if M!=M0:
        f += [(supp(d,b),own_old(d,b)) for d in D for b in (0,1)]
    assert len({x for x,y in f})==len({y for x,y in f})==len(f)
    assert all(x[0]==y[0] and exists(act(x,ip(reps[M]))) and exists(y) for x,y in f)
qH=B['s']*B['aH']+B['t']*B['bH']
assert 2*B['aL']-8*qH>0
E=[sp.eye(5).col(i) for i in range(5)]
U=sp.Matrix.hstack(E[1],E[0]+E[1]+E[2],E[3],E[0]+E[3]+E[4])
assert U[1:,:].det()==1
assert U*sp.Matrix([[1,0,-1],[0,0,1],[0,1,1],[0,0,-1]])==sp.Matrix.hstack(E[1],E[3],E[2]-E[4])
for d in tags:
    if mat(d)==M0:
        continue
    s,m,j,k=d
    u=mate[s]
    J=lambda row:row[0][m]+row[0][u]
    assert J(packed(d)[0])==-2 and all(J(x)==0 for x in packed(d)[1:]+[own_old(d,0),own_old(d,1)])

def edge(i,j):
    return tuple(sorted((i,j)))
def bindex(i,j):
    return 4+edges.index(edge(i,j))
E=sp.eye(10)
columns=[E[:,j]+E[:,bindex(i,j)] for j,i,k,l in tags]
A=sp.Matrix.hstack(*columns)
basis=[E[:,i]-E[:,3] for i in range(3)]+[E[:,3]+E[:,i] for i in range(4,10)]
assert A.rank()==9
for h in basis:
    s=sp.Matrix([h[j]-h[i]+2*h[bindex(i,j)]+h[bindex(i,k)]-h[bindex(j,k)]
                 for j,i,k,l in tags])
    assert A*s==8*h
print("Physical 72-row packing, fixed Q/joint defect and rank-nine scale-eight receiver verified.")

from itertools import product
arcs={((j,),edge(i,j)) for j,i,k,l in tags}
count=[0,0,0]
for lit in product((-1,0,1),repeat=4):
    visible={S for S in tuple((i,) for i in ids)+edges
             if all(t<0 or int(j in S)==t for j,t in enumerate(lit))}
    components=[{S} for S in visible]
    for v,w0 in arcs:
        if v in visible and w0 in visible:
            X=next(c for c in components if v in c)
            Y=next(c for c in components if w0 in c)
            if X is not Y:
                components.remove(Y)
                X.update(Y)
    seed={v if v in visible else w0 for v,w0 in arcs
          if (v in visible)!=(w0 in visible)}
    defects=sum(bool(c&seed) for c in components)
    if not visible:
        count[1]+=1
    elif any(t>=0 for t in lit):
        assert defects==1
        count[0]+=1
    else:
        assert defects==0
        count[2]+=1
assert count==[70,10,1]
for n in (2,4,8,16,24,3,9,5,6):
    poss={(4*(p-q))%n for p,q,c,d in product(range(n),repeat=4)
          if (c+d-4*q)%n==0 and 2*(p+d-q-c)%n==0}
    assert poss=={8*x%n for x in range(n)}
print("81 literal support prescriptions and finite equivariance scales checked.")
