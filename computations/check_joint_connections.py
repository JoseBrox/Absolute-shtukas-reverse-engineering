#!/usr/bin/env python3
"""Finite exact tests of multi-log congruences and the normalized cubic trial."""
from fractions import Fraction as Q
from math import comb, gcd
from random import Random
import sympy as S


def vp(a, p):
    if not a:
        return float('inf')
    a = Q(a)
    def v(n):
        n = abs(n); k = 0
        while n % p == 0:
            n //= p; k += 1
        return k
    return v(a.numerator)-v(a.denominator)


def log_unit(a, N):
    # a[0]=1; log(a)'=a'/a, coefficients via exact recursion.
    deriv = [(i+1)*a[i+1] if i+1 < len(a) else 0 for i in range(N)]
    q = []
    for i in range(N):
        q.append(deriv[i]-sum(a[j]*q[i-j] for j in range(1, min(i+1, len(a)))))
    return [Q(0)]+[Q(q[i],i+1) for i in range(N)]


def check_multilog():
    rng = Random(712); count = 0
    for p in (3,5,7,11,13,17,19,23,29,31):
        for _ in range(24):
            a = [1]+[rng.randint(-8,8) for _ in range(8)]
            L = log_unit(a, 8*p)
            for j in range(1,9):
                assert vp(p*L[p*j]-L[j], p) >= 1
                count += 1
    print('exact multi-log Frobenius coefficient checks:', count)


def check_cubic():
    z = S.symbols('z'); f = z*(z+2)**3/(1+2*z)**3; g = z**3*(z+2)/(1+2*z)
    s = f**3/256; R = (1+2*z)/(z+2)
    assert S.cancel(g/s-256*R**8) == 0
    assert S.cancel(S.diff(g/s,z).subs(z,0)-12) == 0
    assert S.factor(f-1) == (z-1)**3*(z+1)/(2*z+1)**3
    assert S.factor(g-1) == (z-1)*(z+1)**3/(2*z+1)
    num, den = S.fraction(S.factor(S.diff(f,z)))
    assert S.factor(num/(2*(z+2)**2*(z-1)**2)) == 1
    num, den = S.fraction(S.cancel(s-1))
    assert S.degree(num,z) == 12 and S.degree(S.gcd(num,S.diff(num,z)),z) == 0
    assert not any(num.subs(z,v) == 0 for v in (0,-2,S.Rational(-1,2),1,-1))
    ds=(1,2,4)
    counts=[2+4*d for d in ds]+[2+14*d for d in ds]
    assert len(set(counts))==6
    # Distinct reduced bad sets for orders prime to p.  For scaled arguments
    # 16*z^d=1 the polynomials are squarefree and have different degrees.
    count=0
    for p in (3,5,7,11,13,17,19,23):
        for d in range(1,13):
            if d%p==0: continue
            P=S.Poly(16*z**d-1,z,modulus=p)
            assert P.degree()==d and S.gcd(P,P.diff()).degree()==0
            count+=1
    P=S.Poly(1,z)
    for d in ds:
        P=S.lcm(P,S.Poly(z**(2*d)-1,z))
    assert P==S.Poly(z**8-1,z)
    eps=Q(1,32)
    assert -1+8*eps<Q(-1,2) and -1+5*eps<-3*eps
    assert Q(1,1)/(Q(4,1)/eps+Q(8,1)/eps)==Q(1,384)
    print('cubic identity, singular-locus and collar tests; reduced squarefree sets:', count)


def check_derivations():
    f,v=S.symbols('f v',nonzero=True)
    B=S.Matrix([[f,0],[v,1/f]])
    N=S.Matrix([[0,1],[0,0]])
    assert (B*N*B.inv()-S.Matrix([[-f*v,f*f],[-v*v,f*v]])).applyfunc(S.simplify)==S.zeros(2)
    # Three distinct conjugates of the nilpotent span sl2.
    rows=[[-a*b,a*a,-b*b] for a,b in ((1,0),(1,1),(1,-1))]
    assert S.Matrix(rows).det()!=0
    print('exact conjugate-nilpotent spanning identity: passed')


if __name__ == '__main__':
    check_multilog(); check_cubic(); check_derivations()
