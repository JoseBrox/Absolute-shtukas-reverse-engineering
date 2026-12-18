#!/usr/bin/env python3
"""All additive folds/pullbacks of the K4 local graphic arrangement."""
from collections import Counter
from itertools import combinations
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

V=tuple(range(4));E=tuple(combinations(V,2));I=S.eye(4)
def partitions(xs):
    if not xs:yield ()
    else:
        j,*rest=xs
        for blocks in partitions(rest):
            yield ((j,),)+blocks
            for k in range(len(blocks)):
                yield ((j,)+blocks[k],)+blocks[:k]+blocks[k+1:]
parts=list(dict.fromkeys(tuple(sorted(tuple(sorted(c)) for c in p)) for p in partitions(V)))
assert len(parts)==15
def invariants(M):
    D=smith_normal_form(M,domain=ZZ)
    return tuple(abs(x) for x in D.diagonal() if x)
c1=Counter()
for C in parts:
    for Fs in parts:
        M=S.Matrix([[len(set(x)&set(y)) for x in C] for y in Fs])
        c1[invariants(M)]+=1
assert c1=={(1,1):104,(1,1,1):36,(1,2):36,(1,):28,(1,1,2):6,(2,):6,
            (1,3):4,(2,2):3,(1,1,1,1):1,(4,):1}
c2=Counter();desc=Counter()
for mask in range(64):
    edges=tuple(e for j,e in enumerate(E) if mask>>j&1)
    C=[{v} for v in V]
    for a,b in edges:
        X=next(x for x in C if a in x);Y=next(y for y in C if b in y)
        if X is not Y:X.update(Y); C.remove(Y)
    A=S.Matrix.vstack(*[I[a,:]-I[b,:] for a,b in edges]) if edges else S.zeros(0,4)
    for Fs in parts:
        fold=S.Matrix([[int(v in F) for v in V] for F in Fs])
        dup=fold.T
        Z=S.Matrix([[int(v in K) for K in C] for v in V])
        M=S.Matrix([[len(K&set(F)) for K in C] for F in Fs])
        assert A*Z==S.zeros(len(edges),len(C)) and fold*Z==M
        counts=fold*dup
        assert counts==S.diag(*map(len,Fs))
        c2[invariants(M)]+=1
        src={v:i for i,F in enumerate(Fs) for v in F}
        J=S.eye(len(Fs))
        contracted=S.Matrix.vstack(*[J[src[a],:]-J[src[b],:] for a,b in edges]) if edges else S.zeros(0,len(Fs))
        assert A*dup==contracted
        K=S.Matrix.hstack(*[I[:,v]-I[:,F[0]] for F in Fs for v in F[1:]]) if len(Fs)<4 else S.zeros(4,0)
        assert fold*K==S.zeros(len(Fs),4-len(Fs))
        assert abs(S.Matrix.hstack(*[I[:,F[0]] for F in Fs],K).det())==1
        test=A*K
        for mod in (0,2,3,4):
            observed=all((x==0 if mod==0 else x%mod==0) for x in test)
            allowed=lambda a,b: len(Fs[src[a]])==len(Fs[src[b]])==1 or (mod==2 and src[a]==src[b] and len(Fs[src[a]])==2)
            assert observed==all(allowed(a,b) for a,b in edges)
            desc[mod]+=observed
assert c2=={(1,):447,(1,1):224,(2,):117,(1,2):72,(4,):38,(1,1,1):36,
           (1,3):16,(1,1,2):6,(2,2):3,(1,1,1,1):1}
assert desc=={0:84,2:105,3:84,4:84}
print("225 component/fold pairs:",dict(sorted(c1.items())))
print("960 labelled graph/fold pairs:",dict(sorted(c2.items())))
print("actual descent counts characteristic zero, 2, 3 and 4:",dict(desc))
