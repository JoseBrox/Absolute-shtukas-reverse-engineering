"""Exact orbit invariants, representative involutions, and opposite tail margins."""
from fractions import Fraction as F
from itertools import product
from check_asymmetric_hidden_phase import p
from check_tail_visible_phase import eps,sigp

assert F(7,10)**2<F(1,2)<F(74,100)**2<F(3,4)**2<F(9,10)**2
assert F(7,10)**2*p[0]**2/2>eps[1]**2
assert p[0]-2*eps[1]>0
assert 3*sigp[0]**2/(p[1]-2*eps[0])>F(1,100)
assert 3*eps[1]/(1-p[1])<1
assert (F(3,10)+2*F(71,100)*F(1,100))**2/3+(F(19,100)+F(1,100))**2<F(1,10)
for P in p:
    E=1-2*P
    # squares in units lambda² = 1/2
    A2=(1-P)**2/2
    c2=P**2/2
    cm2=(P-2*E)**2/2
    cp2=(P+2*E)**2/2
    De=A2-c2
    assert cm2/3+De==A2/3+E**2
    assert cp2/5+De-(A2/3+E**2)==E/3-(1-7*E)**2/60
assert F(11,180)-F(2,5)**2/60>F(7,120)

# Cyclic labels stand in for the fixed discretized standard normal ranks.
n=128
def B(r): return 2*r-(n-1)
def invariant(r): return max(abs(B((r+k*2)%n)) for k in range(64))
for r in range(n):
    assert all(invariant((r+k*2)%n)==invariant(r) for k in range(64))
    assert invariant(n-1-r)==invariant(r)

def pair(h,z,D,Lambda):
    M=max(abs(h),abs(z))
    if M>12 and Lambda>=M*F(1,100) and -F(7,10)*M<=D<=F(3,4)*M:
        return -z,-h
    dom=h if abs(h)>abs(z) else z
    if M>12 and abs(h)!=abs(z) and D*dom>0 and abs(D)>=F(9,10)*M:
        return z,h
    return h,z
S=(-20,-15,-13,-12,-8,0,8,12,13,15,20)
for h,z,D,Lambda in product(S,S,range(-25,26),(0,1,3,99)):
    t=pair(h,z,D,Lambda)
    assert pair(*t,D,Lambda)==(h,z)
    assert max(map(abs,t))==max(abs(h),abs(z))
assert pair(0,20,14,99)==(-20,0)
assert pair(0,20,-14,99)==(-20,0)

# Product reindex still bijective when the pair *reads* the B orbit.
S2=(-30000,-13000,0,13000,30000)
for D in (-20000,0,20000):
    images=set()
    for h,z,r in product(S2,S2,range(n)):
        u=pair(h,z,D,invariant(r))
        shift=2*((abs(D)+abs(h)+2*abs(z))%64)
        out=(u[0],u[1],(r+shift)%n)
        images.add(out)
        hh,zz,b=out
        old=pair(hh,zz,D,invariant(b))
        back_shift=2*((abs(D)+abs(old[0])+2*abs(old[1]))%64)
        assert (*old,(b-back_shift)%n)==(h,z,r)
    assert len(images)==len(S2)**2*n
print("B-orbit invariant reindex, asymmetric reflection involutions, right matching and left gap checked exactly.")
assert F(7,4)**2 > 2
assert (A_bound:=F(3,7)) > F(3,5)*F(71,100)
assert (A_bound+2*F(71,100)*F(1,100))**2/3+(F(19,100)+F(1,100))**2<F(11,100)
for P in p:
    E=1-2*P
    A2=(1-P)**2/2
    c2=P**2/2
    am2=(1-P-2*E)**2/2
    cm2=(P-2*E)**2/2
    assert A2-c2+(cm2-am2)/3==E/3+2*E**2/3
print("Obvious symmetrization suppresses both saddles, with exact positive exponent gap.")
