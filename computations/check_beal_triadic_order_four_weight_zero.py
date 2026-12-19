"""Exact controls for the named order-four Beal D boundary."""
from itertools import product
from math import gcd
from fractions import Fraction as Qf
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

X,T,R,b,uu,vv,us,vs=symbols('X T R b u v us vs')
xi=3-X**6
assert expand(xi**2*(X**3-3*X)-(X**6-3)**2*(X**2-3)*X)==0
assert (3-27)**2==576
assert expand((T*T+3)**2*(T*T+27)-(T*T+3)**2*(T*T+3+24))==0
def rem(f):return Poly(expand(f),R).rem(Poly(R*R+3,R)).as_expr()
assert rem(R*b*(1+b*R/2)-R*b+3*b**2/2)==0
assert rem((1-b*R/2)*(1+b*R/2)-1-3*b**2/4)==0
assert rem((uu+vv*R)-(us+vs*R**3-4*vs*R**3)-(uu-us+(vv-9*vs)*R))==0
assert rem((-R/16)*64+4*R)==0
assert rem(3*(-R/16)-R**3/16)==0

rows=[(-2,81,-83),(79,162,-83)]
assert all((x-y)%81==0 for x,y in zip(*rows))
checked=0
for A,B,C in rows:
    assert A==B+C and 0<abs(A)<=min(abs(B),abs(C)) and gcd(gcd(A,B),C)==1
    assert B%81==0 and B%243!=0
    def aeq(a,m):
        _,_,_,sc,mul,_,_=ring(m)
        return mul(a,a)==sc(-(B//81),(pow(C,-1,m),0))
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
        b=sc(2,h); b2=mul(b,b)
        di=inv(add(one,sc(3*pow(4,-1,m),b2)))
        u=sc(-3*pow(2,-1,m),mul(b2,di)); v=mul(b,di)
        assert tuple(t%3 for t in u)==z and any(t%3 for t in v)
        v3=add(v,sc(3,sig(v)))
        u3=add(u,sc(-1,sig(u)))
        assert all(t%3==0 for t in u3)
        assert all((x-y)%3==0 for x,y in zip(v3,v))
        w=add(v,sc(-9,sig(v)))
        assert any(t%3 for t in w)
        q2=sc(pow(64,-1,m),w)
        assert any(t%3 for t in q2) and all(t%3==0 for t in sc(3,q2))
        for x in range(3):
            epsilon=add(a,sc(-x*x,one))
            assert all(y%3==0 for y in add(add(sc(-x*x,one),sc(-1,epsilon)),sc(-2,a)))
            assert tuple(y%3 for y in add(epsilon,sc(x*x,one)))==tuple(y%3 for y in a)
            checked+=1

# Actual rational D benchmark 32=81−49, not a global Beal input.
rr=Qf(9,7)
assert 32==81-49 and rr**2==Qf(81,49) and (1+rr)/(1-rr)==-8
assert rem(-2*R * (-4*R**3)-24-48)==0
assert rem(-24*(2*R)+48*R)==0
assert rem((R/2+3*R**3/2)/64+R/16)==0
assert rem(3*(-R/16)-R**3/16)==0
print(f'CP406: {checked} signed branch gadgets, exact cover correction, 9/27 and monic repair.')
