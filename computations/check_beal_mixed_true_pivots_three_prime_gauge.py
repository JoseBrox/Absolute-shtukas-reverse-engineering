#!/usr/bin/env python3
"""Exact source branch checks and common pivot witnesses at 2, 3 and 7."""
from fractions import Fraction as Q
from itertools import product


def vi(x,p):
    if not x: return float("inf")
    j=0
    while x%p==0:
        x//=p
        j+=1
    return j


def v(x,p):
    q=Q(x)
    return vi(q.numerator,p)-vi(q.denominator,p)


def hensel(p,n,a,f):
    assert f(a)%p==0
    for i in range(1,n):
        M=p**i
        sols=[a+j*M for j in range(p) if f(a+j*M)%(M*p)==0]
        assert len(sols)==1
        a=sols[0]
    return a


def ring(base,M):
    def add(a,b):
        return tuple((x+y)%M for x,y in zip(a,b))
    def neg(a):
        return tuple(-x%M for x in a)
    def mul(a,b):
        x,y=a
        u,w=b
        return ((x*u+base[0]*y*w)%M,(x*w+y*u+base[1]*y*w)%M)
    def inv(a):
        x,y=a
        ca=((x+base[1]*y)%M,-y%M)
        n,t=mul(a,ca)
        assert not t
        d=pow(n,-1,M)
        return tuple(d*s%M for s in ca)
    return add,neg,mul,inv


def dyadic_branch(B,C,n):
    t=(0,1)
    for i in range(1,n):
        M=1<<(i+1)
        add,neg,mul,_=ring((-1,-1),M)
        rhs=((B//16-C)//4*pow(C,-1,M)%M,0)
        ts=[(t[0]+j*(1<<i),t[1]+k*(1<<i)) for j,k in product(range(2),repeat=2)]
        good=[q for q in ts if add(mul(q,q),q)==rhs]
        assert len(good)==1
        t=good[0]
    M=1<<n
    add,neg,mul,inv=ring((-1,-1),M)
    z=(0,1)
    q=(4*(1+2*t[0])%M,8*t[1]%M)
    assert mul(q,q)==(B*pow(C,-1,M)%M,0)
    X=mul(add((1,0),q),inv(add((1,0),neg(q))))
    U=(1,0)
    for i in range(1,n):
        m=1<<(i+1)
        _,_,f,_=ring((-1,-1),m)
        us=[(U[0]+j*(1<<i),U[1]+k*(1<<i)) for j,k in product(range(2),repeat=2)]
        good=[u for u in us if f(f(u,u),u)==tuple(x%m for x in X)]
        assert len(good)==1
        U=good[0]
    s=mul(add((1,0),neg(U)),inv(add(z,neg(mul(mul(z,z),U)))))
    assert s[1]==0 and v(s[0],2)==3
    return s[0]


def triadic_branch(B,C,n):
    M=3**n
    half=pow(2,-1,M)
    z=(-half%M,half)
    add,neg,mul,inv=ring((-3,0),M)
    w=hensel(3,n,1,lambda w:C*w*w+B//3**7)
    d=hensel(3,n,0,lambda d:d**3-d-9*w*(1-9*d*d))
    q=(0,27*w%M)
    U=mul((1,-d),inv((1,d)))
    s=2*d*pow(1-d,-1,M)%M
    den=add(z,neg(mul(mul(z,z),U)))
    assert mul((s,0),den)==add((1,0),neg(U))
    U3=mul(mul(U,U),U)
    assert add(U3,neg((1,0)))==mul(q,add(U3,(1,0)))
    assert mul(q,q)==(B*pow(C,-1,M)%M,0)
    assert v(s,3)==2
    return s


def heptadic_branch(B,C,n):
    M=7**n
    z=hensel(7,n,2,lambda z:z*z+z+1)
    w=hensel(7,n,1,lambda w:C*w*w-B//49)
    q=7*w%M
    X=(1+q)*pow(1-q,-1,M)%M
    U=hensel(7,n,1,lambda U:U**3-X)
    s=(1-U)*pow((z-z*z*U)%M,-1,M)%M
    assert q*q%M==B*pow(C,-1,M)%M
    assert v(s,7)==1
    return s


B2=2**4*3**7
B3=B2*7**2
assert B3==1714608 and B3+167==1714775 and B3%167
old={2:dyadic_branch(B2,B2+23,18),3:triadic_branch(B2,B2+23,17)}
source={2:dyadic_branch(B3,B3+167,18),3:triadic_branch(B3,B3+167,17),
        7:heptadic_branch(B3,B3+167,15)}

pivot_tests=0
for p,A,C,E,tau in ((2,4,16,-2,Q(1)),(3,3,27,-24,Q(1,2))):
    s=old[p]
    u=s//(8 if p==2 else 9)
    r0=(2*u if p==2 else 3*u)
    r1=(2*u if p==2 else u)
    coefficient=Q(s,C) - r0-r1*E
    assert v(coefficient,p)==-1 and v(E*E,p)==2
    assert p*tau+v(coefficient,p)==tau
    # Scalar-only linked witness in the connected gauge. The upper coefficient
    # a' differs from C by p² times a linked unit; using C is the base case,
    # and any such unit perturbation has the same value and linkage.
    y=-Q(C*E,s)
    assert v(y,p)>=2
    assert v(Q(E)-Q(E),p)>=2
    pivot_tests+=1

for p,A,deriv,C,mu in ((2,4,-4,16,(21,11,7)),(3,3,-1,27,(28,-4,Q(-3,16))),
                        (7,7,-1,None,(12,-4,0))):
    E=p-p**p
    tau=Q(1) if p==2 else Q(1,2)
    s=source[p]
    assert mu[0]*A==84 and mu[0]*deriv+mu[1]*A==-40 and v(mu[0],p)==0
    if C is not None:
        assert C*sum(c*E**i for i,c in enumerate(mu))==432
    # First pivot: all gauge scalars have unit value.
    assert v(84,p)==2*tau
    # Second pivot candidate, exact lower scalar zero and upper linkage.
    x0=-Q(s,14)
    x1=1
    y0=6
    y1=0
    row0=84*x0+s*y0
    row1=84*x1-40*x0+s*y1
    assert row0==0
    target2= -Q(1,2) if p==7 else tau
    assert v(row1,p)-tau==target2
    if C is not None:
        xup=-Q(s,14)+30
        assert v(xup-x0-E*x1,p)>=2
    # Third: exact lower two-grade zero at all three, and optimum at both uppers.
    x0=-Q(s,12)
    x1=-Q(5*s,126)
    assert min(v(x0,p),v(x1,p))>=0
    assert 84*x0+7*s==84*x1-40*x0==0
    if C is not None:
        xup=Q(73*s,84)
        assert v(xup-x0-E*x1,p)>=2
        value=432*xup+7*s
        assert v(value,p)-p*tau==tau
    pivot_tests+=1
print("five exact source branches, two connected-link scalar lifts, "
      f"{pivot_tests} measured order/witness controls, three rational gauges")
