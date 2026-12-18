#!/usr/bin/env python3
"""Intrinsic finite-depth enlargement of restricted additive-fold images."""
from collections import Counter
from pathlib import Path
import runpy
b=runpy.run_path(Path(__file__).with_name("check_local_walsh_fold_restriction_composition.py"))
S,ZZ,P,W,decomp,inv=[b[k] for k in ("S","ZZ","P","weights","smith_normal_decomp","inv")]
freq=Counter();examples={};visible=Counter()
for X in P:
    for Y in P:
        M=S.Matrix([[len(set(x)&set(y)) for x in X] for y in Y]);n=M.rows;t=M.cols
        for mask in range(1,2**n-1):
            J=[j for j in range(n) if mask>>j&1];K=[j for j in range(n) if not mask>>j&1]
            A,B=M[J,:], M[K,:]
            D,U,V=decomp(B,domain=ZZ);d=[abs(x) for x in D.diagonal() if x];r=len(d)
            bad=[i for i in d if i>1]
            if not bad:continue
            assert len(bad)==1 and bad[0] in (2,3) # at most three count entries outside
            L=A*V[:,r:]
            Q,Left,_=decomp(L,domain=ZZ);di=[abs(x) for x in Q.diagonal() if x] if min(Q.shape)>0 else [];di += [0]*(len(J)-len(di))
            assert all(i in (0,1,2) for i in di)
            g=(Left*A*V)[:,:r]
            for j,pp in enumerate(d):
                if pp==1:continue
                h=0
                for N in (1,2,3):
                    eq=all((pp**(N-1)*g[i,j])%S.igcd(ii,pp**N)==0 for i,ii in enumerate(di))
                    if not eq:
                        h+=1;freq[(pp,N)]+=W[X];examples.setdefault(pp,(X,Y,J,M))
                assert h in (0,3)
                visible[(pp,bool(h),all(k==1 for k in inv(M)))]+=W[X]
assert freq=={(pp,N): count for pp,count in [(2,324),(3,152)] for N in (1,2,3)}
assert visible=={(2,False,False):324,(2,True,True):324,(3,True,True):152,(3,False,False):16}
print("visible order-p finite depth corrections:",freq)
print("classification by outside bad prime, visibility, full pushed-image primitivity:",visible)
for k,z in examples.items():print("witness",k,z)
