#!/usr/bin/env python3
"""All six local Walsh submodules: exact old singleton grades and graphic pivots."""
from itertools import combinations, permutations
from collections import Counter
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

Id=S.eye(4);V=tuple(range(4));E=tuple(combinations(V,2))
p,q,b=S.symbols("p q b",positive=True)
U=S.Matrix.hstack(*[Id[:,0]+Id[:,j] for j in (1,2,3)])
H=S.Matrix.hstack(Id[:,0]*0,(3*b/2)*U*(S.eye(3)-S.ones(3)/6))
n={e:Id[e[0],:]-Id[e[1],:] for e in E}
phase=S.Symbol("f")
for edge in E:
    xx=[]
    for slot in V:
        bits=sum(1-2*(slot==i) for i in edge)
        act=2*b if slot==0 and 0 in edge else 0
        xx.append(S.expand((p+4*q)*bits+act+sum(H[i,slot] for i in edge)))
    i,j=edge
    assert S.expand(xx[i]-xx[j])==0
    assert xx[i]==(2*b if 0 in edge else b)
    for k in set(V)-set(edge):
        g=S.expand(xx[k]-xx[i])
        assert g in (2*p+8*q-b,2*p+8*q-3*b/2)
print("All six real mixed-slot singleton grade matches; worst strict pure-side gap 2p+8q-3b/2")
# Unit difference normal forms, submodule restrictions, and forest adapted bases.
common_ranks=Counter();four_cases=0;fr=0
for ee in range(1<<len(E)):
    edges=tuple(e for j,e in enumerate(E) if ee>>j&1)
    A=S.Matrix.vstack(*[n[e] for e in edges]) if edges else S.zeros(0,4)
    rr=A.rank();common_ranks[rr]+=1
    # Greedy spanning forest, using a graph construction independent of the ranks.
    comps=[{j} for j in V]; forest=[]
    for a,c in edges:
        i=next(k for k,g in enumerate(comps) if a in g)
        j=next(k for k,g in enumerate(comps) if c in g)
        if i==j:continue
        forest.append((a,c))
        comps[i]|=comps[j];comps.pop(j)
    assert rr==len(forest)==4-len(comps)
    if tuple(forest)==edges:
        B=S.Matrix.vstack(*[n[e] for e in edges],*[Id[min(g),:] for g in comps])
        assert abs(B.det())==1
        fr+=1
    for ss in range(1<<len(V)):
        vis=tuple(v for v in V if ss>>v&1)
        R=A[:,list(vis)]
        rf=smith_normal_form(R,domain=ZZ)
        widths=[rf[i,i] for i in range(min(rf.rows,rf.cols)) if rf[i,i]]
        assert all(abs(v)==1 for v in widths), (edges,vis,rf)
        free=[g for g in comps if g<=set(vis)]
        columns=S.Matrix([[int(v in g) for g in free] for v in vis]) if vis else S.zeros(0,len(free))
        assert R*columns==S.zeros(len(edges),len(free))
        assert len(widths)+len(free)==len(vis)
        if free:
            minor=S.Matrix([[int(v in G) for G in free] for v in map(min,free)])
            assert minor==S.eye(len(free))
        four_cases+=1
for pi in permutations(V):
    P=S.Matrix.hstack(*[Id[:,j] for j in pi])
    assert abs(P.det())==1
    for i,j in E:
        a,c=pi.index(i),pi.index(j)
        transported=Id[a,:]-Id[c,:]
        assert n[(i,j)]*P==transported
assert fr==38 and four_cases==1024 and common_ranks=={0:1,1:6,2:19,3:38}
print("64 edge sets, 38 forests, 1024 physical restrictions, 24 literal permutations: exact primitive graphic geometry")
