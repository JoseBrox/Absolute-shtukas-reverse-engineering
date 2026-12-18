#!/usr/bin/env python3
"""Exact controls for the PowerFreeValuesBoxes normal crossing and obstruction."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt


def primes(n):
    a = bytearray(b"\1")*(n+1)
    if n<2:
        return []
    a[:2] = b"\0\0"
    for p in range(2,isqrt(n)+1):
        if a[p]:
            a[p*p:n+1:p] = b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]


def mu_values(n):
    mu=[1]*(n+1)
    mu[0]=0
    for p in primes(n):
        for i in range(p,n+1,p):
            mu[i]=-mu[i]
        for i in range(p*p,n+1,p*p):
            mu[i]=0
    return mu


def ceil_ratio(n,d):
    return -((-n)//d)


def density(k,z,scale=10**36):
    lo=hi=scale
    for p in primes(z):
        num,den = p**(k+1)-(k+1)*p+k,p**(k+1)
        lo,hi = lo*num//den,ceil_ratio(hi*num,den)
    tail = Q(k+1,(k-1)*z**(k-1))
    return Q(lo,scale)-tail,Q(hi,scale)


def contraction(A,B):
    mu=mu_values(max(A,B))
    return sum(mu[d]*sum(mu[i]!=0 for i in range(d,A+1,d))*sum(mu[j]!=0 for j in range(d,B+1,d))
               for d in range(1,min(A,B)+1) if mu[d])


def root_count(p,k,c=0):
    q=p**k
    return sum(x*(y+c*x)%q==0 for x,y in product(range(q),repeat=2))


def local_h(k):
    return [(0,0,1)] + [(i,k-i,-1) for i in range(k+1)] + [(i,k+1-i,1) for i in range(1,k+1)]


def check_local():
    cases=0
    for p,k in product((2,3,5,7),(2,3,4)):
        if p**k>130:
            continue
        rho=(k+1)*p**k-k*p**(k-1)
        assert root_count(p,k)==rho
        for c in (-2,1,7,24):
            assert root_count(p,k,c)==rho
            cases+=1
        for i,j in product(range(k+4),repeat=2):
            assert sum(v for a,b,v in local_h(k) if a<=i and b<=j)==(i+j<k)
    return cases


def multiples(lo,hi,d):
    return hi//d-(lo-1)//d-int(lo<=0<=hi)


def h_count(k,I,J):
    X=max(abs(x) for x in I+J)
    h={(1,1):1}
    for p in primes(X):
        nxt={}
        for (u,v),w in h.items():
            for i,j,c in local_h(k):
                a,b=u*p**i,v*p**j
                if max(a,b)<=X:
                    nxt[(a,b)]=nxt.get((a,b),0)+w*c
        h=nxt
    return sum(w*multiples(*I,d)*multiples(*J,e) for (d,e),w in h.items())


def brute(k,I,J):
    X=max(abs(x) for x in I+J)
    bad=[p**k for p in primes(X) if p**k<=X**2]
    return sum(x*y!=0 and all(x*y%q for q in bad)
               for x,y in product(range(I[0],I[1]+1),range(J[0],J[1]+1)))


def crt(a,M,b,N):
    assert gcd(M,N)==1
    return a+M*((b-a)*pow(M,-1,N)%N),M*N


def obstruct(B,k,marked):
    slopes = [(a,b) for a,b in product(range(1,B+1),repeat=2) if gcd(a,b)==1]
    available=[p for p in primes(50000) if p>B and marked%p]
    shift,mod=0,marked
    assigned={}
    for (a,b),p in zip(slopes,available):
        q=p**k
        shift,mod=crt(shift,mod,-b*pow(a,-1,q)%q,q)
        assigned[(a,b)]=q
    assert len(assigned)==len(slopes) and 0<shift<mod and shift%marked==0
    for x,y in product(range(1,B+1),repeat=2):
        g=gcd(x,y)
        q=assigned[x//g,y//g]
        value=x*(y+shift*x)
        assert value>0 and value%q==0 and value%marked==x*y%marked
    return len(slopes),shift.bit_length()


if __name__=="__main__":
    print(f"PASS: {check_local()} prime-jet shear controls")
    cases=0
    for k,I,J in product((2,3,4),((-8,-2),(-5,5),(1,12),(15,29)),((-9,0),(-6,7),(4,16),(19,31))):
        assert h_count(k,I,J)==brute(k,I,J)
        cases+=1
    assert contraction(128,128)==h_count(2,(1,128),(1,128))==brute(2,(1,128),(1,128))==4663
    A,B=4096,6144
    n=contraction(A,B)
    assert n==7217385
    lo,hi=density(2,500000)
    obs=Q(n,A*B)
    assert Q(2867415,10**7)<lo<hi<Q(2867476,10**7)
    assert Q(45,10**6)<obs-hi<obs-lo<Q(52,10**6)<Q(1,19001)
    Bkill=12
    marked=2**8*3**5*5**3*7
    slopes,bits=obstruct(Bkill,2,marked)
    assert brute(2,(1,Bkill),(1,Bkill))>0 and lo>Q(1,4)
    # Equal-height pair with a genuine, certifiably k-free minus-shear.
    c,M=0,44100
    for (a,b),p in zip(((1,1),(1,2),(2,1)),(11,13,17)):
        c,M=crt(c,M,-b*pow(a,-1,p*p)%(p*p),p*p)
    assert c==34068043800
    assert all(x*(y+c*x)%q==0 for (x,y),q in
               zip(((1,1),(1,2),(2,1),(2,2)),(121,169,289,121)))
    good_minus=[abs(x*(y-c*x)) for x,y in ((1,1),(1,2),(2,1))]
    assert all(all(v%(p*p) for p in primes(isqrt(v))) for v in good_minus)
    assert 2*(2-c*2)%4==0
    print(f"PASS: {cases} independent signed/zero-boundary boxes, "
          f"{n} squarefree products in the {A}x{B} benchmark, density error < 1/19001")
    print(f"PASS: {Bkill}x{Bkill} genuine homogeneous shear kills every product; "
          f"{slopes} labelled prime-square slope witnesses, {bits}-bit shear, "
          f"unchanged jets modulo {marked}; explicit equal-height 2x2 outputs 0 vs 3")
