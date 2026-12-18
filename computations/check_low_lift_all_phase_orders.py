#!/usr/bin/env python3
"""All d,a sector and dyadic residue controls for valid dirty-root packet lifts."""
from math import gcd
from collections import Counter

def xtorsion(m,d,j):
    # Explicit power X^j in the cyclic d-basis of Z[X]/(X^d-m).
    out=[]
    seen=set()
    for i in range(d):
        t=i+j
        row=t%d
        assert row not in seen
        seen.add(row);out.append(m**(t//d))
    return Counter(out)

ncase=0; odd=0; mixed=0
for d in range(2,65):
    oddpart=d
    while oddpart%2==0:oddpart//=2
    for a in range(1,d):
        # Old S and qS in independent eta sectors 0,...,d-1.
        t0=list(range(d))
        t1=[(j+a)%d for j in range(d)]
        i0=[min(x,y) for x,y in zip(t0,t1)]
        dual=[max(x,y) for x,y in zip(t0,t1)]
        # Derive minimal endomorphism sector by directly testing both
        # input generators 1 and q, then all actual I-sector columns.
        h=[]
        for j in range(d):
            v=next(x for x in range(d) if x>=i0[j] and x>=i0[(j-a)%d])
            assert all(v+i0[jj]>=i0[(j+jj)%d] for jj in range(d))
            if v:assert not all(v-1+(i0[jj])>=i0[(j+jj)%d] for jj in range(d))
            h.append(v)
        zeros={j for j in range(d) if not h[j]}
        assert zeros==(set((0,d//2)) if 2*a==d else {0})
        # At every dyadic residue eta has order dividing the odd part
        # of d. Each surviving phase exponent evaluates to 1 there.
        assert all(j%oddpart==0 for j in zeros)
        order=d//gcd(d,a)
        odd+=order>1 and order%2==1
        mixed+=order%2==0 and order&(order-1)!=0
        delta=min(dual)
        assert delta==min(a,d-a)
        if d<=20:
            for k in (1,2,4):
                m=3*2**k
                c=sum((xtorsion(m,d,t1[j]-i0[j]) for j in range(d)),Counter())
                assert c[m]==a*(d-a) and c[1]+c[m]==d*d
                c=xtorsion(m,d,delta)
                assert c[1]==d-delta and c[m]==delta
        ncase+=1
print(ncase,'all-phase sector and residue pin checks;',odd,'odd q orders and',mixed,'mixed q orders; cyclic Smith controls through d=20')
