#!/usr/bin/env python3
"""Exact finite controls: Frobenius orbits, old receiver cuts, marked costs."""
from itertools import product
from math import gcd

def explicit_orbits(j, ell, f):
    m=3**(j+ell)
    universe=set(range(m)) if j==0 else set(range(1,m,3**j))
    assert len(universe)==3**ell
    g=pow(2,f,m)
    result=[]
    while universe:
        a=min(universe); current=[a]; t=g*a%m
        while t!=a:
            assert t in universe and t not in current
            current.append(t); t=g*t%m
        universe.difference_update(current)
        result.append(frozenset(current))
    return result

def expected(j,ell,f):
    if j:
        a=2*3**(j+ell-1)
        z=a//gcd(f,a)
        assert 3**ell%z==0
        return [z]*(3**ell//z)
    ds=[1]
    for b in range(1,ell+1):
        a=2*3**(b-1); c=gcd(f,a)
        ds += [a//c]*c
    return sorted(ds)

def masks(orbits):
    # Both signs everywhere, a single sign everywhere, and asymmetric
    # pairwise choices including branches deliberately not retained.
    return [[2]*len(orbits),[1]*len(orbits),[min(o)%3 for o in orbits],
            [2]+[0]*(len(orbits)-1)]

case=ref=0
for j,ell,f0 in product(range(5),range(7),range(1,9)):
    f=f0 if not j else f0*2*3**(j-1)
    old=explicit_orbits(j,ell,f)
    assert sorted(map(len,old))==expected(j,ell,f)
    case+=1
    for extender in (2,3,6):
        new=explicit_orbits(j,ell,f*extender)
        parent={x:i for i,orbit in enumerate(old) for x in orbit}
        pull=[]
        for orbit in new:
            i=parent[min(orbit)]
            assert all(parent[h]==i for h in orbit)
            assert len(orbit)==len(old[i])//gcd(extender,len(old[i]))
            pull.append(i)
        for mask in masks(old):
            assert sum(len(o)*n for o,n in zip(old,mask)) == sum(
                len(o)*mask[i] for o,i in zip(new,pull))
            ref+=1
print(case,"residue orbit tables;",ref,"exact inherited sign-mask costs")

# Independent polynomial factorization over F_2, not the orbit iteration
# used to predict coefficients and cuts.
from sympy import Poly, symbols
z=symbols('z')
for ell in range(5):
    xs=Poly(z**(3**ell)-1,z,modulus=2)
    unit,fs=xs.factor_list()
    assert unit==1 and all(m==1 for p,m in fs)
    assert sorted(p.degree() for p,m in fs)==expected(0,ell,1)
print("Five independent finite-field factor-degree checks")

assert 919**3-271**3==9*438**3 and ((919*271)**3)%2==1
def carry(p,w,mod):
    return (p-pow(p-w,p,mod))%mod
ct=0
for h,k,old_b,ell in product(range(2,7),range(1,6),range(1,5),range(5)):
    # CP-351 uses one of the genuine width-two receivers. Its refined
    # factor is killed by the original W_2=0 specialization modulo 4.
    for slot in (0,1):
        expo=h+k-slot
        assert (2-pow(2,2**expo,4))**2%4==0
    # Actual source primitive odd q has 2q != 0 mod 4 regardless of choice.
    assert all(2*q%4==2 for q in (1,3))
    # Coherent old and new principal triadic readings modulo 2^8.
    mod=2**8
    for slot in (0,1):
        s=old_b-slot
        new=[x for x in range(1,mod,2) if pow(x,3**(s+ell),mod)==3]
        old=[x for x in range(1,mod,2) if pow(x,3**s,mod)==3]
        assert len(new)==len(old)==1
        assert pow(new[0],3**ell,mod)==old[0]
        u=(3-new[0])%mod
        for _ in range(ell): u=carry(3,u,mod)
        assert u==(3-old[0])%mod
    ct+=1
print(ct,"exact controls of actual dyadic width and foreign triadic carries")
