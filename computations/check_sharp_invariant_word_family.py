#!/usr/bin/env python3
"""Rational certificates of completeness for the restricted nonlinear family."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import comb
from collections import Counter
import runpy
ctx=runpy.run_path(Path(__file__).with_name("check_invariant_nonlinear_word_scores.py"))
old,todo,eq,reduce,ent=map(ctx.get,('old','todo','eq','reduce','entropy'))
# Proposed short integer multipliers of the actual independent table rows.
# The certificates are checked below; they do not depend on floating point.
d={
'011112341567189a':(-40,200,0),
'0123455567778999':(-88,205,-34,218),
'0123456785679567':(-88,205,218,-34),
'0123455565557555':(-74,184,184),
'0000012304560789':(-51,253,0),
'000012341567189a':(-33,0,164),
'0000122232224222':(67,69,-11,-83),
'011102340567089a':(-33,164,0),
'0123044404440444':(67,-11,-83,69),
'01112345267829ab':(-24,0,122),
'0111234563457345':(-49,122,122),
'0111122213331444':(-2094,523,-441,2748),
'0111123412341234':(-2094,-441,2748,-523),
'0123455546664777':(-49,122,122),
'0000011102220333':(-1841,459,-387,2415),
'0000012301230123':(-1841,-387,2415,-459),
'0000122213331444':(-80,-76,12,100),
'0111023402340234':(-80,12,100,-76),
}
pos={'0123400050006000','0000123452346234','0123044405550666','0111200030004000','0123400040004000'}
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):
    K=[a*b for a,b in product(x,y)]
    return min(K),max(K)
def times(a,x):return mul((Q(a),Q(a)),x)
def sm(X):
    a=(Q(0),Q(0))
    for x in X:a=add(a,x)
    return a
def sq(x):
    return min(x[0]**2,x[1]**2) if x[0]*x[1]>0 else Q(0), max(x[0]**2,x[1]**2)
def ln(x):
    t=(x-1)/(x+1);N=24
    v=2*sum(t**(2*k+1)/(2*k+1) for k in range(N))
    return v, v+2*t**(2*N+1)/((2*N+1)*(1-t**2))
def log2(n):
    k=n.bit_length()-1;q=Q(n,2**k)
    lo,hi=ln(q); dlo,dhi=ln(Q(2))
    return Q(k)+lo/dhi,Q(k)+hi/dlo
logs=[log2(n) for n in (2,3,5,7,11,13)]
p=add((Q(1),Q(1)),times(Q(-3,8),logs[1]))
s,t=Q('0.0192'),Q('0.0042')
ac,bc=Q('0.11070236'),Q('0.22344843')
eps=Q(1,10**6)
q=add(times(s,(ac-eps,ac+eps)),times(t,(bc-eps,bc+eps)))
ra={(1,0):Q(32,3),(2,0):Q(-64,3),(1,2):Q(16,3),(2,2):Q(-32,3)}
def moment(c,i,j):
    x,y,u,v=c
    return sm(((x*(i-1)+y*(j-1),)*2,
               times(u*(i-1)+v*(j-1),p),
               times(u*(4*(i-1)+ra.get((i,j),0))+
                     v*(4*(j-1)+ra.get((j,i),0)),q)))
oldset={x[1] for x in old};res=Counter()
for R in todo:
    if R in oldset or len(set(R))==1:
        res['old_or_constant']+=1; continue
    E,cert=reduce(eq(R,old))
    if E is None:
        res['table_contradiction']+=1; continue
    sig=''.join('0123456789abcdef'[a] for a in R)
    if sig in pos:
        res['positive']+=1;continue
    V=d[sig]; assert len(V)==len(cert)
    c=tuple(sum(v*a[i] for v,(a,b,nm) in zip(V,cert)) for i in range(4))
    b=tuple(sum(v*b[i] for v,(a,b,nm) in zip(V,cert)) for i in range(6))
    lhs=sq(sm(times(a,x) for a,x in zip(b,logs)))[0]
    nr=sm(times(Q(comb(2,i)*comb(2,j),16),sq(moment(c,i,j))) for i,j in product(range(3),repeat=2))[1]
    hr=sm(times(a,x) for a,x in zip(ent(R),logs))[1]
    assert lhs>nr*hr,(sig,lhs,nr*hr)
    res['norm_contradiction']+=1
assert res=={'old_or_constant':9,'table_contradiction':31,'norm_contradiction':18,'positive':5},res
print("exact invariant word-family exhaustion",dict(res),"(all entropy and variance inequalities rationally certified)")
