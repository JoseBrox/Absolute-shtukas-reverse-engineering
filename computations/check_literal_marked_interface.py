#!/usr/bin/env python3
"""Independent exact literal-fiber and retraction audit, using no matrix packages."""
from functools import lru_cache
from itertools import product,combinations

ALL=15
tags=((0,'alpha'),(0,'beta'))
ordinary=lambda n:(n,None)
source=tuple(ordinary(1<<j) for j in range(4))
anchor=ordinary(0)
ports=tuple(range(16))
def key(w,J): return (w[0]&J,w[1])
def pairs(n): return tuple(combinations(range(n),2))
def fiber_edges(X,J):
    y=[key(w,J) for w in X]
    return sum(1<<k for k,(i,j) in enumerate(pairs(len(y))) if y[i]==y[j])

@lru_cache(maxsize=None)
def groups(n,E):
    c=list(range(n))
    for k,(i,j) in enumerate(pairs(n)):
        if E>>k&1:
            a,b=c[i],c[j]
            for l,x in enumerate(c):
                if x==b:c[l]=a
    return tuple(tuple(i for i,v in enumerate(c) if c[j]==v) for j in range(n) if c[j] not in c[:j])

def families(S,anchored):
    X=S+((anchor,) if anchored else ())+tags
    SS=sum(z[0] for z in S)
    J=[r for r in ports if r&~SS==0]
    E=[fiber_edges(X,j) for j in J]
    # Enumerate every subfamily of the distinct ports on S. Choices on
    # indices not represented in S change neither relations nor common port.
    count=1<<len(J)
    edges=[0]*count;meet=[SS]*count;forget=[0]*count
    for z in range(count):
        if z:
            p=z&-z;k=p.bit_length()-1;old=z^p
            edges[z]=edges[old]|E[k]
            meet[z]=meet[old]&J[k]
            forget[z]=forget[old]|(SS&~J[k])
        a=groups(len(X),edges[z]);b=groups(len(X),fiber_edges(X,meet[z]))
        if anchored: assert a==b
        else:
            c=sum(any(X[i][1] is None and X[i][0]&forget[z] for i in C) for C in a)
            assert len(a)-len(b)==max(0,c-1)
    return count
t=0
for mask in ports:
    S=tuple(z for z in source if z[0]&mask)
    t+=families(S,False)
    t+=families(S,True)

# Physical two-site ports: count every nonempty family of the six with
# every one of the 16 retained subsets.  Both tags stay separate.
from collections import Counter
two_site=tuple(j for j in ports if j.bit_count()==2)
table=Counter(); samples=0
for S in ports:
    X=tuple(z for z in source if z[0]&S)+tags
    for family in range(1,1<<len(two_site)):
        ordinary_edges=0;direct=ALL
        for bit,J in enumerate(two_site):
            if family>>bit&1:
                ordinary_edges |= fiber_edges(X,J)
                direct &= J
        diff=len(groups(len(X),ordinary_edges))-len(groups(len(X),fiber_edges(X,direct)))
        table[S.bit_count(),diff]+=1
        samples+=1
assert samples==16*63
assert {k:v for k,v in table.items() if k[1]}=={(2,1):108,(3,1):60,(3,2):4,(4,1):3}
assert sum(v for k,v in table.items() if k[1])==175
print('Physical two-site census: 1008 tests, 175 defects (171 rank one, 4 rank two).')

# An exchange-equivariant section of delta(a,b)=a-b requires b=-a and
# delta=1; enumerate over integral test quotients including non-fields.
for q in range(2,21):
    lifts=[(a,b) for a,b in product(range(q),repeat=2) if (a-b)%q==1]
    equiv=[(a,b) for a,b in lifts if (a+b)%q==0]
    assert (1,0) in lifts and len(equiv)==q%2

matchings=((3,12),(5,10),(9,6))
passed={}
for w in range(16):
    if w in {1,2,4,8}:continue
    X=source+(ordinary(w),)+tags
    marker=tuple(len(groups(len(X),fiber_edges(X,a)|fiber_edges(X,b)))==len(groups(len(X),fiber_edges(X,0))) for a,b in matchings)
    if w==0: assert marker==(True,True,True)
    elif w.bit_count()==2:assert sum(marker)==2
    else: assert marker==(False,False,False)
    passed[w]=marker
assert len(passed)==12 and [w for w,a in passed.items() if all(a)]==[0]

def retract(w,J): return anchor if w[1] is None and w[0] and not w[0]&J else w
for J,K,w in product(ports,ports,source+(anchor,)+tags):
    assert retract(retract(w,J),K)==retract(w,J&K)
    assert key(retract(w,J),J)==key(w,J)
for J,w,v in product(ports,source+(anchor,)+tags,source+(anchor,)+tags):
    assert (retract(w,J)==retract(v,J))==(key(w,J)==key(v,J))

# Direct drop-row vs zero extension of function spaces in a partially
# retained default fiber, checked over fields and non-field moduli.
X=source+tags;J=3;I=(0,2);Y=tuple(X[i] for i in I)
for d in (2,3,4,9):
    drop={z for z in product(range(d),repeat=len(Y)) if all(z[a]==z[b] for a,b in pairs(len(Y)) if key(Y[a],J)==key(Y[b],J))}
    zext=set()
    for z in product(range(d),repeat=len(Y)):
        g=[0]*len(X)
        for i,k in enumerate(I):g[k]=z[i]
        if all(g[a]==g[b] for a,b in pairs(len(X)) if key(X[a],J)==key(X[b],J)):zext.add(z)
    assert len(drop)==d*d and len(zext)==d and (0,1) in drop-zext
# Literal retraction is not an orthogonal placed-ray operation.  Test with
# z_1,z_2,u and their ordinary unweighted orthogonal fiber averages.
from fractions import Fraction as Q
X=source[:2]+(anchor,)
def average(z,J):
    P=groups(len(X),fiber_edges(X,J))
    return tuple(next(sum(z[j] for j in c)/len(c) for c in P if i in c) for i in range(len(X)))
e=(Q(1),Q(0),Q(0))
assert average(average(e,2),1)==(Q(1,2),Q(1,4),Q(1,4))
assert average(e,0)==(Q(1,3),)*3

print(f'PASS: {t} (support,port-family,anchor) cases; 12 omitted words x 3 matchings; all 1792 literal word compositions; 4 drop-row/zero-extension modulus controls.')
print('Matching repairs by minus-mask:',passed)
