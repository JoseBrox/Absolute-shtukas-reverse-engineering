#!/usr/bin/env python3
"""Exact binary partition and transverse-linear-factor catalogue for all-ray ports."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as Q

def normpart(P):
    d={};return tuple(d.setdefault(v,len(d)) for v in P)
parts=set(normpart(P) for P in product(range(4),repeat=4))
assert len(parts)==15
rays=lambda m:[(x&m).bit_count()%2 for x in range(4)]
def determines(P,m):
    q=rays(m)
    return all(P[i]!=P[j] or q[i]==q[j] for i,j in product(range(4),repeat=2))
classes=Counter(tuple(sorted(Counter(P).values())) for P in parts)
assert classes=={(4,):1,(1,3):4,(2,2):3,(1,1,2):6,(1,1,1,1):1}
for P in parts:
    typ=tuple(sorted(Counter(P).values()))
    n=sum(determines(P,m) for m in (1,2,3))
    assert n=={(4,):0,(1,3):0,(2,2):1,(1,1,2):1,(1,1,1,1):3}[typ]
    # A balanced ray independent of a partition cuts each output exactly in half.
    for m in (1,2,3):
        if all(sum(P[x]==o and rays(m)[x]==1 for x in range(4))*2==sum(p==o for p in P)
               for o in set(P)):
            assert typ in ((4,),(2,2))
print("Bell-15 catalogue: every proper split/balanced partition determines a pure ray")

# Complete subspace catalogue of binary linear word observations.
F=frozenset((0,));Ls={F}
for _ in range(4):
    Ls|={L|frozenset(x^v for x in L) for L in Ls for v in range(16)}
assert Counter(len(L) for L in Ls)=={1:1,2:15,4:35,8:15,16:1}
A=frozenset(range(4));B=frozenset((0,4,8,12))
allowed=[]
for L in Ls:
    d=len(L).bit_length()-1
    a=len(L&A).bit_length()-1;b=len(L&B).bit_length()-1
    if a in (0,2) and b in (0,2) and d==a+b:allowed.append(L)
assert set(allowed)=={F,A,B,frozenset(range(16))}
print("67 binary linear observations; exactly four potentially all-port-stable")

V=tuple(range(16))
def binary(m,x):return (m&x).bit_count()%2
def dirs(L):
    Q0={0};out=[]
    for l in sorted(L):
        if l not in Q0:
            out.append(l);Q0|={x^l for x in Q0}
    return tuple(out)
def obs(L):return [tuple(binary(l,x) for l in dirs(L)) for x in V]
def table(a,b):
    return tuple(tuple(sum(x==u and y==v for x,y in zip(a,b)) for v in sorted(set(b))) for u in sorted(set(a)))
def canon(R):
    def one(X):
        return min(tuple(sorted(tuple(row[j] for j in q) for row in X)) for q in permutations(range(len(X[0]))))
    return min(one(R),one(tuple(zip(*R))))
JL=obs(A);JR=obs(B); old_partial=[(binary(1,w),binary(4,w)) for w in V]
t0,t1,t2=(canon(table(T,JR)) for T in (JR,old_partial,JL))
seen=Counter()
for L in Ls:
    if L&A!=F or L==F:continue
    d=len(L).bit_length()-1
    assert d in (1,2)
    LR=obs(L)
    if d==1:
        m=dirs(L)[0]; Bpart=m&12
        assert Bpart!=0
        for Q0 in parts:
            X=[(Q0[w&3],u[0]) for w,u in zip(V,LR)]
            assert canon(table(X,JL))==canon(table([(Q0[w&3],binary(4,w)) for w in V],JL))
            for r in B-{0,Bpart}:
                R=table(X,[binary(r,w) for w in V])
                assert all(16*R[i][j]==sum(R[i])*sum(u[j] for u in R) for i,j in product(range(len(R)),range(2)))
    else:
        k=2-(len(L&B).bit_length()-1)
        seen[k]+=1
        assert canon(table(LR,JR))==(t0,t1,t2)[k]
        for Q0 in parts:
            X=[(Q0[w&3],u) for w,u in zip(V,LR)]
            assert table(X,JL)==table([(Q0[w&3],u) for w,u in zip(V,JR)],JL)
assert seen=={0:1,1:9,2:6}
print("all 16 transverse rank-two shifts and all 12 transverse one-bit forms checked")
