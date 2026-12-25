#!/usr/bin/env python3
"""Exact endpoint and finite-module checks; fixtures are not W rank evidence."""
from fractions import Fraction as F
from itertools import product
from random import Random

kap = F(1,16)
def geom():
    count = 0
    for n, omega, lam in product((9,10,19), (F(1,100),F(1,9)),
                                 (F(1,257),F(1,129))):
        for theta in (-lam/256, F(0), lam/256):
            s = [(omega*i)/n for i in range(n+1)]
            L = [(-F(5,2)+z, kap*z) for z in s]
            R = [( F(5,2)+z,-kap*z) for z in s]
            def box(v):
                a=[q[0] for q in v]; t=[q[1] for q in v]
                return (min(a)+1-theta,max(a)-1+theta,
                        max(t)-1+theta,min(t)+1-theta)
            for i in range(n):
                h=box([L[i],R[i]]); g=box([R[i],L[i+1]])
                j=box([L[i+1],R[i+1]])
                left=box([L[i],R[i],L[i+1]])
                right=box([R[i],L[i+1],R[i+1]])
                full=box([L[i],R[i],L[i+1],R[i+1]])
                assert left==(*h[:2],j[2],h[3])
                assert right==j
                assert full==(h[0],j[1],j[2],j[3])
                assert h[0]<g[0]==j[0]<g[1]==h[1]<j[1]
                assert h[2]<g[2]==j[2]<j[3]<g[3]==h[3]
                if i+2 <= n:
                    assert box([R[i],L[i+1],R[i+1],L[i+2]]) == box([L[i+1],R[i+1],L[i+2]])
                count+=1
            for t in range(1,(n+1)//2):
                lu=(L[t][0],1-lam/2)
                rd=(R[n-t][0],-1+lam/2)
                left=box([lu,L[t],L[t+1]])
                right=box([L[t],L[t+1],rd])
                full=box([lu,L[t],L[t+1],rd])
                assert left[0]>left[1]
                assert right[0]==full[0] and right[1]==full[1]
                assert full[0]<-F(1,8)<F(1,8)<full[1]
                assert right[2]<-F(13,16)<-F(11,16)<right[3]
                assert -lam<full[2]<full[3]<lam
                count+=1
    assert (F(9,100)*F(39,8)-F(23,60)/64)>0
    return count

def alg():
    d=5
    zero=(0,)*d
    rng=Random(27026)
    def pi(x, ind):
        return tuple(v if i in ind else 0 for i,v in enumerate(x))
    def add(x,y):
        return tuple((a+b)%3 for a,b in zip(x,y))
    def sub(x,y):
        return tuple((a-b)%3 for a,b in zip(x,y))
    checks = strict = internal = external = 0
    for _ in range(128):
        basis=[]; spans=[{zero}]
        while len(basis)<4:
            v=tuple(rng.randrange(3) for _ in range(d))
            if v in spans[-1]:
                continue
            basis.append(v)
            spans.append({add(x,y) for x in spans[-1] for y in (zero,v,add(v,v))})
        SL,SR=spans[4],spans[3]
        L=(0,1); R=(1,2); O=(1,); B=(0,); H=(0,1,2)
        N={z for z in SL if pi(z,O)==zero}
        KL={z for z in SL if pi(z,L)==zero}
        KR={z for z in SR if pi(z,R)==zero}
        Kn={add(u,v) for u in KL for v in KR}
        all_left={pi(z,L) for z in SL}
        all_right={pi(z,R) for z in SR}
        possible={h for h in {pi(z,H) for z in product(range(3),repeat=d)}
                  if pi(h,L) in all_left and pi(h,R) in all_right}
        common={pi(z,H) for z in SR}
        assert common<=possible
        assert len(possible)*len(Kn)==len(common)*len(N)
        assert len({pi(z,B) for z in N})*len(Kn) == len({pi(z,B) for z in KR})*len(N)
        def term(z):
            return 0 if z in SR else (1 if sub(z,basis[-1]) in SR else 2)
        inner = N & SR
        KNin={add(u,v) for u in KL & SR for v in KR}
        assert len(N)*len(KNin)*len({term(z) for z in KL}) == len(Kn)*len(inner)*len({term(z) for z in N})
        strict += len(N)>len(Kn)
        internal += len(inner)>len(KNin)
        external += len({term(z) for z in N})>len({term(z) for z in KL})
        for h in possible:
            l=next(z for z in SL if pi(z,L)==pi(h,L))
            r=next(z for z in SR if pi(z,R)==pi(h,R))
            w=sub(l,r)
            assert w in N
            assert (w in Kn)==(h in common)
            checks+=1
    return checks,strict,internal,external

def flat():
    count=0
    for x,z,p,w in product(range(9),repeat=4):
        for u in (0,z-x):
            A,B,C,D,E,G=(3*u,x-z+u,-6*u,p,z+2*u,w-3*z)
            assert tuple(v%9 for v in (A+B+C+E,2*A+C+D,C+3*E+G)) == (x,p,w)
            count+=1
    return count

if __name__=="__main__":
    print("exact rational EX role/interval cases:",geom())
    print("F3 fiber checks, strict fixtures, internal, terminal:",*alg())
    print("literal row computations modulo 9:",flat())
    print("native positivity: existing AV/EN/EX separated original probe, not the fixtures")
