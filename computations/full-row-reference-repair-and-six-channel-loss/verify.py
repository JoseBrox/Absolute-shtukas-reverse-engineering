#!/usr/bin/env python3
"""Exact CX controls on the unchanged coefficient columns; no W score model."""
from itertools import product

B=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def synth(box):
    return tuple(sum(b[j]*v for b,v in zip(B,box)) for j in range(3))
def red(box,m): return tuple(x%m for x in box)
def mask(s,first,middle,last,margin):
    return tuple(z for v in (first,middle,last) for z in (s<=v-margin,s>=v+margin))
def vals(mask,m): return product(*(range(m) if k else (0,) for k in mask))
def tests(x,live):
    A,b,C,D,E,F=x
    return (0 if live[0] else A,0 if live[2] else C,0 if live[3] else D,
            0 if live[5] else F,0 if live[1] else 3*b,0 if live[4] else 3*E)
counts=0; repaired=0
for m,ell in product((2,3,4,5,9),range(17)):
    old=mask(ell,3,8,13,1)
    live=tuple(a and b and c for a,b,c in zip(old,mask(ell,2,7,12,1),mask(ell,4,9,14,1)))
    actual={red(synth(x),m) for x in vals(live,m)}
    forced={}
    for x in vals(old,m):
        y=red(synth(x),m)
        td=red(tests(x,live),m)
        if y in forced: assert forced[y]==td
        forced[y]=td
        okay=not any(td)
        assert okay==(y in actual)
        if okay:
            A,b,C,D,E,F=x
            # The true thresholds give R(t_min−tau) ⊂ R(a_max+tau) and converse transfer.
            Bbad=b if not live[1] else 0
            Ebad=E if not live[4] else 0
            delta=Bbad-Ebad
            actualx=red((A,b-delta,C,D,E+delta,F),m)
            assert all(xj==0 or live[j] for j,xj in enumerate(actualx))
            assert red(synth(actualx),m)==y
            repaired+=bool(delta%m)
        counts+=1
# Exact actual BN literal tuple algebra, with p the unchanged original earlier projection.
for z,p in product(range(-4,5),repeat=2):
    high=(0,0,0,0,z,0); low=(-3*p,z-p,6*p,0,-2*p,3*z)
    assert synth(high)==synth(low)==(z,0,3*z)
    fixed=(0,z-p,0,0,p,0)
    assert red(synth(fixed),3)==red(synth(high),3)
    assert (low[0]-high[0])%9==(-3*p)%9
    if p%3: assert (-3*p)%9!=0
assert synth((0,-1,0,0,1,0))==(0,0,3)
print(f"{counts} exact anchored three-row raw tests, including {repaired} nonzero same-slot repairs.")
print("81 actual BN coefficient-tuple controls, reference-unique paid observables and nonzero mod-9 A shift algebra PASS.")
