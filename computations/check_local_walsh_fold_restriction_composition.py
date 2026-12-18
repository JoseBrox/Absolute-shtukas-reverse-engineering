#!/usr/bin/env python3
"""Exact K4 fold/restriction square, graphic-shape test and first 5-slot defects."""
from itertools import combinations
from collections import Counter
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form,smith_normal_decomp
from sympy.polys.domains import ZZ

V=tuple(range(4));E=tuple(combinations(V,2))
def parts(xs):
    if not xs:yield ()
    else:
        j,*a=xs
        for P in parts(a):
            yield ((j,),)+P
            for k in range(len(P)):yield ((j,)+P[k],)+P[:k]+P[k+1:]
P=list(dict.fromkeys(tuple(sorted(tuple(sorted(c)) for c in p)) for p in parts(V)))
def components(edges):
    cs=[{v} for v in V]
    for a,b in edges:
        X=next(x for x in cs if a in x); Y=next(y for y in cs if b in y)
        if X is not Y:X.update(Y);cs.remove(Y)
    return tuple(sorted(tuple(sorted(g)) for g in cs))
weights=Counter(components([e for j,e in enumerate(E) if zm>>j&1]) for zm in range(64))
def inv(M):
    D=smith_normal_form(M,domain=ZZ)
    return tuple(abs(x) for x in D.diagonal() if x)
def shape(M):
    diag=inv(M)
    prototypes=set(tuple(M.row(i)) for i in range(M.rows))
    return len(diag)==len(prototypes),all(x==1 for x in diag)
def defect(M,J):
    K=[j for j in range(M.rows) if j not in J]
    if not J or not K:return (0,())
    A,B=M[J,:], M[K,:]
    D,L,R=smith_normal_decomp(B,domain=ZZ);assert D==L*B*R and abs(R.det())==1
    rk=sum(x!=0 for x in D.diagonal()); ker=R[:,rk:]
    RHS=hermite_normal_form(A*ker)
    cols=[j for j in range(M.cols) if not any(B[:,j])]
    LHS=A[:,cols]
    if RHS.cols and cols:
        T=RHS.gauss_jordan_solve(LHS)[0]
        assert all(x.q==1 for x in T) and RHS*T==LHS
        sf=inv(T)
        return RHS.cols-len(sf),tuple(x for x in sf if x>1)
    return RHS.cols,()
cnt=Counter();c2=Counter();sh=Counter();sh2=Counter()
for cs in P:
    for F in P:
        M=S.Matrix([[len(set(x)&set(y)) for x in cs] for y in F]);n=len(F)
        z=shape(M);sh[z]+=1;sh2[z]+=weights[cs]
        for mask in range(2**n):
            J=[j for j in range(n) if mask>>j&1]
            z=defect(M,J);cnt[z]+=1;c2[z]+=weights[cs]
assert cnt=={(0,()):1290,(1,()):120}
assert c2=={(0,()):5788,(1,()):228}
assert sh=={(True,True):135,(True,False):56,(False,True):34}
assert sh2=={(True,True):268,(True,False):252,(False,True):440}
assert defect(S.Matrix([[1,0],[1,2]]),[0])==(1,())
assert defect(S.Matrix([[2,1,0],[0,1,1]]),[0])==(0,(2,))
assert shape(S.Matrix([[2,0],[0,1],[0,2]]))==(False,False)
assert shape(S.Matrix([[2],[1],[1]]))==(False,True)
A=S.diag(2,1,1);collapse=S.ones(1,3)
assert inv(A)==(1,1,2) and inv(collapse*A)==(1,)
assert inv(S.Matrix([3,1]))==(1,) and inv(S.ones(1,2)*S.Matrix([3,1]))==(4,)
print("K4 shape / saturation, 225 partition and 960 graph/fold cases:",sh,sh2)
print("K4 restriction defects, 1410 partition and 6016 graph/fold/subset cases:",cnt,c2)
print("Both minimal five-slot witnesses and disappearance/creation under composition verified.")
