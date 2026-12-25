#!/usr/bin/env python3
"""Exact BV coefficient and cutoff replay; requires only the standard library.

The continuous carrier, the true W curve, and the original ordinary-collapse
lemma come from the proof, not from this finite arithmetic replay.  All score
numbers below use sigma=1, with exact rationals.  On the central bands the only
variable score comparison is piecewise affine in x and is checked at its true
breakpoints/corners.  The finite residue loop checks both the necessary scalar
reader test and the concrete always-admitted full-marker lift.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

e1 = (1, 0, 0)
e2 = (0, 1, 0)
e3 = (0, 0, 1)
b1 = (1, 2, 0)
b2 = (1, 1, 1)
b3 = (1, 0, 3)

def mul(c, v):
    return tuple(c * x for x in v)

def add(*vs):
    return tuple(sum(xs) for xs in zip(*vs))

def tensor(v, w):
    return tuple(a * b for a in v for b in w)

def dot(v, w):
    return sum(a * b for a, b in zip(v, w))

def vp(c, p):
    s = 0
    while c % p == 0:
        c //= p
        s += 1
    return s

# Scaled by d: actual (xi, Omega, s/d), with all exact BS central margins.
ind_slack = []
common_slack = []
needed = []
for xi, omega, active in product((-F(1,16), F(1,16)),
                                 (-F(1,16), F(1,16)),
                                 (F(41,4), F(165,16))):
    # x/2-|xi+x| is piecewise affine; the endpoints and its break suffice.
    for x in (F(-1), -xi, F(1)):
        plus, minus = xi+x, -xi-x
        selected = plus if plus >= minus else minus
        required = 10-omega+x/2-selected
        ind_slack.append(active-required)
    # A fixed sign must pass both endpoints; a varying sign is not allowed.
    # Work in Fractions even at endpoints.
    signed = [max(10-omega+x/2-sign*(xi+x) for x in (F(-1), F(1)))
              for sign in (1, -1)]
    common_slack.append(min(signed)-active)
    needed.append(max(10-omega+x/2-active for x in (F(-1), F(1))))
assert min(ind_slack) == F(5,32)
assert min(common_slack) == F(1,16)
assert max(needed) == F(5,16)
# 1- and 3+ have literal (S1,S3) score at least the following.
d = F(1, 48_000_000)
density_upper = F(2,5)
true_center_mass_gap = F(1,12)
level_gap = true_center_mass_gap / density_upper
assert level_gap == F(5,24)
nuisance = level_gap - (4+F(1,16))*d
assert nuisance > max(needed)*d
assert F(3) > F(7,4)  # left1 lower versus the previously proved W mean upper
for xi, upsilon, zeta in product((-F(1,16), F(1,16)),
                                 (-F(1,64), F(1,64)),
                                 (-F(1,64), F(1,64))):
    assert xi+upsilon > -F(1,2) and -xi+zeta > -F(1,2)
assert (F(1,64)+F(1,64)+F(1,32)) == F(1,16)
print("exact cutoff margins in units d: individual 5/32, common exclusion 1/16, nuisance required 5/16")

# Coefficient readers on the switch/ordinary spectators and terminal spectator.
assert [dot(e2, v) for v in (b1, e1, b2, e2, b3, e3)] == [2,0,1,1,0,0]
assert [dot(e3, v) for v in (b1, e1, b2, e2, b3, e3)] == [0,0,1,0,3,1]
active = (-3, 2, 1)
# The prior exact physical projector identity gives this form on the
# specified b1-band.  This verifies its coefficient evaluation, not that
# the form globally replaces the actual active-band projection.
assert dot(active, b1) == 1
assert dot(active, b2) == dot(active, b3) == 0
reader = tensor(active, e2)

cs = [-105, -9, -3, 3, 6, 9, 12, 21, 27, 45, 63, 81, 840]
ps = [2, 3, 5, 7, 11]
trials = residues = retained = 0
for c in cs:
    assert c and c % 3 == 0
    m = (1, c, c)
    plus = add(mul(c, b2), mul(1-c, e1))
    minus = add(mul(c, e2), mul(c//3, b3), mul(1-c//3, e1))
    assert plus == m == minus
    full = tensor(b1, m)
    nuisance_full = tensor(b1, e1)
    assert full[0] == nuisance_full[0] == 1
    assert dot(reader, full) == c and dot(reader, nuisance_full) == 0
    # Active, marker, all Y, Z, all L distinguished coordinates remain units.
    for n in (20,21,32,64):
        distinguished = b1[0] * m[0] * b2[1]**(n-3) * e3[2] * e1[0]**n
        assert distinguished == 1
    for p, h in product(ps, range(1,5)):
        mod = p**h
        count = 0
        step = mod//gcd(c,mod)
        for u in range(mod):
            scalar_test = c*u % mod == 0
            direct_ordinary_nuisance_reduction = all(
                (u*(j-k))%mod == 0 for j,k in zip(full, nuisance_full)
            )
            # Every fresh or ambient-reduced common target must pass the
            # first test; the second is an honest ordinary source lower.
            assert scalar_test == direct_ordinary_nuisance_reduction == (u%step==0)
            assert all((u*(j-k))%mod == 0 for j,k in zip(tensor(b1,plus), full))
            assert all((u*(j-k))%mod == 0 for j,k in zip(tensor(b1,minus), full))
            count += int(scalar_test)
        assert count == p**min(h,vp(c,p))
        trials += 1
        residues += mod
        retained += count
        if c==3 and p==3:
            assert count==3
            if h==1:
                assert count==mod
            else:
                assert 0<count<mod
print(f"full-marker variants={len(cs)}; prime-depth cases={trials}; tested residues={residues}; retained residues={retained}")
print("exact primitive target and all-depth ambient/fresh squeeze: PASS")
