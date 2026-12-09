"""Exact scalar checks for RA141--148 (standard library only).
No elliptic period, prismatic, or global cohomology computation.
"""
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod


def fac(n):
    out = {}
    q = 2
    while q*q <= n:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
        q += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def vp(n, p):
    if n == 0:
        return 10**9
    n = abs(n); d = 0
    while n % p == 0:
        n //= p; d += 1
    return d


def log_mod(u, p, N=16):
    # Frobenius power approximation, error >= N on the principal domain.
    if not u:
        raise ValueError('zero')
    u = Fraction(u)
    t, b = u.numerator, u.denominator
    t //= p**vp(t,p); b //= p**vp(b,p)
    n = N+2
    k = (p-1)*p**n if p != 2 else p**n
    M = p**(N+n)
    v = t*pow(b,-1,M) % M
    z = (pow(v,k,M)-1) % M
    assert z % p**n == 0
    return (z//p**n * pow(p-1 if p != 2 else 1,-1,p**N)) % p**N


def triple_test(C=160):
    nt = nl = nd = 0
    fs = {i: fac(i) for i in range(2,C+1)}
    for c in range(5,C+1):
        for a in range(2,(c+1)//2):
            b = c-a
            if gcd(a,b)!=1: continue
            n=(a,b,c); F=[fs[i] for i in n]; g=[gcd(*d.values()) for d in F]
            ex=[z*d for z,f in zip((a,b,-c),F) for d in f.values()]
            m=gcd(*ex)
            assert m == gcd(a*g[0],b*g[1],c*g[2])
            assert prod(g)%(m*m)==0 and gcd(c,m)==gcd(c,g[0],g[1])
            w=(a+2*b,-2*a-b,a-b); G=gcd(*w)
            assert G==gcd(3,b-a) and sum(w)==0 and sum(i*j for i,j in zip(w,(a,b,-c)))==0
            W=[v//G for v in w]
            vals=[Fraction(z,t) for z,t in zip(W,g)]
            den=lcm(*(v.denominator for v in vals))
            assert gcd(*(int(v*den) for v in vals))==1
            assert den==lcm(*(t//gcd(t,z) for t,z in zip(g,W)))
            nt+=1
            for i,f in enumerate(F):
                for p,d in f.items():
                    L=[log_mod(t,p) for t in n]
                    D=(a*L[0]+b*L[1]-c*L[2]) % p**16
                    if p!=2 or d>=2: want=d
                    else:
                        # signed A+B=C with even A and odd B,C
                        A,B=(a,b) if i==0 else ((b,a) if i==1 else (-c,a))
                        want=2*vp(2*B+A,2)-2
                    assert vp(D,p)==want,(a,b,c,p,D,want)
                    eps=2 if p==2 else 1
                    # local entropy coordinate: valuation component and log/p^eps
                    valorder=d+vp(d,p) if i!=2 else vp(d,p)
                    order=min(valorder,want-(d if i==2 else 0)-eps)
                    expected=(d-eps if i!=2 else -eps) if p!=2 or d>=2 else ((0 if want==2 else 1) if i!=2 else (-1 if want==2 else 0))
                    assert order==expected
                    nl+=1
            for p in (2,3,5,7,11,13):
                if c%p==0: continue
                L=[log_mod(t,p,4) for t in n]
                eps=2 if p==2 else 1
                H=(a*L[0]+b*L[1]-c*L[2])*pow(c,-1,p**4)%p**4
                assert H%p**eps==0
                if p!=2:
                    x=a*pow(c,-1,p*p)%(p*p)
                    r=lambda u:(pow(u,p-1,p)*((u-u**p)//p))%p
                else:
                    x=a*pow(c,-1,8)%8
                    r=lambda u:(u**4*(u*u-1)//8)%2
                assert H//p**eps%p==(r(x)+r(1-x))%p
                nd+=1
    return nt,nl,nd


def sieve(N):
    v=bytearray(b'\x01')*(N+1); v[:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if v[i]: v[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return [i for i in range(2,N+1) if v[i]]


def digit(q,p):
    if q==p: return 0
    if p==2: return ((q*q-1)//8)%2
    return -((pow(q,p-1,p*p)-1)//p)%p


def frame_test(N=100000):
    P=sieve(N); chosen={}
    for p in P:
        q=next(q for q in P if digit(q,p))
        chosen[p]=q
    Q=sorted(set(chosen.values())); rows=[]; rem=set(P)
    assert len(Q)<=12  # only for this finite check, not a theorem
    while rem:
        best=max(product((0,1),repeat=len(Q)),key=lambda e:sum(bool(sum(z*digit(q,p) for z,q in zip(e,Q))%p) for p in rem))
        row=prod(q**z for z,q in zip(best,Q)); rows.append(row)
        nxt={p for p in rem if sum(z*digit(q,p) for z,q in zip(best,Q))%p==0}
        assert 2*len(nxt)<=len(rem); rem=nxt
    for p in P:
        assert any(log_mod(u,p,4)%(p**(3 if p==2 else 2))!=0 for u in rows)
    return len(P),Q,rows,max(chosen.values())


def bregman_test():
    count=0
    for p in (2,3,5,7,11,13):
        for d in range(1,4):
            x=Fraction(p**d,1+p**d)
            for al in range(2 if p in (2,3) else 1,5):
                # signed close pair; keep y nonpuncture, p-integral, y/x principal
                y=x*(1+p**al); A=y/x; B=(1-y)/(1-x)
                if not B: continue
                N=18; M=p**N; yy=y.numerator*pow(y.denominator,-1,M)%M
                U=pow(A.numerator*pow(A.denominator,-1,M)%M,yy,M)*pow(B.numerator*pow(B.denominator,-1,M)%M,(1-yy)%M,M)%M
                b=(yy*log_mod(A,p,N)+(1-yy)*log_mod(B,p,N))%M
                assert log_mod(U,p,N)==b
                assert vp(b,p)==d+2*al-(p==2)
                count+=1
    return count


def heisenberg_test():
    # Integral doubled-center transform; check the group law polynomially.
    ct=0
    for a,b in product(range(1,6),repeat=2):
        c=a+b
        def f(u,v,w): return (a*u+b*v,u-v,-2*c*w+a*u*u-b*v*v+2*b*u*v)
        for u,v,r,s in product(range(-2,3),repeat=4):
            w,t=3,-1
            L=f(u+r,v+s,w+t+u*s)
            x,y,z=f(u,v,w); X,Y,Z=f(r,s,t)
            assert L==(x+X,y+Y,z+Z+2*x*Y)
            ct+=1
    return ct


def triangular_test():
    ct=0
    for p in (3,5,7,11,13,17):
        N=p*p
        vec=[(1,z) for z in range(N)]+[(p*z,1) for z in range(p)]
        hist=[0,0,0]
        for a,b in vec:
            j=min(2,vp(b,p)); hist[j]+=1
            assert N//gcd(N,b)==p**(2-j)
            assert sum(k*b%N==0 for k in range(N))==p**j
            ct+=1
        assert hist==[p*p,p-1,1]
    return ct

if __name__=='__main__':
    print('primitive triples, contact orders, corrected residues',triple_test())
    print('prime frames: tested primes, selected primes, compressed rows, largest witness',frame_test())
    print('Bregman principal-unit tests',bregman_test())
    print('Heisenberg group-law tests',heisenberg_test())
    print('triangular cyclic subgroups',triangular_test())
