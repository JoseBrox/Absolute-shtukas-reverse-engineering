#!/usr/bin/env python3
"""Exact finite controls for the cubic elliptic marking sample.

Checks polynomial, Hensel and valuation data, finite annihilator counts,
and rational inequalities for the analytic estimates; does not search
for Galois automorphisms or certify Glazer's measurement theory.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def f(x):
    return x*(x+1)*(x+4)

def fp(x):
    return 3*x*x+10*x+4

def v(n,p):
    if not n:
        raise ValueError("zero")
    n=F(n)
    a,b=n.numerator,n.denominator
    e=0
    while a%p==0:
        a//=p
        e+=1
    while b%p==0:
        b//=p
        e-=1
    return e

def disc_formula(a,b,c):
    return a*a*b*b-4*b*b*b-4*a*a*a*c-27*c*c+18*a*b*c

def det(a):
    if not a:
        return F(1)
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in a[1:]])
               for j,x in enumerate(a[0]))

def residue_data():
    y=F(5,7)
    a,b,c=F(5),F(4),-y*y
    discr=disc_formula(a,b,c)
    res=det([
        [F(1),a,b,c,F(0)],[F(0),F(1),a,b,c],
        [F(3),2*a,b,F(0),F(0)],[F(0),F(3),2*a,b,F(0)],
        [F(0),F(0),F(3),2*a,b],
    ])
    assert discr==-res==F(500369,49**2)
    assert isqrt(500369)**2!=500369
    assert [v(u,7) for u in (c,b,a,F(1))]==[-2,0,0,0]
    assert 0>F(-4,3) and 0>F(-2,3) # intermediate vertices above the slope
    def roots(p):
        return [i for i in range(p) if (49*f(i)-25)%p==0]
    assert roots(5)==[0,1,4]
    assert all(fp(r)%5 for r in roots(5))
    assert 1 in roots(3) and fp(1)%3
    assert roots(47)==[2,10,30]
    assert all(fp(r)%47 for r in roots(47))
    assert [pow(r,23,47) for r in roots(47)]==[1,46,46]
    assert v(y,5)==1 and v(y,7)==-1
    assert det([[2,1,0],[-2,-3,0],[0,0,1]])==-4
    norm_x=-c
    norm_l=27*(f(F(5,21))-y*y)
    assert norm_x==F(25,49) and norm_l==F(6845,343)
    assert f(F(1,10))<y*y<f(F(1,5))
    assert f(-4)<y*y<f(-3) and f(-1)<y*y
    return [discr.numerator,discr.denominator]

def conductor(d):
    return d if d%4==1 else 4*d

def rational_ann(n,e):
    if n%2:
        return all(x%n==0 for x in e)
    m=n//2
    if any(x%m for x in e):
        return False
    rad=1
    for p,x in zip((2,3,5),e):
        if x//m%2:
            rad*=p
    return n%conductor(rad)==0

def faithful_augmented_ann(n,a,b,c):
    # Separates the prime power conclusions proved from the local data.
    odd=n//(n&-n)
    dy=n//odd
    if any(x%odd for x in (a,b,c)):
        return False
    if dy==1:
        return True
    if a%dy or b%dy:
        return False
    return c%dy==0 or (12<=n and n%12==0 and c%(dy//2)==0)

def finite_counts():
    pairs=0
    for n in range(2,73):
        rat=faith=gen=0
        for m,l in product(range(n),repeat=2):
            pairs+=1
            # Rational t=-2/5 sample: W1=2, W2=216/25.
            rat+=rational_ann(n,(m+3*l,3*l,-2*l))
            # Cubic sample: W1=x, W2=3*l(line)^2/x.
            faith+=faithful_augmented_ann(n,m-l,2*l,l)
            if (2*m)%n or (4*l)%n:
                continue
            pic=(2*((2*m)//n)+(4*l)//n)%4==0
            if pic:
                gen+=rational_ann(n,(0,l,0))
        assert gen==faith==(2 if n%12==0 else 1)
        assert rat==2**(int(n%8==0)+int(n%12==0))
        phi=sum(gcd(i,n)==1 for i in range(n))
        assert (phi*n*n)%rat==0 and (3*phi*n*n)%faith==0
    return pairs

def bounds():
    assert F(11,10)*F(101,100)*F(401,400)-1<F(1,4)
    assert F(25,49)*F(5,4)<F(4,5)**2
    yprime=F(2,5)*(F(100,9)+F(100,109)+F(100,409))
    assert yprime<5 and yprime+3<8
    assert F(4,35)-F(8,100)>F(1,30)
    assert 16*30+F(100,9)<500
    assert F(79,21)>3
    assert 1+F(500,3)<168
    assert F(1,1000)/3<F(1,100)


def moving_samples():
    m0=25*3*47*29
    baseline=F(5,7)
    n=0
    def mod(x,p):
        x=F(x)
        return x.numerator*pow(x.denominator,-1,p)%p
    for target,k in product((F(7,10),F(5,7),F(18,25),F(37,50)),
                            range(26,37)):
        b=2**k
        a=round((target-baseline)*b/m0)
        y=baseline+F(m0*a,b)
        assert abs(y-target)<=F(m0,2*b)
        assert v(y,5)==1 and v(y,7)==-1
        assert all(mod(y,p)==mod(baseline,p) for p in (3,5,47,29))
        disc=disc_formula(F(5),F(4),-y*y)
        assert pow(mod(disc,29),14,29)==28
        assert f(F(1,10))<y*y<f(F(1,5))
        assert max(abs(y.numerator),y.denominator)<=7*b
        n+=1
    return n

if __name__=='__main__':
    print('discriminant numerator/denominator, all residue data:', residue_data())
    print('exact finite exponent-pair comparisons:', finite_counts())
    bounds()
    print('rational disk and Jacobian inequalities passed')
    print(f"moving faithful arc sample controls: {moving_samples()}")
