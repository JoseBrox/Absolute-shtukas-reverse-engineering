#!/usr/bin/env python3
"""Exact coefficient and aperture controls, not a reconstruction of native W."""
from fractions import Fraction as Q
from itertools import product
from random import Random

# Normalize the fixed omega to 1 for the right outer mark. t>=4:
# (t+1)/(2t+1)<=5/9 iff 9t+9<=10t+5.
assert 5*9==9*5 and Q(5,9)+Q(1,32)<Q(2,3)<Q(5,6)<1-Q(1,32)
for t in range(4,504):
    assert Q(t+1,2*t+1)<=Q(5,9)
    for theta in (-Q(1,32),Q(1,32)):
        assert Q(t+1,2*t+1)+theta<Q(2,3)<Q(5,6)<1+theta
# Normalize lambda to 1: the thin source probe is uniformly interior.
assert -Q(1,2)+Q(1,128)<-Q(1,8)<Q(1,8)<Q(1,2)-Q(1,128)

def row(coefs):
    A,B,C,D,E,F=coefs
    return (A+B+C+E,2*A+C+D,C+3*E+F)
for u,x,v,p,w in product(range(-2,3),repeat=5):
    z=u+x+v
    assert row((-3*u,v,6*u,p,-z-2*u,4*z+w))==(-x,p,z+w)

D=8; H0=(0,1); Hn=(1,2); H=(0,1,2)
def whole(C,z,m):
    return tuple((z[i]+sum(a*v for a,v in zip(C[i],z[3:])))%m for i in range(3))
def data(f,e,h,y3,m):
    allowed=sorted({3*i%m for i in range(m)})
    for t in product(allowed,repeat=e-f):
        yield tuple(y3[:f])+t+(0,)*(D-e)
def fiber(C,flag,y3,xi,m):
    f,e,h=flag
    return {z for z in data(f,e,h,y3,m) if all((whole(C,z,m)[i]+xi[i])%m==0 for i in h)}
def control(C,y3,xi,m,low):
    Hplus=(5,8,())
    left=(3,8,H0)
    right=(4,8 if low else 7,Hn)
    Eminus=(4,7,())
    flags=(left,right,Hplus,Eminus) if low else (left,right,Hplus)
    sets=[fiber(C,flag,y3,xi,m) for flag in flags]
    common=set.intersection(*sets)
    master=fiber(C,(5,7,H),y3,xi,m)
    assert common==master
    rho=tuple(y3[:5])+(0,)*3
    d=tuple((a+b)%m for a,b in zip(whole(C,rho,m),xi))
    for k,hd in enumerate((H0,Hn)):
        for Z in sets[k]:
            F=tuple((a-b)%m for a,b in zip(y3,Z))
            Fa=tuple((a-b)%m for a,b in zip(y3,rho))
            diff=whole(C,tuple((a-b)%m for a,b in zip(F,Fa)),m)
            assert all(diff[i]==d[i] for i in hd)
    return bool(common),all(sets)

rng=Random(28093); cases=passed=0
for m,low in product((2,3,4,5,9),(False,True)):
    for test in range(8):
        C=tuple(tuple(rng.randrange(-3,4) for _ in range(5)) for _ in range(3))
        y3=tuple(rng.randrange(m) if i not in (3,4) else 3*rng.randrange(m)%m for i in range(D))
        if test%2:
            xi=tuple(3*rng.randrange(m)%m for _ in range(3))
        else:
            Z=next(iter(data(5,7,H,y3,m)))
            xi=tuple(-a%m for a in whole(C,Z,m))
        common,all_pass=control(C,y3,xi,m,low)
        passed+=common;cases+=1
assert cases==80 and passed>=40
C=((1,0,0,0,0),(0,0,0,0,0),(0,1,0,0,0))
for m,low in product((2,4,5,9),(False,True)):
    assert control(C,(0,)*D,(-3,0,-3),m,low)==(False,True)
for low in (False,True):
    assert control(C,(0,)*D,(-3,0,-3),3,low)==(True,True)
print('Original outer-strip endpoint inequalities and 3125 signed section identities checked.')
print('Synthetic aperture clamp: 80 exact modular fiber comparisons, including both special-presence patterns.')
print('Abstract hostile controls: agreeing overlap misses a common witness at four moduli; paid-zero layer passes.')
print('Native nonzero central and B_R reads come from the proof, not these controls.')
