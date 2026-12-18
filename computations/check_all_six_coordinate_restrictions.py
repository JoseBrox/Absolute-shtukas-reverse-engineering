#!/usr/bin/env python3
"""Exact index ledger, restriction and site permutation checks for all-six atlas."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product

vertices=tuple(range(4)); words=tuple(product((-1,1),repeat=4))
E=tuple(combinations(vertices,2))
s,t=Q(192,10000),Q(42,10000)
n=240000; d=n//16; mu=s+t
ordinary=s*n/8; rich=t*n/8
co=8*mu*n/(3*16);solo=n*(Q(1,4)-Q(32,3)*mu)/16
assert ordinary==576 and rich==126 and co==936 and solo==6
assert ordinary%24==rich%18==co%2==solo%2==0
slots=8*(ordinary+rich)+4*co+12*solo
assert slots==9432<d==15000

P={}
for i in vertices:
    nbr=tuple(j for j in vertices if j!=i)
    P[i]=tuple((minor,typ,tuple(data))
         for minor in nbr
         for typ,choices in (
             ("ordinary",tuple(tuple(zip(nbr,z)) for z in product((-1,1),repeat=3))),
             ("rich",tuple(permutations(nbr))))
         for data in choices)
    assert sum(k[1]=="ordinary" for k in P[i])==24
    assert sum(k[1]=="rich" for k in P[i])==18

def palette(k,j,tau):
    minor,typ,data=k
    if typ=="ordinary":return int(dict(data)[j]==tau)
    return 2*data.index(j)+int(tau==1)

# Work over one full word's explicit indexed roster; multiplicity counts
# represent copy labels that maps fix, and each graph acts as before.
inc=tuple((i,j) for i in vertices for j in vertices if i!=j)
mean={w:[0]*12 for w in words};G=[[0]*12 for _ in range(12)]
def fill(w,x,m):
    for i in range(12):
        mean[w][i]+=x[i]*m
        if x[i]:
            for j in range(12):G[i][j]+=x[i]*x[j]*m
for w in words:
    for i in vertices:
        if w[i]==1:
            for minor,typ,data in P[i]:
                D0=tuple(2*(-1 if j==minor else 1) if h==i else 0 for h,j in inc)
                m=(ordinary//24 if typ=="ordinary" else rich//18)
                fill(w,D0,m);fill(w,tuple(-v for v in D0),m)
        C0=tuple(int(h==i) for h,j in inc)
        fill(w,C0,co//2);fill(w,tuple(-v for v in C0),co//2)
    for j in range(12):
        L=tuple(int(i==j) for i in range(12))
        fill(w,L,solo//2);fill(w,tuple(-v for v in L),solo//2)
assert all(not any(L) for L in mean.values())
assert all(G[i][j]==Q(n,4)*(i==j) for i,j in product(range(12),repeat=2))

def rekey(k,perm):
    minor,typ,data=k
    if typ=="ordinary":outs=tuple(sorted((perm[j],z) for j,z in data))
    else:outs=tuple(perm[j] for j in data)
    return perm[minor],typ,outs
perms=tuple(permutations(vertices))
for perm in perms:
    for i in vertices:
        for k in P[i]:
            kp=rekey(k,perm)
            assert kp in P[perm[i]]
            for j,tau in product(vertices,(-1,1)):
                if j!=i:
                    assert palette(k,j,tau)==palette(kp,perm[j],tau)
                    minor=k[0];outminor=kp[0]
                    assert (j==minor)==(perm[j]==outminor)
for a,b in product(perms,repeat=2):
    c=tuple(b[a[i]] for i in vertices)
    for i in vertices:
        for k in P[i]:
            assert rekey(rekey(k,a),b)==rekey(k,c)

# Discarded bits are literally an inert register in every supported
# packet: changing them cannot break physical target, status, or grade.
def active_profile(w,S,i,k,loc):
    if i not in S:return ()
    minor,typ,data=k
    # loc=0 is source on minus; loc=1 is neutral there, not a graph target.
    r= ((2 if loc==1 else -2) if w[i]==1 else 0)
    eraw=("target" if w[i]==1 else ("source" if loc==0 else "zero"))
    return (w[i],typ,eraw,tuple((j,r*(-1 if j==minor else 1),palette(k,j,-1),palette(k,j,1))
            for j in S if j!=i))
sets=tuple(tuple(j for j in vertices if mask&(1<<j)) for mask in range(16))
def wordproj(w,S):return tuple(w[i] for i in S)
for S in sets:
    S0=set(S)
    for u,v in product(words,repeat=2):
        if wordproj(u,S)!=wordproj(v,S):continue
        for i in vertices:
            for k,loc in product(P[i],(0,1)):
                assert active_profile(u,S,i,k,loc)==active_profile(v,S,i,k,loc)
    for T in sets:
        if not set(T)<=S0:continue
        for w in words:
            assert wordproj(w,T)==tuple(wordproj(w,S)[S.index(i)] for i in T)
            # Field-free ordered sheet inversion; no averaging required.
            full=dict(zip(S,wordproj(w,S)))|dict(zip((i for i in vertices if i not in S0),(w[i] for i in vertices if i not in S0)))
            assert tuple(full[i] for i in vertices)==w
print("rank 240000 base, I_12/4 residuals; indexed S4 action and all nested ordered physical-coordinate restrictions checked")
