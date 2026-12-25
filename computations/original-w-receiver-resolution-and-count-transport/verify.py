#!/usr/bin/env python3
"""Exact finite controls for CZ's detector-count and matched shear algebra only."""
from fractions import Fraction as Q
from itertools import product, combinations

def det(M):
    if not M: return 1
    return sum((-1)**j*t*det([row[:j]+row[j+1:] for row in M[1:]]) for j,t in enumerate(M[0]))
def rank(M,p=3):
    M=[[v%p for v in x] for x in M]; r=0
    for j in range(len(M[0])):
        idx=next((k for k in range(r,len(M)) if M[k][j]),None)
        if idx is None: continue
        M[r],M[idx]=M[idx],M[r]
        h=pow(M[r][j],-1,p); M[r]=[h*v%p for v in M[r]]
        for k in range(r+1,len(M)):
            a=M[k][j]; M[k]=[(x-a*y)%p for x,y in zip(M[k],M[r])]
        r+=1
    return r
count_cells=0
for n in range(1,8):
    for entries in product(range(4),repeat=n):
        for c in (Q(1,2),Q(1),Q(3,2)):
            if Q(sum(entries),n)<c: continue
            moderate=sum(x>=c/2 for x in entries)
            assert moderate>=Q(c*n,6)
            obs=[max(Q(0),x-c/4) for x in entries]
            assert sum(x>0 for x in obs)>=moderate
            count_cells+=1
count_maps=0; count_minors=0
for a in product(range(-1,2),repeat=6):
    M=[a[:3],a[3:]]
    q=rank(M)
    rs=sum(rank([list(row)]) for row in M)
    assert rs>=q
    if q:
        minors=[det([[M[i][j] for j in js] for i in ii])
            for ii in combinations(range(2),q) for js in combinations(range(3),q)]
        assert any(z%3!=0 for z in minors)
        assert any(abs(z)>=1 for z in minors); count_minors+=1
    count_maps+=1
# Shear squared singular values are roots of x²−(s²+2)x+1 via its Gram.
for s in range(-10,11):
    G=((1,s),(s,1+s*s))
    assert det(G)==1 and (G[0][0]+G[1][1])**2-4==s*s*(s*s+4)
# At s=1, largest squared singular value 3/2+sqrt(5)/2 = phi².
assert ((Q(3,2))**2+5*Q(1,2)**2)-3*Q(3,2)+1==0
print(f"{count_cells} exact moderate detector thresholds and {count_maps} disjoint receiver-array checks; {count_minors} certified nonzero minors.")
print("Matched integer shears have determinant one, with exact characteristic polynomial and unit-crossing equality control.")
