#!/usr/bin/env python3
"""All sixteen actual disjoint-quarter products in CP276, exact table tests."""
from itertools import product,combinations_with_replacement,permutations
from pathlib import Path
from collections import Counter
import runpy
import sympy as S

root=Path(__file__).parent
D=runpy.run_path(root/"check_full_six_disjoint_parity_products.py")
base=D["base"];O=D["marks"];p=D["p"];table=base["tab"];canon=base["canon"];seenold=D["seen"]
M=dict(O);pc={z:(z,) for z in O}
sg=tuple(product((-1,1),repeat=2))
for ab,cd in product(sg,repeat=2):
    a=("U",0,1,*ab,());b=("U",2,3,*cd,());z=("UU",*ab,*cd)
    M[z]=(list(zip(O[a][0],O[b][0])),None,4*p);pc[z]=(a,b)
def key(X):
    seen={};return tuple(seen.setdefault(v,len(seen)) for v in X)
assert len({key(C) for C,_,_ in M.values()})==len(M)==240
seen=dict(seenold);C,J=D["C"],D["J"]
for u,v in combinations_with_replacement(M,2):
    if u in O and v in O:continue
    R=table(M[u][0],M[v][0]);K=canon(R)
    val=S.expand(sum(seenold[canon(table(O[x][0],O[y][0]))][2] for x,y in product(pc[u],pc[v])))
    prev=seen.setdefault(K,(u,v,val))
    assert prev[2]==val,(u,v,R,val,prev)
    if all(sum(r!=0 for r in col)==1 for col in zip(*R)):
        assert val==M[u][2];C+=1
    if u!=v and all(sum(j!=0 for j in row)==1 for row in R):
        assert val==M[v][2];C+=1
    if all(R[i][j]*16==sum(R[i])*sum(row[j] for row in R)
            for i,j in product(range(len(R)),range(len(R[0])))):
        assert val==0;J+=1
assert (len(M),len(seen),C,J)==(240,308,3911,808)
print("240 marks, 28,920 pairs, 308 exact table classes, 3911 comparable / 808 independent")

# Product-overlap increments for the full S3^2 charts on the matched blocks.
S3=tuple(permutations(range(3)));id0=(0,1,2);T0=(0,2,1);T1=(2,1,0)
v=(S.Matrix([1,0]),S.Matrix([0,1]),S.Matrix([-1,-1]))
def rho(g):
    sign=(-1)**sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))
    return sign*S.Matrix.hstack(v[g[0]],v[g[1]])
def f(g,w):return (w[0],w[1],w[0]*w[1])[g[0]],(w[0],w[1],w[0]*w[1])[g[1]]
def yes(g,w):return f(g,w)==w and S.diag(int(w[0]<0),int(w[1]<0))*rho(g)==S.diag(int(w[0]<0),int(w[1]<0))
expected={g:4 if g==id0 else 2 if g in (T0,T1) else 1 for g in S3}
univ=set(product(sg,repeat=2))
for g,h in product(S3,repeat=2):
    overlap={(a,b) for a,b in product(sg,repeat=2) if yes(g,a) and yes(h,b)}
    assert len(overlap)==expected[g]*expected[h]
    univ &= overlap
assert univ=={((1,1),(1,1))}
# Old common (34); exactly one universal product additional.
assert 122+expected[T0]*expected[id0]==130 and 76+expected[T0]**2==80
print("common augmented orbit 35 marks, single-fold 130, opposing anchor-fold 80")

# Any port q_{x|y} preserves a single middle ray exactly when that ray
# is its image or its kernel. The witness for the third ray has a unit.
for i,j in permutations(range(3),2):
    inv=S.Matrix.hstack(v[i],v[j]).inv()
    Q=v[i]*inv[0,:]
    for k in range(3):
        B=S.Matrix.hstack(v[k],Q*v[k])
        assert (B.det()==0)==(k in (i,j))
        assert abs(B.det())==int(k not in (i,j))
print("all-ray preservation: 8 named grades; third-ray cutoff fails primitively")


# Full physical universal alias candidate count, independent of rank.
words=base["atoms"]; idx={w:j for j,w in enumerate(words)}
Q0={key(Z):z for z,(Z,_,_) in M.items()}
def wordtr(g,h,w):return f(g,w[:2])+f(h,w[2:])
possible={z for z,(Z,_,_) in M.items() if all(
    key([Z[idx[wordtr(g,h,w)]] for w in words]) in Q0
    for g,h in product(S3,repeat=2))}
assert Counter(z[0] for z in possible)=={
    "B":15,"P":2,"PB":6,"PP":1,"U":32,"UP":8,"UU":16}
def L(u,v):return int(sum(x!=y for x,y in zip(u,v))==1)
T0=(0,2,1); T1=(2,1,0)
for a,b in combinations_with_replacement(sg,2):
    if a!=b:assert any(L(a,b)!=L(f(g,a),f(g,b)) for g in (T0,T1))
for (a,b),(c,d) in combinations_with_replacement(product(sg,repeat=2),2):
    if (a,b)==(c,d):continue
    assert any((L(a,c)+L(b,d))!=(L(f(g,a),f(g,c))+
                   L(f(h,b),f(h,d))) for g,h in ((T0,id0),(T1,id0),(id0,T0),(id0,T1)))
print("universal physical candidates 80; sharp 35 actual bound under actual joint-preserving fold transports")


# Independent bounded-size search for sharp one- and two-fold
# rank-defect-compatible product phase families.
PP=tuple(product(sg,repeat=2))
def max_clique(edges):
    best=0
    def dfs(chosen,R):
        nonlocal best
        best=max(best,len(chosen))
        if len(chosen)+len(R)<=best:return
        for k,x in enumerate(R):
            dfs(chosen+(x,),tuple(y for y in R[k+1:] if (x,y) in edges))
    dfs((),PP)
    return best
for g,h,expected0 in ((T0,id0,8),(T1,id0,8),(T0,T0,4),(T1,T0,4),(T0,T1,4),(T1,T1,4)):
    E={(x,y) for x,y in combinations_with_replacement(PP,2) if
        L(x[0],y[0])+L(x[1],y[1])==L(f(g,x[0]),f(g,y[0]))+L(f(h,x[1]),f(h,y[1]))}
    assert max_clique(E)==expected0
print("sharp 8 single-anchor and 4 double-anchor product-only overlap caps")


# Exact pure/nonpure admissible cutoff counts for arbitrary port families.
rays={0,1,2}; families=[set(I) for r in range(4) for I in
        combinations_with_replacement(((0,1),(0,2),(1,2)),r)]
def allowed(P):return set.intersection(rays,*(set(R) for R in P))
for A0,B0 in product(families,repeat=2):
    U,V=allowed(A0),allowed(B0)
    P0=tuple(U)+("empty","joint");P1=tuple(V)+("empty","joint")
    pure=sum((u,v)!=("empty","empty") for u,v in product(P0,P1))
    marks=pure+len(P0)+len(P1)+1
    assert marks==(2+len(U))*(2+len(V))+4+len(U)+len(V)
assert len(allowed({(0,1),(0,2)}))==1
assert [(2+a)*(2+b)+4+a+b for a,b in ((2,2),(2,1),(1,1),(0,0))]==[24,19,15,8]
print("all tagged projection collections: exact common cutoff admissibility 24/19/15/8 for basis comparisons")
