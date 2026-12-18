#!/usr/bin/env python3
"""Exact tests for the actual dyadic case and its compatible fourth-slot diagnostic."""
from fractions import Fraction as Q
from itertools import product


def v2(x):
    a=Q(x)
    if not a:
        return float("inf")
    n,d=abs(a.numerator),a.denominator
    return ((n&-n).bit_length()-(d&-d).bit_length())


def fi(i,j):
    assert i<j
    return 2**(2**(j-i))-2


def early_coeffs(j,u):
    f0,f1=fi(0,j),fi(1,j)
    B0=2*u*(1-f0)
    a=2**(2**(j+1))
    ratio=Q(8*u,a)-B0
    return f0**2-ratio*Q(8,5*u), ratio*f1


scalar_cases=parity_cases=0
for u in (-7,-3,1,3,5,9):
    M,N=early_coeffs(2,u)
    M3,N3=early_coeffs(3,u)
    assert (M,N)==(Q(3087,20),Q(833*u,16))
    assert (M3,N3)==(254**2-Q(4145153,5120),Q(14*4145153*u,8192))
    r=M/N
    assert r==Q(252,85*u) and v2(r)==2
    P3=M3-N3*r
    Q3=N3*fi(2,3)
    assert P3==254**2-Q(229*4145153,512*85)
    assert (v2(P3),v2(Q3))==(-9,-11)
    for z,w in product(range(-4,5),repeat=2):
        slot2=16*(M*z+N*w)
        slot3=256*(M3*z+N3*w)
        assert (v2(slot2)==0)==(w%2==1)
        assert (v2(slot3)==-4)==(w%2==1)
        slot3new=256*(P3*z+Q3*w)
        assert (v2(slot3new)==-3)==(w%2==1)
        scalar_cases+=1
    assert v2(fi(0,3)**2*fi(1,3)*fi(2,3))+min(v2(256),v2(Q(8*u,256)))==-1


def read(v,c):
    return [v[i]+v[i^c] for i in range(len(v)) if i<i^c]


def F_at(x,y,j,u):
    b=2**(2**j)
    return [b*x0+Q(8*u,b)*y0 for x0,y0 in zip(x,y)]


def mn(a):
    return min(map(v2,a),default=float("inf"))


# One four-cell orbit; g=1,h=2,g+h=3.  Embed by zero in the other orbits.
g,h,k=1,2,3
for u in (-7,-3,1,3,5,9):
    ee=(1,0,0,0)
    mid_y=(1,-1,0,0)
    last_y=(1,0,-1,0)
    chi=(1,-1,-1,1)
    zero=(0,0,0,0)
    # First lower value and conormal from x=e_v and xi_0 e_v.
    assert mn(read(F_at(ee,zero,0,u),g))==1
    assert mn(read(tuple(2*x for x in ee),g))==1
    assert mn(read(F_at(zero,mid_y,0,u),g))==float("inf")
    assert mn(read(F_at(zero,mid_y,1,u),h))==1
    # Lower x=-B0*y kills the original full jet, not just lower value.
    for j in (0,1,2):
        f0=0 if j==0 else fi(0,j)
        xx=tuple(-2*u*(1-f0)*x for x in last_y)
        vals=read(F_at(xx,last_y,j,u),(g,h,k)[j])
        assert mn(vals)==(float("inf") if j<2 else -1)
    assert read(chi,g)==[0,0] and read(chi,h)==[0,0]
    assert mn(read(F_at(zero,chi,2,u),k))==0
    for v in product(range(2),repeat=4):
        if all(x%2==0 for x in read(v,g)+read(v,h)):
            assert all(x%2==0 for x in read(v,k))
        parity_cases+=1
print(f"{scalar_cases} exact compatible scalar witness controls; "
      f"{parity_cases} mixed graph parity controls; 6 sharp actual orbit witnesses")
