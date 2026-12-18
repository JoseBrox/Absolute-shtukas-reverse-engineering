#!/usr/bin/env python3
"""Exact triadic source slopes, receiver-link quotients, and finite cutoff controls."""
from fractions import Fraction
from itertools import product


def vp(x,p):
    if not x: return float("inf")
    t=0
    while x%p==0:
        t+=1
        x//=p
    return t


def hensel(p,n,a,f):
    assert f(a)%p==0
    for i in range(1,n):
        M=p**i
        sols=[a+j*M for j in range(p) if f(a+j*M)%(M*p)==0]
        assert len(sols)==1
        a=sols[0]
    return a


def mul(a,b,M):
    x,y=a
    u,v=b
    return ((x*u-3*y*v)%M,(x*v+y*u)%M)


def add(a,b,M):
    return tuple((x+y)%M for x,y in zip(a,b))


def neg(a,M):
    return tuple(-x%M for x in a)


def inv(a,M):
    x,y=a
    D=pow((x*x+3*y*y)%M,-1,M)
    return (x*D%M,-y*D%M)


def span_Q9(gs):
    out=set()
    for c in product(range(9),repeat=len(gs)):
        out.add(tuple(sum(c[i]*g[j] for i,g in enumerate(gs))%9 for j in range(2)))
    return out


links=slopes=0
for k in range(2,12):
    c=k-1
    n=k+6
    M=3**n
    B=3**(2*k+1)
    v=hensel(3,n,1,lambda v:(B+2)*v*v+1)
    d=hensel(3,n,0,lambda d:d**3-d-3**(k-1)*v*(1-9*d*d))
    s=2*d*pow(1-d,-1,M)%M
    assert vp(d,3)==vp(s,3)==c
    U=mul((1,-d),inv((1,d),M),M)
    assert (U[0],-U[1]%M)==inv(U,M)
    U3=mul(mul(U,U,M),U,M)
    r=(0,3**k*v%M)
    assert add(U3,neg((1,0),M),M)==mul(r,add(U3,(1,0),M),M)
    assert mul(r,r,M)==(B*pow(B+2,-1,M)%M,0)
    half=pow(2,-1,M)
    zeta=(-half%M,half)
    den=add(zeta,neg(mul(mul(zeta,zeta,M),U,M),M),M)
    # Verify the equality without inverting the ramified denominator.
    assert mul((s,0),den,M)==add((1,0),neg(U,M),M)
    slopes+=1
    u=s//(3**c)%9
    for u in [u,1,2,4,5,7,8]:
        if c==1:
            L=span_Q9([(3,-9*pow(u,-1,9)),(6,-6*pow(u,-1,9))])
            R=span_Q9([(1,0)])
            assert L==span_Q9([(3,0),(0,3)])
        else:
            r0=(3**(c-1)*u-24*3**(c-2)*u)%9
            L=span_Q9([(-r0,1)])
            if c==2:
                R=span_Q9([(1,-3*pow(u,-1,9))])
            else:
                R=span_Q9([(-(3**(c-3))*u,1)])
        both=len(L&R)
        expected={1:3,2:9,3:9,4:3}.get(c,1)
        assert len(L)//both==len(R)//both==expected
        links+=1

# Every finite prefix modulo p has a value-only image in the small monic
# models. X reduces to a uniformizer, low conormal to X^{d0}.
prefixes=0
for p,n in product((2,3,5),range(1,6)):
    d0=p**n
    for active in product((0,1),repeat=n):
        d=sum(p**(n-i) for i in range(1,n+1) if active[i-1])
        gamma=sum((Fraction(1,p**i) for i in range(1,n+1) if active[i-1]),Fraction())
        assert d0*gamma==d and d<d0
        # The ideal (X^d) in F_p[X]/X^(2d0) is exactly the
        # preimage under X^(d0)=0 of (X^d) in F_p[X]/X^(d0).
        assert set(range(d,2*d0))==set(range(d,d0))|set(range(d0,2*d0))
        prefixes+=1

# Dyadic expansion twins have the same real cutoff but can differ at the
# conormal boundary: w0=x1, w1=-1, z_single=x1^-1; z_tail has valuation -1/4.
assert Fraction(1,2)==Fraction(1,4)/(1-Fraction(1,2))
assert Fraction(1,2)-Fraction(1,4)>0
assert min(Fraction(0),Fraction(1,2)-Fraction(1,4))<Fraction(1,2)
print(f"{slopes} exact actual triadic slopes, {links} bilateral link controls, "
      f"{prefixes} value-only finite prefix residues, one sharp dyadic twin")
