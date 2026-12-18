#!/usr/bin/env python3
"""Independent orbit-type enumeration and exact independence of all 63 partitions."""
from collections import Counter
from itertools import product,combinations
W=tuple(product(range(4),repeat=2));J={a:i for i,a in enumerate(W)}
def can(P):
    d={};return tuple(d.setdefault(x,len(d)) for x in P)
def part(N):
    if N==0:return [()]
    return list({can(Q) for Q in product(range(N),repeat=N)})

book={}
for G in ("collapse","Acoord","Bcoord","discrete"):
    for a,b in product((False,True),repeat=2):  # True splits the off-origin orbit
        # Collect trivial orbit outputs; glue freely by a set partition.
        L=["O"]+([] if a else ["A"])+([] if b else ["B"])+(["C"] if G=="collapse" else [])
        for t in part(len(L)):
            Z=dict(zip(L,t))
            for glue in (False,True) if (G=="Acoord" and a) or (G=="Bcoord" and b) else (False,):
                keys=[]
                for x,y in W:
                    if x==y==0:P=("T",Z["O"])
                    elif y==0:P=("A",x) if a else ("T",Z["A"])
                    elif x==0:P=("B",y) if b else ("T",Z["B"])
                    elif G=="collapse":P=("T",Z["C"])
                    elif G=="Acoord":P=("A" if glue else "CA",x)
                    elif G=="Bcoord":P=("B" if glue else "CB",y)
                    else:P=("C",x,y)
                    keys.append(P)
                P=can(keys)
                assert P not in book
                book[P]=G
assert Counter(book.values())=={"collapse":27,"Acoord":13,"Bcoord":13,"discrete":10}
from itertools import permutations
S3=tuple(permutations((1,2,3)))
for P in book:
    for a,b in product(S3,repeat=2):
        R=tuple(P[J[([0,*a][x],[0,*b][y])]] for x,y in W)
        assert can(R)==P
def independent(P,Q):
    pc,qc=Counter(P),Counter(Q)
    return all(16*sum(x==i and y==j for x,y in zip(P,Q))==a*b
               for (i,a),(j,b) in product(pc.items(),qc.items()))
nconst=[P for P in book if len(set(P))>1]
found={frozenset((P,Q)) for P,Q in combinations(nconst,2) if independent(P,Q)}
JA=can([x for x,y in W]);JB=can([y for x,y in W])
UA=can([x==0 for x,y in W]);UB=can([y==0 for x,y in W])
assert found=={frozenset((A,B)) for A,B in product((JA,UA),(JB,UB))}
print("63 invariant physical partitions; precisely four nontrivial independent pairs")
