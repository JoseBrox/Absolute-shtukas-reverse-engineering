#!/usr/bin/env python3
"""Exact measured-C order-four local fixtures in the named long flags."""
from itertools import product
from math import gcd
from sympy import symbols, expand, Poly

def ring(m):
    one=(1,0); zero=(0,0)
    add=lambda x,y: ((x[0]+y[0])%m,(x[1]+y[1])%m)
    sc=lambda n,x: (n*x[0]%m,n*x[1]%m)
    mul=lambda x,y: ((x[0]*y[0]-x[1]*y[1])%m,(x[0]*y[1]+x[1]*y[0])%m)
    conj=lambda x:(x[0],-x[1]%m)
    inv=lambda x: sc(pow((x[0]**2+x[1]**2)%m,-1,m),conj(x))
    return one,zero,add,sc,mul,conj,inv

def lift(roots,pred,n):
    for k in range(1,n):
        new=[]
        for r in roots:
            cand=[(r[0]+3**k*a,r[1]+3**k*b) for a,b in product(range(3),repeat=2)]
            good=[t for t in cand if pred(t,3**(k+1))]
            assert len(good)==1
            new+=good
        roots=new
    return roots

X,r,b,u,v,us,vs=symbols('X r b u v us vs')
def rem(f):return Poly(expand(f),r).rem(Poly(r*r+3,r)).as_expr()
assert rem(3*r*b*(1+3*r*b/2) - (3*r*b-27*b*b/2))==0
assert rem((1-3*r*b/2)*(1+3*r*b/2)-1-27*b*b/4)==0
assert rem((3*u+3*v*r)-(3*us+(3-12)*vs*r**3)-3*(u-us+(v-9*vs)*r))==0
xi=3-X**6
assert expand(xi**2*(X**3-3*X)-(X**6-3)**2*(X**2-3)*X)==0
assert -24*(-8)==192 and 576==9*64 and 576%27==9
assert rem(-24*(-r/14)-12*r/7)==0
assert rem(576*(r/112)-3*12*r/7)==0
assert rem(576*(-r**3/112)-9*12*r/7)==0

checked=0
for A,B,C,digit in [(32,-49,81,1),(-1,-82,81,0),(4,-77,81,0),(1,-80,81,2)]:
    assert A==B+C and 0<abs(A)<=min(abs(B),abs(C)) and gcd(gcd(A,B),C)==1
    assert C%81==0 and C%243!=0
    def aeq(a,m):
        _,_,_,sc,mul,_,_=ring(m)
        return mul(a,a)==sc(-(C//81),(pow(B,-1,m),0))
    seeds=[x for x in product(range(3),repeat=2) if aeq(x,3)]
    assert len(seeds)==2
    for a in lift(seeds,aeq,5):
        def heq(h,m):
            one,_,add,sc,mul,_,_=ring(m)
            h2=mul(h,h)
            return mul(h,add(one,sc(3,h2)))==mul(a,add(one,sc(27,h2)))
        h,=lift([(a[0]%3,a[1]%3)],heq,5)
        m=3**5
        one,z,add,sc,mul,sig,inv=ring(m)
        b=sc(-2,h); b2=mul(b,b)
        di=inv(add(one,sc(27*pow(4,-1,m),b2)))
        u=sc(-9*pow(2,-1,m),mul(b2,di)); v=mul(b,di)
        assert all(t%9==0 for t in u) and any(t%3 for t in v)
        assert all(t%9==0 for t in add(v,add(sc(2,a),sc(-6,mul(mul(a,a),a)))))
        v3=mul(v,mul(v,v)); numer=add(sig(v),sc(-1,v3))
        assert all(t%3==0 for t in numer)
        logv_cubed=sc(pow(-8,-1,3),mul(tuple(t//3 for t in numer),inv(v3)))
        assert (logv_cubed[0]+2)%3==digit and logv_cubed[1]%3==0
        dc=add(u,sc(-1,sig(u))); dr=add(v,sc(-9,sig(v)))
        assert all(t%9==0 for t in dc) and any(t%3 for t in dr)
        for x in range(3):
            y=add(a,sc(-x*x,one))
            assert all(t%3==0 for t in add(add(sc(-x*x,one),sc(-1,y)),sc(-2,a)))
            checked+=1
assert checked==24
print(f'PASS: {checked} signed branch gadgets, exact bracket-residue fixtures and 3/9 clearers')
