#!/usr/bin/env python3
"""Finite controls for CV: not a reconstruction of actual W rank or source admission."""
from fractions import Fraction as Q
from itertools import product, combinations

Delta=Q(1,48000)
assert Q(13,1200)-Q(4,500)-Q(1,4000)>0
assert Q(13,2400)>Q(1,500)
d=Q(13,600)*Delta; s=Delta/10**4
assert d/2-4*Delta/500-2*(5*s/4)>0
def merge(intervals):
    out=[]
    for a,b in sorted(intervals):
        if out and a<=out[-1][1]:
            out[-1]=(out[-1][0],max(out[-1][1],b))
        else:
            out.append((a,b))
    return out
marks=[Q(0),Q(1,9),Q(2,7),Q(3,5),Q(11,10)]
pairs=list(combinations(range(len(marks)),2))
graphs=0
for mask in range(1<<len(pairs)):
    core=[(x,x) for x in marks]+[(marks[i],marks[j]) for k,(i,j) in enumerate(pairs) if (mask>>k)&1]
    core=merge(core)
    for t in (Q(0),Q(1,50),Q(1,4)):
        cover=merge([(a-t,b+t) for a,b in core])
        rawgap=sum(max(Q(0),core[i+1][0]-core[i][1]-2*t) for i in range(len(core)-1))
        assert cover[-1][1]-cover[0][0]-sum(b-a for a,b in cover)==rawgap
        graphs+=1
tests=0; strict=0
for p,h,a,b,c,d in product((2,3,7),(1,2),range(2),range(2),range(2),range(2)):
    m=p**h
    rows=(set(),{0},{1},{0,1})
    source=set(product(range(m),repeat=2))
    K={frozenset(R):{(x,y) for x,y in source if all((3*(a*x+b*y) if j==0 else 3*(c*x+d*y))%m==0 for j in R)} for R in rows}
    for R,S in product(rows,repeat=2):
        N,P,T,I=K[frozenset(R)],K[frozenset(S)],K[frozenset(R|S)],K[frozenset(R&S)]
        assert T==N&P and N<=I and P<=I
        q,rem=divmod(len(N)*len(P),len(T))
        assert rem==0 and len(I)%q==0
        strict+=int(q<len(I))
        tests+=1
for h in range(2,8):
    m=3**h
    left={3*x%m for x in range(m)}
    right={6*x%m for x in range(m)}
    joint={(3*x%m,6*x%m) for x in range(m)}
    assert len(left)==len(right)==len(joint)==3**(h-1)
print(f"{graphs} component-gap tests; {tests} exact kernel-capacity identities ({strict} strict).")
print("Genuine unit detectors on a single source line repeat h−1 digits, not independently.")
