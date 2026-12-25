#!/usr/bin/env python3
"""CS algebra and padding controls only: does not construct physical common-D cells."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

Delta=Q(1,48000)
delta=Delta/10**6
s=delta/100
assert delta-5*s/4==79*delta/80
assert Q(51,100)-4*delta-5*s/4>Q(1,2)
assert Delta/2-delta-5*s/4>Q(48,100)*Delta
assert Q(15,1000)>0

# D-width and arbitrary band widths in a rational verification fixture.
C=Q(3); eps=Q(1,100); eta=C*eps
bands=[(Q(-5,9),Q(-1,3)),(Q(1,4),Q(2,3)),(Q(1,14),Q(5,11))]
checks=0
for origin,(lo,hi) in product((Q(0),eps),bands):
    assert hi-lo>4*eta
    for j in range(13):
        d=origin+eps*j/13
        ll=lo+2*eta-C*(d-origin); uu=hi-2*eta+C*(d-origin)
        assert lo+eta<=ll<=lo+2*eta<hi-2*eta<=uu<=hi-eta
        checks+=1

# Pure-section selected relation, with independent paid/late vectors and a
# primitive discarded denominator coordinate in each word. These are controls.
kernels=0; abs_tests=0
for p,h in ((2,1),(2,3),(3,1),(3,2),(3,3),(3,4),(5,1),(7,1)):
    M=p**h
    common=set()
    fresh=[]
    for y,z in product(range(M),repeat=2):
        x=(-y)%M
        assert (x+y)%M==0
        out=(3*y%M,z)
        common.add(out)
        abs_tests+=1
        if out==(0,0):
            fresh.append(y)
            if p==3:
                u,carry=divmod(y,3**(h-1))
                assert carry==0
                yp=3**(h-1)*u
                # native coefficient first row x+y, third row 3y+z; torsion
                # vanishes even before ignoring a separate grade denominator.
                assert ((-yp+yp)%M,(3*yp)%M)==(0,0)
    assert len(fresh)==gcd(3,M)
    assert common=={(r,z) for r in range(M) if r%gcd(3,M)==0 for z in range(M)}
    kernels+=1
print(f"CS controls: {checks} exact core/outer buffers on two cells; original margin bounds PASS.")
print(f"{abs_tests} literal-row residue controls at {kernels} depths; fresh zero lift exists pre-grade, raw image unchanged.")
