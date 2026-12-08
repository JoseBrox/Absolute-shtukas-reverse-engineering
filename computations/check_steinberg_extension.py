#!/usr/bin/env python3
"""Exact finite tests for the Steinberg/Heisenberg construction.
No computation of global field discriminants or proof of abc is intended.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt


def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))


def factors(n):
    p=2
    while p*p <= n:
        if n%p==0:
            k=0
            while n%p==0:
                n//=p; k+=1
            yield p,k
        p+=1
    if n>1:
        yield n,1


def check_local():
    count=independent=triples=0
    for a,b in product(range(1,41),repeat=2):
        if gcd(a,b)!=1 or a+b==2:
            continue
        c=a+b; triples+=1
        data=[(n,p,k) for n in (a,b,c) for p,k in factors(n)]
        for l in (3,5,7,11,13):
            # Exact Kummer independence sufficient test on the valuation matrix,
            # with the cyclotomic base ramification factor at l included.
            rows=[((l-1 if p==l else 1)*k*(int(n==a)-int(n==c)),
                   (l-1 if p==l else 1)*k*(int(n==b)-int(n==c)))
                  for n,p,k in data]
            # a=b cannot occur except (1,1), which is excluded.
            ind=any((x*w-y*z)%l for x,y in rows for z,w in rows)
            if ind: independent+=1
            for n,p,k in data:
                if p==l: continue
                e=1 if k%l==0 else l
                if n==a:
                    valuations=[[0]*l]
                elif n==b:
                    valuations=[[e*k if i==j else 0 for i in range(l)] for j in range(l)]
                else:
                    assert e*k%l==0
                    valuations=[[-e*k//l]*l]
                for vals in valuations:
                    assert sum(vals)==(0 if n==a else e*k if n==b else -e*k)
                    w=sum(i*v for i,v in enumerate(vals))
                    assert w%l==0
                    count+=1
    print('primitive triples:',triples,'independence-certified triple/prime pairs:',independent,
          'tame central valuation tests:',count)


def check_norm_and_shift():
    count=0
    for l,P in ((3,7),(5,31),(7,29),(11,67),(13,53)):
        assert prime(P) and (P-1)%l==0
        zeta=next(z for z in range(2,P) if pow(z,l,P)==1)
        for x in range(1,P):
            if pow(x,l,P)==1: continue
            fs=[(1-pow(zeta,i,P)*x)%P for i in range(l)]
            v=(1-pow(x,l,P))%P
            prod0=1; w=1; ws=1
            for i,f in enumerate(fs):
                prod0=prod0*f%P
                w=w*pow(f,i,P)%P
                ws=ws*pow(fs[(i+1)%l],i,P)%P
            assert prod0==v and ws*v%P==w*pow(fs[0],l,P)%P
            # Independence of zeta choice up to lth-power factor in the radicand.
            for k in range(1,l):
                inv=pow(k,-1,l)
                wk=1; mult=1
                for j in range(l):
                    exponent=inv*j%l
                    wk=wk*pow(fs[j],exponent,P)%P
                    mult=mult*pow(fs[j],(exponent-inv*j)//l,P)%P
                assert wk==pow(w,inv,P)*pow(mult,l,P)%P
                count+=1
    print('finite-field norm, shifted radicand and root-of-unity choice tests:',count)


def check_heisenberg():
    count=0
    for l in (3,5,7,11,13):
        def mul(g,h):
            a,b,c=g; d,e,f=h
            return ((a+d)%l,(b+e)%l,(c+f+a*e)%l)
        sigma=(1,0,0); tau=(0,1,0); kappa=(0,0,1)
        assert mul(sigma,tau)==mul(kappa,mul(tau,sigma))
        for a,b,c in product(range(l),repeat=3):
            g=(a,b,c); h=(0,0,0)
            for _ in range(l): h=mul(h,g)
            assert h==(0,0,0)
            assert mul(kappa,g)==mul(g,kappa)
            count+=1
    print('Heisenberg exponent and center checks:',count)


if __name__=='__main__':
    check_local(); check_norm_and_shift(); check_heisenberg()
