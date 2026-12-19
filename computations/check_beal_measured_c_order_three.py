#!/usr/bin/env python3
"""Actual primitive measured-C fixtures: simple roots and marked aliases."""
from itertools import product
from math import gcd
from sympy import symbols, expand, Poly

def field(p,m):
    d=len(p)-1; z=(0,)*d
    co=lambda n:(n%m,)+(0,)*(d-1)
    o=co(1)
    add=lambda a,b:tuple((x+y)%m for x,y in zip(a,b))
    sc=lambda n,a:tuple(n*x%m for x in a)
    def mul(a,b):
        r=[0]*(2*d-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):r[i+j]+=x*y
        for i in range(2*d-2,d-1,-1):
            for j in range(d):r[i-d+j]-=r[i]*p[j]
        return tuple(v%m for v in r[:d])
    def power(x,n):
        r=o
        while n:
            if n&1:r=mul(r,x)
            x=mul(x,x); n//=2
        return r
    def inv(x):
        assert any(t%3 for t in x)
        y=power(x,(m//3)**d*(3**d-1)-1)
        assert mul(x,y)==o
        return y
    def ev(xs,t):
        out=z
        for a in reversed(xs):out=add(mul(out,t),co(a))
        return out
    return co,z,add,sc,mul,power,inv,ev

n=5
def lift(f,seed,d):
    for j in range(1,n):
        step=3**j
        tests=[tuple(a+step*b for a,b in zip(seed,h)) for h in product(range(3),repeat=d)]
        out=[x for x in tests if f(x,step*3)==(0,)*d]
        assert len(out)==1
        seed=out[0]
    return seed

r,v,k,a,h=symbols('r v k a h')
zeta=(-1+r)/2; zeta2=(-1-r)/2
def rem(g):return Poly(expand(g),r).rem(Poly(r*r+3,r)).as_expr()
assert rem(r*(zeta-zeta2*v+2*(1-v))+3*(-zeta-zeta2*v))==0
f=(a*(2*h+1)*(h*h+h-2)-h*(h+1)).subs(h,-2-1/k)
assert expand(k**3*f+k*(2*k+1)*(k+1)+a*(3*k+2)*(3*k+1))==0
A=(-4,-31,27); B=(23,-31,54)
assert all((x-y)%27==0 for x,y in zip(A,B))
G=0
for tup,p,count in [(A,(1,0,1),2),(B,(2,2,0,1),3)]:
    A0,B0,C0=tup
    assert A0==B0+C0 and 0<abs(A0)<=min(abs(B0),abs(C0)) and gcd(gcd(A0,B0),C0)==1
    assert C0%27==0 and C0%81!=0
    d=len(p)-1; N=3**n
    residues=list(product(range(3),repeat=d))
    T=(0,1)+(0,)*(d-2)
    co,z,add,sc,mul,powr,inv,ev=field(p,N)
    sigT=lift(lambda x,m:field(p,m)[7](p,x),field(p,3)[5](T,3),d)
    sig=lambda x:ev(x,sigT)
    def fs(x,m):
        co,_,add,_,mul,*_=field(p,m)
        return add(mul(x,x),co(-(C0//27)*pow(B0,-1,m)))
    for a0 in residues:
        if fs(a0,3)!=z: continue
        a1=lift(fs,a0,d)
        def fk(x,m):
            co,_,add,sc,mul,*_=field(p,m)
            return add(mul(mul(x,add(sc(2,x),co(1))),add(x,co(1))),
                       mul(a1,mul(add(sc(3,x),co(2)),add(sc(3,x),co(1)))))
        seeds=[x for x in residues if fk(x,3)==z]
        assert len(seeds)==3
        ks=[lift(fk,x,d) for x in seeds]
        delta=lambda x:add(x,sc(-1,sig(x)))
        D=lambda x:sc(-1,mul(add(co(1),sc(2,x)),inv(add(co(1),sc(3,x)))))
        I=lambda x:sc(-1,mul(x,inv(add(co(1),sc(3,x)))))
        dist=lambda m:{tuple(k%m for k in delta(x)) for x in ks}
        assert len(dist(3))==1 and len(dist(9))==len(dist(N))==count
        assert dist(3)=={tuple(-2*x%3 for x in a1)}
        fixed=[x for x in ks if I(sig(x))==x]
        assert len(fixed)==(1 if count==2 else 0)
        if fixed:
            assert delta(fixed[0])==delta(D(fixed[0]))
            for gauge in (3,9):
                transform=lambda x:mul(x,inv(add(co(1),sc(-3*gauge,x))))
                ds=[delta(transform(x)) for x in ks]
                depth=2 if gauge==3 else 3
                for m,want in [(3**depth,2),(3**(depth+1),3)]:
                    assert len({tuple(t%m for t in x) for x in ds})==want
        for x in ks:
            assert D(x) in ks and D(D(D(x)))==x
            y=sig(x)
            numerator=mul(add(x,sc(-1,y)),add(add(x,y),sc(3,mul(x,y))))
            denominator=mul(add(co(1),sc(3,x)),add(co(1),sc(3,y)))
            assert mul(add(delta(D(x)),sc(-1,delta(x))),denominator)==sc(-3,numerator)
            G+=1
assert G==12 and 576==9*64
print(f'PASS: {G} exact long branches to depth {n}, deck, inversion and gauge-dependent aliases')
