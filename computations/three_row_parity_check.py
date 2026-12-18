#!/usr/bin/env python3
"""Independent verifier for the 15^6 rank-three parity profile census.

Read the complete output of the compiled census on stdin. Independently compute
the number of orbits by Burnside's lemma, verify representatives and their
orbit sizes, and reconstruct all occupancy matrices with a different scalar basis
and generator choice. Use SymPy's exact domain-matrix Smith implementation.
"""
import sys
from collections import Counter
from itertools import combinations,permutations,product
from sympy import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_form

SITE=list(permutations(range(4)))
EDGE=list(combinations(range(4),2))
W=[tuple(s for s in range(16) if s.bit_count()==k) for k in range(5)]


def canon(word):
    labels={}
    return tuple(labels.setdefault(x,len(labels)) for x in word)


P=[p for p in product(range(4),repeat=4) if canon(p)==p]
assert len(P)==15
cact=[tuple(P.index(canon(p[g[j]] for j in range(4))) for p in P) for g in SITE]
sact=[tuple(EDGE.index(tuple(sorted((g[i],g[j])))) for i,j in EDGE) for g in SITE]


def burnside():
    hist=Counter()
    for g in sact:
        unseen=set(range(6));lens=[]
        while unseen:
            j=next(iter(unseen));n=0
            while j in unseen:
                n+=1;unseen.remove(j);j=g[j]
            lens.append(n)
        hist[tuple(sorted(lens))]+=1
    def fix(g,l):
        for _ in range(l): yield g
    total=0
    for g in cact:
        powers=[list(range(15))]
        for _ in range(6):powers.append([g[j] for j in powers[-1]])
        fixed=[sum(j==v for j,v in enumerate(vs)) for vs in powers]
        for lens,m in hist.items():
            local=m
            for l in lens:local*=fixed[l]
            total+=local
    assert total%576==0
    return total//576


def decode(n):
    p=[0]*6
    for j in reversed(range(6)):n,p[j]=divmod(n,15)
    assert n==0
    return tuple(p)


def encode(p):
    v=0
    for x in p:v=v*15+x
    return v


def occ_columns():
    # Omit row-coefficient label 3 instead of 0, and use a path in each
    # coefficient partition block instead of the census program's star.
    out={}
    for e,(i,j) in enumerate(EDGE):
        for h,p in enumerate(P):
            coeff=[]
            for u in range(4):
                b=[a for a in range(4) if p[a]==u]
                for a,z in zip(b,b[1:]):coeff.append([int(k==z)-int(k==a) for k in range(3)])
            for k in range(1,5):
                masks=W[k];data=[]
                for s in masks:
                    if s>>i&1 and s>>j&1:T={s}
                    elif not(s>>i&1) and s>>j&1:T={s,s^((1<<i)|(1<<j))}
                    else:continue
                    data.extend([[x*int(y in T) for y in masks for x in v] for v in coeff])
                out[e,h,k]=data
    return out


def smith_factors(p,out):
    ds=[]
    for k in range(1,5):
        rows=sum((out[e,h,k] for e,h in enumerate(p)),[])
        if not rows:continue
        M=DomainMatrix.from_list(rows,ZZ)
        S=smith_normal_form(M)
        ds.extend(abs(int(x)) for x in S.diagonal() if x)
    return ds


def main():
    out=occ_columns();seen=set();N=0;hist=Counter();mult=Counter()
    for line in sys.stdin:
        if line.startswith('#'):continue
        c,m,r,n2,n4,other=map(int,line.split())
        p=decode(c);assert c not in seen;seen.add(c);N+=m;profile=tuple(tuple(p[i] for i in g) for g in sact)
        orbit={encode(g[j] for j in q) for q in profile for g in cact}
        assert min(orbit)==c and len(orbit)==m
        ds=smith_factors(p,out);assert all(d in (1,2,4) for d in ds)
        assert (len(ds),ds.count(2),ds.count(4),0)==(r,n2,n4,other),(p,ds,line)
        hist[n2,n4]+=1;mult[n2,n4]+=m
        if len(seen)%4000==0:print('verified reps',len(seen),flush=True)
    assert len(seen)==burnside()==24090 and N==15**6
    print('Verified all',len(seen),'exact SNFs, coverage',N,'profiles',flush=True)
    for k in sorted(hist):print(k,hist[k],mult[k])


if __name__=='__main__':main()
