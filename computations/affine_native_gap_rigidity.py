#!/usr/bin/env python3
"""Exact affine whole-word compression and constrained reversible-link checks."""
from fractions import Fraction
from itertools import product

W=list(product((0,1),repeat=4))

def orbits_of_word(w,n):
    i=0;out=[]
    for a in n:
        out.append(sum(w[i:i+a]));i+=a
    return tuple(out)

def bounded_offsets(ns,budget):
    if not ns:
        yield ()
        return
    n,*rest=ns
    for v in range(-(budget//n),budget//n+1):
        for tail in bounded_offsets(rest,budget-n*abs(v)):
            yield (v,)+tail

def check():
    count=0;sharp=0;ties=0
    for ns in ((4,),(3,1),(2,2),(2,1,1),(1,1,1,1)):
        S=list(set(orbits_of_word(w,ns) for w in W))
        diffs=list(set(tuple(x-y for x,y in zip(a,b)) for a,b in product(S,repeat=2)))
        for m in range(2,13):
            bounds=[max(Fraction(abs(v),n) for v,n in zip(d,ns)) for d in diffs]
            best=[0]*len(diffs)
            for u in bounded_offsets(ns,m-1):
                for i,(d,q) in enumerate(zip(diffs,bounds)):
                    v=sum(x*y for x,y in zip(d,u))
                    assert abs(v)*q.denominator<=(m-1)*q.numerator
                    best[i]=max(best[i],-v);count+=1
            for d,q,x in zip(diffs,bounds,best):
                if any(Fraction(abs(v),n)==q and (m-1)%n==0 for v,n in zip(d,ns)):
                    assert x==(m-1)*q; sharp+=1
    for m in range(2,80):
        for u in range(-((m-1)//4),(m-1)//4+1):
            for w,v in product(W,repeat=2):
                da=sum(w[:2])-sum(v[:2]);db=sum(w[2:])-sum(v[2:])
                g=db-da
                if g<=0:continue
                sh=u*(da-db)
                assert abs(sh)<=(m-1)*Fraction(g,4)
                assert m*g+sh>=Fraction(3*m*g,4)
                ties+=1
    return count,sharp,ties

if __name__=='__main__':
    print(check(),'exact affine admissibility, sharp extrema, and reversible-link gap checks')
