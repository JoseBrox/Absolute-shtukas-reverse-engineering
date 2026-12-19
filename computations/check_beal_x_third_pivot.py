"""Exact rational and finite support controls for the same-flag third pivot."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def vp(x,p):
    if not x:
        return float('inf')
    a,b=F(x).as_integer_ratio()
    v=0
    while a%p==0:
        a//=p
        v+=1
    while b%p==0:
        b//=p
        v-=1
    return v


def local(p,m,x):
    r,b=abs(m-x),min(x/2,m-x/2)
    n=m if x<=m else -m
    t=vp(n,p)
    bin2=n*(n-1)//2
    v1=r+t-1
    v2=r+vp(bin2+n*t,p)-2
    gate=min(0,2*v1,v2)
    expect=((min(0,2*r-2) if n%p==1 else min(0,r-2)) if t==0
            else (min(0,r-1) if t==1 else 0))
    assert gate==expect
    assert min(0,v1)+(min(0,v2) if v1>=0 else min(v1,v2-v1))==gate
    assert 2*b+min(0,v1)==min(x,m-int(m%p!=0),2*m-x)
    a=F(n,p**t)
    assert a*F(p)**(t-1)==F(n,p)
    assert -a*(t-1)*F(p)**(t-2)+F(bin2+n*t,p*p)==F(n*(n+1),2*p*p)
    return b,2*b+min(0,v1),3*b+gate


def hensel(f,df,a,p,H):
    m=p
    assert f(a)%p==0 and df(a)%p
    for _ in range(1,H):
        a+=m*((-f(a)//m)*pow(df(a),-1,p)%p)
        m*=p
    assert f(a)%m==0
    return a


if __name__=="__main__":
    count=0
    for p,m in product((5,7,11,13,17,19,23,29,31),range(3,241)):
        for r in [F(j,8) for j in range(min(8*m,48)+1)]+[F(m)]:
            L,R=local(p,m,m-r),local(p,m,m+r)
            assert L[:2]==R[:2]
            gap=max(0,min(r,2-r))
            assert L[2]-R[2]==(gap if m%p==1 else -gap if m%p==p-1 else 0)
            count+=2
        t=vp(m,p)
        corr=-2 if t==0 else -1 if t==1 else 0
        for n in (m,-m):
            assert min(0,2*(t-1),vp(n*(n-1)//2+n*t,p)-2)==corr
        assert local(p,m,F(m))[2]==F(3*m,2)+corr
    assert local(13,27,F(26))==(13,26,39)
    assert local(13,27,F(28))==(13,26,38)
    p=13; H=29; q=p**H
    i=hensel(lambda x:x*x+1,lambda x:2*x,5,p,H)
    zeta=hensel(lambda x:x*x+x+1,lambda x:2*x+1,3,p,H)
    for j in range(1,13):
        A=p**27*j
        t=hensel(lambda x:x**4-1+A,lambda x:4*x**3,8,p,H)
        r=i*(1+t)*pow(1-t,-1,q)%q
        U=hensel(lambda x:x**3-r,lambda x:3*x*x,1,p,H)
        s=(1-U)*pow(zeta-zeta*zeta*U,-1,q)%q
        assert s%p**27==0 and s//p**27%p==10*j%p
    for p in (5,7,11,13,17,19):
        for n in (*range(3,56),*range(-55,-2)):
            C=n*(n-1)//2
            for h in (1,2):
                q=p**h
                assert {(p*a+C*b)%q for a in range(q//p) for b in range(p)}==set(range(0,q,gcd(p,C)))
    print(count,"exact rational weight controls, Hensel contacts and cleared images passed")
