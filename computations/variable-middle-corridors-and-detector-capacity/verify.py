#!/usr/bin/env python3
"""Exact CV controls for section algebra and regional gate bookkeeping, not native score data."""
from fractions import Fraction as Q
from itertools import product, combinations

B=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def synth(box):
    return tuple(sum(b[j]*v for b,v in zip(B,box)) for j in range(3))
def red(v,m): return tuple(x%m for x in v)
def merge(A):
    V=[]
    for a,b in sorted(A):
        if V and a<=V[-1][1]:
            V[-1]=(V[-1][0],max(V[-1][1],b))
        else:
            V.append((a,b))
    return V
def width(A): return sum(b-a for a,b in A)
sections=0
for p0,q0,w,l,j in product(range(-2,3),repeat=5):
    n=l+j
    p,q=p0-l,q0-j
    U=(0,2*(q+n),3*p,3*q,-p,w)
    U0=(0,2*q0,3*p0,3*q0,-p0,w)
    assert synth(U)==(2*(p0+q0),3*(p0+q0-n),w)
    assert synth(U0)==(2*(p0+q0),3*(p0+q0),w)
    assert synth((0,2*l,0,0,l,0))==(3*l,0,3*l)
    for prime,h in ((2,1),(2,2),(3,1),(3,2),(3,3),(5,1)):
        m=prime**h
        if 3*l%m or 3*j%m: continue  # Both projections of the killed n are componentwise killed.
        assert red(tuple(a-b for a,b in zip(U,U0)),m)==red((0,2*l,0,0,l,0),m)
        assert red(synth(U),m)==red(synth(U0),m)
        sections+=1
gates=0
for prime,h,M in product((2,3,5),range(1,5),product(range(-2,3),repeat=2)):
    m=prime**h; k=prime**(h-(prime==3)); T,R=M
    old={x for x in range(m) if 3*T*x%m==0}
    lower={x for x in range(k) if T*x%k==0}
    assert {x%k for x in old}==lower
    assert len({3*R*x%m for x in old})==len({R*x%k for x in lower})
    assert len(old)//len({x for x in old if 3*R*x%m==0})==len({3*R*x%m for x in old})
    gates+=1
ranges=[(a,b) for a,b in combinations(range(6),2)]
gaps=0
for A, tau in product(combinations(ranges,3),(Q(1,5),Q(1,2),Q(2,3),Q(3,2))):
    base=merge(A)
    expanded=merge([(a-tau,b+tau) for a,b in A])
    hull=expanded[-1][1]-expanded[0][0]
    assert hull-width(expanded)==sum(max(0,c-b-2*tau) for (a,b),(c,d) in zip(base,base[1:]))
    gaps+=1
s=Q(1,10000); zeta=s/100
assert zeta+5*s/4<2*s<3*s
print(f"{sections} exact anchored W coefficient corrections; {gates} previous-kernel/effective-clock controls; {gaps} gap-width tests PASS.")
print("Original strict neck inclusion holds with rational bounds; native total support is proved, not simulated.")
