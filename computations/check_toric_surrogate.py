"""Exact bounded rational torus witnesses (no analytic numerical reduction)."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, factorial
from check_gaussian_same_fibre_height import (
    N, O, add, conj, inv_mod, mul, pi, pib, pw, rem, sc, sub, vp
)

def exp_real(x, n):
    return sum((x**j / factorial(j) for j in range(n+1)), Q(0))

def exp_complex(z, n):
    v = (Q(0), Q(0))
    for j in range(n+1):
        v = add(v, sc(Q(1, factorial(j)),pw(z,j)))
    return v

def divide(z,w):
    return sc(Q(1,N(w)),mul(z,conj(w)))

def pow_signed(z,k):
    return pw(z,k) if k>=0 else pw(divide(O,z),-k)

eps = Q(1,512)
wx, wy = 2, 6
for q in (1, 3, 10):
    D = ceil(8*5**(wx+1)/eps)
    if D%5==0:
        D+=1
    r0 = exp_real(Q(1,q),20)
    n0 = 5**wx
    R = n0 + 5**(wx+1)*round((D*r0-n0)/5**(wx+1))
    r = (Q(R,D),Q(0))
    assert vp((R,0),pi)==wx and D%5
    assert abs(r[0]-r0)<eps/2

    pi1 = pw(pi,wy+1)
    g0 = pw(pi,wy)
    g0 = add(g0, mul(pi1,rem(mul(sub(O,g0),inv_mod(pi1,pib)),pib)))
    ideal = mul(pi1,pib)
    M = ceil(8*5**((wy+3)//2)/eps)
    v0 = exp_complex((Q(0),Q(1,2*q)),20)
    a = divide(sub(sc(M,v0),g0),ideal)
    gamma = add(g0,mul(ideal,tuple(map(round,a))))
    assert vp(gamma,pi)==wy and vp(gamma,pib)==0
    s = divide(gamma,conj(gamma))
    assert N(s)==1
    assert N(sub(s,exp_complex((Q(0),Q(1,q)),20)))<(eps/2)**2

    w1,w2,w3 = pw(r,2),pw(s,3),mul(r,s)
    assert mul(pw(w1,3),pw(w2,2)) == pw(w3,6)
    assert divide(pw(w3,3),mul(w1,w2)) == r
    assert divide(mul(w1,w2),pw(w3,2)) == s

    # Every mixed label has its own residue window. Concrete pairs test
    # nonvanishing despite coefficient valuations and signed variables.
    vals = {(a,b):a*wx+b*wy for a,b in product(range(-1,2),repeat=2)}
    assert len(set(vals.values())) == 9
    for (a,b), (c,d) in product(vals, repeat=2):
        if (a,b)==(c,d):
            continue
        left=mul(pi,mul(pow_signed(r,a),pow_signed(s,b)))
        right=mul(pow_signed(r,c),pow_signed(s,d))
        assert left != right
print("Three exact split-prime, conjugation, and signed Laurent surrogate fixtures.")
