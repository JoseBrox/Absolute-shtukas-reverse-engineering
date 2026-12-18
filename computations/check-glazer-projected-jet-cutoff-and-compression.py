#!/usr/bin/env python3
"""Exact DVR projection, algebraic log jets, and Laurent compression tests."""

from fractions import Fraction as F
from itertools import product
from random import Random


def matvec(B,x,n):
    return tuple(sum(a*b for a,b in zip(row,x))%n for row in B)


def im(B,n):
    return {matvec(B,x,n) for x in product(range(n),repeat=len(B[0]))}


def test_cutoffs():
    """Directly solve all finite [A,R] equations, not by the pivot criterion."""
    rng=Random(25319)
    cases=0
    for k in range(1,4):
        m=2**k
        templates=[((2,0),((1,0),(0,0))),((2,1),((0,1),(0,0))),((0,0),((0,0),(0,0)))]
        templates += [(tuple(rng.randrange(3) for _ in range(2)),tuple(tuple(rng.randrange(5) for _ in range(2)) for _ in range(2))) for _ in range(24)]
        for e,B in templates:
            H=im(B,m) # L+2^k*M in the abstract Smith coordinates of M
            depth=[]
            for i in range(2):
                b=next(j for j in range(k+1) if tuple((2**j)%m if l==i else 0 for l in range(2)) in H)
                if b:
                    depth.append(e[i]+b)
            cutoff=max(k,*depth) if depth else k
            R=tuple(tuple(2**ei*b for b in row) for ei,row in zip(e,B))
            for n in range(k,k+max(e)+2):
                mod=2**n
                rhs=im(R,mod)
                actual={tuple(t%m for t in x) for x in product(range(mod),repeat=2)
                        if tuple(2**ei*t%mod for ei,t in zip(e,x)) in rhs}
                assert (actual==H)==(n>=cutoff)
                cases+=1
    return cases


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def m(x,y):
    a,b=x; c,d=y
    # phi**2=phi+1.
    return a*c+b*d,a*d+b*c+b*d


def scale(x,c):
    return tuple(c*a for a in x)


def inv(x):
    a,b=x
    conjugate=a+b,-b
    n,z=m(x,conjugate)
    assert n and not z
    return scale(conjugate,1/n)


def v2(x):
    if not x:
        return float('inf')
    x=F(x)
    val=lambda a:(abs(a)&-abs(a)).bit_length()-1
    return val(x.numerator)-val(x.denominator)


def val(x):
    return min(map(v2,x))


def test_relative_jets():
    one=(F(1),F(0))
    zero=(F(0),F(0))
    for r in range(1,19):
        W=(F(1),F(2**r,2**(2*r)+1))
        a=add(inv(W),scale(one,-1))
        assert val(W)==0 and val(a)==r
        # Ambient part is (dW/W-dZ, -dU); nuisance covectors
        # are dZ-dW and dU-lambda*dW. Apply the actual quotient.
        for lam in (zero,scale(a,-1)):
            annihilator=(one,one,lam)
            dot=lambda row:add(add(m(row[0],annihilator[0]),m(row[1],annihilator[1])),m(row[2],annihilator[2]))
            assert dot((scale(one,-1),one,zero))==zero
            assert dot((scale(lam,-1),zero,one))==zero
            image=(dot((inv(W),scale(one,-1),zero)),dot((zero,zero,scale(one,-1))))
            assert image==(a,scale(lam,-1))
        for k in range(1,6):
            assert val(a)+v2(2**(k-1))==r+k-1
            assert val(a)+v2(2**k)==r+k
    assert add(inv(one),scale(one,-1))==zero
    return 18


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def exterior(b):
    """Compute literal matrix coefficients of Glazer's two-term identity."""
    alpha=[(1,i) for i in range(b)]
    dim=2**b
    sig=lambda S,i:(-1)**((S&((1<<i)-1)).bit_count())
    epsilon=[(-1)**i for i in range(b)]
    weights=[(S.bit_count(),sum(i for i in range(b) if (S>>i)&1)) for S in range(dim)]
    addterm=lambda out,key,n:out.__setitem__(key,out.get(key,0)+n)
    for src in range(dim):
        out={}
        for i in range(b):
            for j in range(b):
                # C D L D^{-1}: create i, then contract j.
                if not (src>>i)&1:
                    tmp=src|(1<<i)
                    if (tmp>>j)&1:
                        addterm(out,(tmp^(1<<j),alpha[i]),sig(src,i)*sig(tmp,j)*epsilon[j])
                # D L D^{-1} C: contract j, then create i.
                if (src>>j)&1:
                    tmp=src^(1<<j)
                    if not (tmp>>i)&1:
                        addterm(out,(tmp|(1<<i),alpha[i]),sig(src,j)*sig(tmp,i)*epsilon[j])
        assert {p:n for p,n in out.items() if n}=={(src,a):eps for a,eps in zip(alpha,epsilon)}
    P={}
    for a in weights:
        addterm(P,a,1)
    for i in range(b):
        trace={}
        for S,a in enumerate(weights):
            if not (S>>i)&1:
                addterm(trace,a,1)
                addterm(trace,plus(a,alpha[i]),1)
        assert trace==P
    # The algebraic point has tau^(Q*Q)=2; shifted exponents are distinct
    # powers below that Eisenstein degree, so equality after evaluation is exact.
    B=1+max(max(a) for a in weights)
    Q=2*B+1
    exponents={(i+B)+Q*(j+B) for i,j in product(range(-B,B+1),repeat=2)}
    assert len(exponents)==Q**2 and min(exponents)==0 and max(exponents)<Q**2
    return dim


if __name__=='__main__':
    print('modular projection comparisons:',test_cutoffs(),'; quadratic relative jet pairs:',test_relative_jets(),
          '; exact exterior widths and independent algebraic power supports:',[exterior(b) for b in range(1,8)])
