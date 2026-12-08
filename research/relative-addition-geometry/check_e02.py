"""Finite exact checks for RA10--RA15. Python 3, stdlib only."""
from itertools import product
from math import comb, gcd

def mul(f, g):
    h = {}
    for i, a in f.items():
        for j, b in g.items():
            m = tuple(x+y for x,y in zip(i,j))
            h[m] = h.get(m, 0) + a*b
    return {m:a for m,a in h.items() if a}

def add(f,g,sgn=1):
    h = f.copy()
    for m,b in g.items():
        h[m] = h.get(m,0)+sgn*b
    return {m:a for m,a in h.items() if a}

def power(f,n):
    h={(0,0,0):1}
    for _ in range(n): h=mul(h,f)
    return h

a={(1,0,0):1}; e0={(0,1,0):1}; e1={(0,0,1):1}
er=add(e1,e0,-1)

def action(f,chi,c0,c1):
    A={(1,0,0):chi}
    E0=add(e0,{(1,0,0):c0})
    E1=add(e1,{(1,0,0):c1})
    h={}
    for (l,i,j),coeff in f.items():
        t=mul(mul(power(A,l),power(E0,i)),power(E1,j))
        h=add(h,{m:b*coeff for m,b in t.items()})
    return h

def delta(f,g):
    h=add(action(f,*g),f,-1)
    assert all(l>=1 for l,i,j in h)
    return {(l-1,i,j):b for (l,i,j),b in h.items()}

assert [gcd(*(comb(d,j) for j in range(1,d))) for d in (2,3,4)] == [2,3,2]
assert gcd(*(comb(4,j) for j in range(1,4))) == 2
assert sum(5-l for l in range(5)) == 15
assert sum(3-l for l in range(3)) == 6

f=power(er,5)
checks=0
for chi,c0,c1 in product((1,2,5,-1), range(-2,3),range(-2,3)):
    g=(chi,c0,c1)
    d=delta(f,g)
    top={m:b for m,b in d.items() if m[0]==0}
    want={m:5*(c1-c0)*b for m,b in power(er,4).items() if c1!=c0}
    assert top==want
    for ch2,d0,d1 in product((1,3),range(-1,2),range(-1,2)):
        h=(ch2,d0,d1); gh=(chi*ch2,c0+chi*d0,c1+chi*d1)
        gd={m:chi*b for m,b in action(delta(f,h),*g).items()}
        assert delta(f,gh)==add(d,gd)
        checks+=1

def valuation(a,p,M):
    a%=M
    if not a: return None
    n=0
    while a%p==0: a//=p; n+=1
    return n

families=0
for p in (13,17,29,37,41):
    s=p*(p-1)
    for d in range(2,31):
        M=p**(d+5)
        for u,want in ((1,d+1),(1+p,2)):
            a=p**d*u; b=2*a+1; c=3*a+1
            assert gcd(a,c)==1 and 0<2*a<c
            U=u*pow(c,-1,M)%M; V=b*pow(c,-1,M)%M
            Y=(p**d*pow(U,1+s,M)+pow(V,1+s,M))%M
            assert Y%p==1
            rho=pow(U,s,M)*pow(Y,-1,M)%M
            assert valuation(rho-1,p,M)==want
            assert valuation(rho*rho-1,p,M)==want
            families+=1
print({'cocycle_checks':checks,'family_checks':families,'carrying_rank_assertions':4})
