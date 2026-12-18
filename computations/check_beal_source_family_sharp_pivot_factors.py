#!/usr/bin/env python3
"""Exact arithmetic of scalable source families and the actual dyadic last pivot."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd,prod


def vp(x,p):
    x=Q(x)
    if not x: return float("inf")
    a,b=x.numerator,x.denominator
    e=0
    while a%p==0: a//=p; e+=1
    while b%p==0: b//=p; e-=1
    return e


def crt(conditions):
    x,n=0,1
    for a,m in conditions:
        assert gcd(n,m)==1
        x+=n*((a-x)*pow(n,-1,m)%m)
        n*=m
    return x


def hensel(p,n,a,f):
    assert f(a)%p==0
    for i in range(1,n):
        M=p**i
        sols=[a+j*M for j in range(p) if f(a+j*M)%(M*p)==0]
        assert len(sols)==1
        a=sols[0]
    return a


def ring(p,M):
    def add(a,b): return ((a[0]+b[0])%M,(a[1]+b[1])%M)
    def neg(a): return (-a[0]%M,-a[1]%M)
    def mul(a,b):
        x,y=a
        u,w=b
        return ((x*u-3*y*w)%M,(x*w+y*u)%M)
    def inv(a):
        x,y=a
        D=pow((x*x+3*y*y)%M,-1,M)
        return (x*D%M,-y*D%M)
    return add,neg,mul,inv


def q_branch(p,B,C,n=6):
    M=p**n
    eta=(B//(p*p))*pow(C,-1,M)%M
    if p%3==1:
        z=hensel(p,n,next(z for z in range(p) if (z*z+z+1)%p==0),lambda z:z*z+z+1)
        w=hensel(p,n,next(w for w in range(p) if (w*w-eta)%p==0),lambda w:w*w-eta)
        r=p*w%M
        T=(1+r)*pow(1-r,-1,M)%M
        U=hensel(p,n,1,lambda U:U**3-T)
        s=(1-U)*pow((z-z*z*U)%M,-1,M)%M
        assert r*r%M==B*pow(C,-1,M)%M
    else:
        eta=(-eta*pow(3,-1,M))%M
        w=hensel(p,n,next(w for w in range(p) if (w*w-eta)%p==0),lambda w:w*w-eta)
        add,neg,mul,inv=ring(p,M)
        half=pow(2,-1,M)
        z=(-half%M,half)
        r=(0,p*w%M)
        T=mul(add((1,0),r),inv(add((1,0),neg(r))))
        U=(1,0)
        for i in range(1,n):
            old=p**i
            mod=p*old
            _,_,mm,_=ring(p,mod)
            sols=[(U[0]+i*old,U[1]+j*old)
                  for i in range(p) for j in range(p)
                  if mm(mm((U[0]+i*old,U[1]+j*old),(U[0]+i*old,U[1]+j*old)),
                        (U[0]+i*old,U[1]+j*old))==tuple(t%mod for t in T)]
            assert len(sols)==1
            U=sols[0]
        ss=mul(add((1,0),neg(U)),inv(add(z,neg(mul(mul(z,z),U)))))
        assert ss[1]==0
        s=ss[0]
        assert mul(r,r)==(B*pow(C,-1,M)%M,0)
    assert vp(s,p)==1
    return s


sets=branches=gauges=0
for count in range(4):
    for S in combinations((5,7,11,13,17,19),count):
        Qprod=prod(S)
        Bbase=2**4*3**7*Qprod**2
        eta={p:1 if p%3==1 else next(q for q in range(1,p) if pow(q,(p-1)//2,p)==p-1) for p in S}
        aux=23
        a=crt([(7,8),(2,3),(aux,aux**2)]
              +[((Bbase//p**2)*pow(eta[p],-1,p),p) for p in S])
        M=1+6*Qprod*a
        B=Bbase*M*M
        C=B+a
        assert gcd(B,a)==1 and B>=a and vp(a,aux)==1
        assert (B//16)*pow(C,-1,8)%8==5
        assert (B//3**7)*pow(C,-1,3)%3==2
        D=crt([(-12*Qprod,8),(-Qprod,9)]+[(-12*(Qprod//p),p) for p in S])
        slopes={2:8,3:9}
        for p in S:
            slopes[p]=q_branch(p,B,C)
            branches+=1
        for p in (2,3)+S:
            tau=Q(1) if p==2 else Q(1,2)
            s=slopes[p]
            a0=4 if p==2 else p
            a1=-4 if p==2 else -1
            m=Q(12*Qprod,a0)
            d=Q(D-m*a1,a0)
            E=p-p**p
            assert vp(m,p)==0 and vp(d,p)>=0
            assert m*a0==12*Qprod and m*a1+d*a0==D
            if p in (2,3):
                orig_up=16 if p==2 else 27
                h=Q(432*Qprod,orig_up)
                z=Q(h-m-d*E,E*E)
                assert vp(h,p)==0 and vp(z,p)>=0
            x0=-Q(s,2*Qprod)
            assert 12*Qprod*x0+6*s==0
            x1=1
            f1=D*x0+12*Qprod*x1
            assert vp(f1,p)-tau==(tau if p in (2,3) else Q(-1,2))
            if p in (2,3):
                assert vp(x0+30-(x0+E*x1),p)>=2
            x0=-Q(s,12)
            x1=Q(D*s,144*Qprod)
            assert min(vp(x0,p),vp(x1,p))>=0
            assert 12*Qprod*x0+Qprod*s==D*x0+12*Qprod*x1==0
            if p in (2,3):
                xup=-Q(s*(Qprod+2*D),12*Qprod)
                assert vp(xup-(x0+E*x1),p)>=2 and vp(xup,p)==1
                assert vp(432*Qprod*xup+Qprod*s,p)-p*tau==tau
            gauges+=1
        sets+=1

# Actual genuine triple: exact middle solution and last measured coefficients,
# for each odd unit residue representative.  Then check the lower jet of f1.
for u in range(1,32,2):
    middle=Q(u,2)-2*u*(1-2)
    assert middle==Q(5*u,2)
    z_to_y=-4/middle
    assert z_to_y==-Q(8,5*u)
    last=Q(u,32)-2*u*(1-14)
    z_coeff=196+last*z_to_y
    w_coeff=2*last
    assert (z_coeff,w_coeff)==(Q(3087,20),Q(833*u,16))
    assert 4+vp(z_coeff,2)==2 and 4+vp(w_coeff,2)==0
    # (sqrt2 - xi/(2 sqrt2))^2 = 2-xi; first jet needs sqrt2.
    a=(Q(0),Q(1))
    b=(Q(0),Q(-1,4))
    def m(x,y):
        return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    assert m(a,a)==(Q(2),Q(0)) and tuple(2*z for z in m(a,b))==(Q(-1),Q(0))
    assert min(Q(3),Q(1,2))==Q(1,2)
print(f"{sets} actual source parameter sets; {branches} exact extra-prime Hensel branches; "
      f"{gauges} rational gauge/witness controls; 16 exact dyadic last-pivot calculations")
