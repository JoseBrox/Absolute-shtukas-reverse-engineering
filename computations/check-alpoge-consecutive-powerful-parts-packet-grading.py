#!/usr/bin/env python3
"""Exact consecutive-block radical packets, sharp constants, and flat/peaked controls."""

from itertools import product
from math import factorial, isqrt, prod


def vp(n,p):
    assert n>0
    v=0
    while n%p==0:
        v+=1
        n//=p
    return v


def factor(n):
    assert n>0
    ans={}
    d=2
    while d*d<=n:
        if n%d==0:
            ans[d]=vp(n,d)
            n//=d**ans[d]
        d=3 if d==2 else d+2
    if n>1:
        ans[n]=1
    return ans


def prange(k):
    return [p for p in range(2,k+1) if all(p%a for a in range(2,isqrt(p)+1))]


def floor_power_sum(k,p,start):
    s=0
    q=p**start
    while q<=k:
        s+=k//q
        q*=p
    return s


def data(n,k):
    xs=list(range(n+1,n+k+1))
    factors=[factor(x) for x in xs]
    primes=set(p for f in factors for p in f)
    PP=prod(p**e for f in factors for p,e in f.items() if e>=2)
    rad=prod(primes)
    single_rad=prod(p for f in factors for p in f)
    P=prod(xs)
    return P,PP,rad,single_rad,{p:[f.get(p,0) for f in factors] for p in primes}


def marked_quotient(moduli):
    max_mod=max(moduli)
    queue=set(product(*(range(m) for m in moduli)))
    count=0
    while queue:
        v=next(iter(queue))
        orbit={tuple((a+t)%m for a,m in zip(v,moduli)) for t in range(max_mod)}
        assert len(orbit)==max_mod and orbit<=queue
        queue-=orbit
        count+=1
    return count


def exact_blocks():
    count=cosets=0
    for k in range(1,9):
        cut=prod(p**(2*max(0,k//p-1)+floor_power_sum(k,p,3)) for p in prange(k))
        for n in range(1,121):
            P,PP,R,SR,vs=data(n,k)
            actual=prod(p**(2*(sum(e>0 for e in v)-1)+sum(max(0,e-2) for e in v)) for p,v in vs.items())
            assert P*P==actual*PP*R*R and actual%cut==0
            overlap=prod(p**max(0,sum(e>0 for e in v)-1) for p,v in vs.items())
            assert SR==overlap*R
            all_hid=1
            for p,v in vs.items():
                steps=[max(0,sum(e>=j for e in v)-1) for j in range(1,max(v)+1)]
                assert sum(steps)==sum(v)-max(v)
                all_hid*=p**sum(steps)
                for H in range(1,min(3,max(v))+1):
                    capped=[min(H,e) for e in v]
                    moduli=[p**e for e in capped]
                    D=p**sum(steps[:H])
                    assert D==prod(moduli)//max(moduli)
                    if k<=5 and prod(moduli)<=512:
                        assert marked_quotient(moduli)==D
                        cosets+=1
            assert P%all_hid==0 and factorial(k-1)%all_hid==0
            count+=1
    return count,cosets


def simultaneous_sharp():
    for k in range(2,27):
        n=factorial(k)**2-1
        for p in prange(k-1):
            levels=[vp(n+i,p) for i in range(1,k+1)]
            for j in range(1,max(levels)+1):
                assert max(0,sum(v>=j for v in levels)-1)==(k-1)//p**j
    return 25


def packet_examples():
    examples=[]
    for k,Y in ((2,3),(4,7),(5,7)):
        M=1
        for p in prange(Y):
            q=p
            while q<=k:
                q*=p
            M*=q
        prime=next(q for q in range(M+1,100*M+1,M) if all(q%j for j in range(2,isqrt(q)+1)))
        peak=prime**2-1
        reference=data(0,k)
        for flat in range(peak,2*peak+1,M):
            D=data(flat,k)
            if D[1]==reference[1]:
                break
        else:
            raise AssertionError('flat finite control not found')
        P,PP,R,SR,vs=data(peak,k)
        F,FP,FR,FSR,fvs=D
        assert peak%M==flat%M==0 and peak<=flat<=2*peak
        cutoff=prod(p**(2*max(0,k//p-1)+floor_power_sum(k,p,3)) for p in prange(k))
        assert F**2==cutoff*FP*FR**2
        assert PP>=peak+1 and R<=prime*(peak+k)**(k-1)
        assert F//FR==factorial(k)//reference[2]
        for p in set(vs)|set(fvs):
            u=vs.get(p,[0]*k); v=fvs.get(p,[0]*k)
            if p<=Y:
                assert u==v
            for j in range(1,max(u+v)+1):
                assert max(0,sum(e>=j for e in u)-1)==max(0,sum(e>=j for e in v)-1)
        examples.append((k,M,prime,peak,flat,PP,FP))
    return examples


if __name__=='__main__':
    print('actual blocks and enumerated coset quotients:',exact_blocks(),'; simultaneous maxima:',simultaneous_sharp(),
          '; same-record (k,M,prime,peak n,flat n,peak P2,flat P2):',packet_examples())
