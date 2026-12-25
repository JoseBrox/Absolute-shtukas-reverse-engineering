#!/usr/bin/env python3
"""Exact BX margins and full-marker coefficient/residue replay.

The proof supplies the true W curve, the original mixed-frame product cuts,
and the fixed-sort contraction of all external source terms. This replay
checks the rational margins, the two full-row tests' coefficient behavior,
and the endpoint/common coefficients against independent modular reachability.
It does not realize the continuous carrier or replace the physical projections.
"""
from fractions import Fraction as F
from itertools import product

e1 = (1, 0, 0)
e2 = (0, 1, 0)
e3 = (0, 0, 1)
b1 = (1, 2, 0)
b2 = (1, 1, 1)
b3 = (1, 0, 3)
tags = (b1, e1, b2, e2, b3, e3)

def add(*v):
    return tuple(map(sum, zip(*v)))

def mul(a, v):
    return tuple(a*x for x in v)

def vp(n, p):
    if n == 0:
        return float("inf")
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

d = F(1, 48_000_000)  # sigma=1; all margins are homogeneous
mass_gap = F(1, 12)
density_upper = F(2, 5)
level_gap = mass_gap / density_upper
assert level_gap == F(5, 24)
v_minus_u0_min = t0_minus_v_min = level_gap / 2
assert v_minus_u0_min > F(15,8)*d
assert t0_minus_v_min > F(39,8)*d
B = F(165,16)  # in units d, upper bound on relevant active score
xi_radius, omega_radius = F(1,16), F(1,16)
assert 10-omega_radius-F(1,2)-B == -F(7,8)
assert xi_radius-1 == -F(15,16)
bad_bound = B+xi_radius-1
assert bad_bound == F(150,16)
assert (10-omega_radius-F(1,2))-bad_bound == F(1,16)
assert (10-omega_radius+F(1,2))-bad_bound == F(17,16)
assert -level_gap+xi_radius*d <= -F(15,16)*d
assert -level_gap-10*d-F(1,4)*d+d < 0  # active 2- in J
assert -level_gap+d < 0  # active 2+ outside P(t0)
assert F(4) < B  # active 3- below Q(t0)
assert level_gap-(4+xi_radius)*d > F(5,16)*d  # permanent nuisance
assert F(3) > F(7,4)  # unchanged left1 score vs W mean upper, verified in BS
# The actual chosen sign is admissible at every allowed x, checking the affine
# extrema and the cusp; at the two endpoints it is respectively - and +.
for xi, omega, active in product((-xi_radius,xi_radius),
                                 (-omega_radius,omega_radius),
                                 (F(41,4),B)):
    for x in (-F(1),-xi,F(1)):
        assert active+abs(xi+x) >= 10-omega+x/2
    assert xi-1 < 0 < xi+1
print("exact X cutoff carry: bad sign gaps d/16 and 17d/16; P(v)/Q(v) strictly verified")

# The geometric action fixing P and killing Q is proved in the text. Given
# those actual supports, the following verifies the entire coefficient list.
def active_coeff(col, rho):
    y1,y2,y3 = col
    return (-3*y1+2*y2+rho*y3)%3

assert active_coeff(b1,0)==active_coeff(b1,1)==1
assert active_coeff(e2,0)==active_coeff(e2,1)==2
assert active_coeff(e1,0)==active_coeff(e1,1)==0
assert active_coeff(b3,0)==active_coeff(b3,1)==0
assert active_coeff(b2,1)==0 and active_coeff(b2,0)==2
assert active_coeff(e3,0)==0 and active_coeff(e3,1)==1

# X 2+ is in the image of rho_v, and X 3- is in its kernel. For all
# other tags the rho_v test is independent of the projection value modulo 3.
for arbitrary_rho in (0,1):
    rhos = (arbitrary_rho,arbitrary_rho,1,arbitrary_rho,arbitrary_rho,0)
    minus_test = [(rho*z)%3 for (_,_,z),rho in zip(tags,rhos)]
    plus_test = [(y-rho*z)%3 for (_,y,z),rho in zip(tags,rhos)]
    assert minus_test == [0,0,1,0,0,0]
    assert plus_test == [2,0,0,1,0,0]

ws = [(1,y,z) for y in (-9,-3,-1,0,1,2,3,6,9,15)
               for z in (-6,-1,0,1,2,3,7)]
ws += [(0,1,1),(-1,2,3),(4,-1,0)]
ordinary_cases = 0
for w in ws:
    x,y,z = w
    assert any(abs(a)==1 for a in w)
    for u in (-15,-7,-3,-1,0,1,2,3,7,15):
        target = mul(u,w)
        if z*u % 3 == 0:
            k = z*u//3
            assert add(mul(x*u-k,e1),mul(y*u,e2),mul(k,b3))==target
        if (z-y)*u % 3 == 0:
            k = (z-y)*u//3
            assert add(mul(x*u-y*u-k,e1),mul(y*u,b2),mul(k,b3))==target
        if y*u==0 and z*u%3==0:
            k = z*u//3
            assert add(mul(x*u-k,e1),mul(k,b3))==target
        ordinary_cases += 1

primes=(2,3,5,7)
cases = tested = rmin = rplus = rcom = 0
for p,h in product(primes,range(1,5)):
    modulus = p**h
    # Independent residue membership from literal coefficient 3 on b3.
    by_z = {}
    for k in range(modulus):
        by_z.setdefault(3*k%modulus,k)
    for w in ws:
        x,y,z=w
        nminus=nplus=ncommon=0
        for u in range(modulus):
            need_m = z*u%modulus
            need_p = (z-y)*u%modulus
            ok_m = need_m in by_z
            ok_p = need_p in by_z
            ok_c = y*u%modulus==0 and ok_m
            assert ok_m == (p!=3 or z*u%3==0)
            assert ok_p == (p!=3 or (z-y)*u%3==0)
            if ok_m:
                k=by_z[need_m]
                got=add(mul(x*u-k,e1),mul(y*u,e2),mul(k,b3))
                assert all((a-b*u)%modulus==0 for a,b in zip(got,w))
            if ok_p:
                k=by_z[need_p]
                got=add(mul(x*u-y*u-k,e1),mul(y*u,b2),mul(k,b3))
                assert all((a-b*u)%modulus==0 for a,b in zip(got,w))
            if ok_c:
                k=by_z[need_m]
                got=add(mul(x*u-k,e1),mul(k,b3))
                assert all((a-b*u)%modulus==0 for a,b in zip(got,w))
            nminus += ok_m
            nplus += ok_p
            ncommon += ok_c
        em = int(p==3 and z%3!=0)
        ep = int(p==3 and (z-y)%3!=0)
        assert nminus==p**(h-em)
        assert nplus==p**(h-ep)
        assert ncommon==p**min(h,vp(y,p),h-em)
        rmin+=nminus
        rplus+=nplus
        rcom+=ncommon
        cases+=1
        tested+=modulus
print(f"primitive marker triples={len(ws)}; ordinary coefficient checks={ordinary_cases}")
print(f"prime-depth cases={cases}; target residues={tested}; minus={rmin}; plus={rplus}; common={rcom}")
print("exact endpoint and common full-marker congruences: PASS")
