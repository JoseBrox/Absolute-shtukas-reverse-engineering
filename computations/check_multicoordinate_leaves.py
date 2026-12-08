#!/usr/bin/env python3
"""Exact formal identities and congruences for the multicoordinate leaf note."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, isqrt, prod


def mul(a,b,N,m=None):
    z=[0]*N
    for i,x in enumerate(a[:N]):
        if x:
            for j,y in enumerate(b[:N-i]):
                if y:
                    z[i+j]+=x*y
    return [x%m for x in z] if m else z


def inv(a,N,m=None):
    assert a[0]==1
    z=[1]+[0]*(N-1)
    for i in range(1,N):
        z[i]=-sum(a[j]*z[i-j] for j in range(1,min(i+1,len(a))))
        if m:
            z[i]%=m
    return z


def compose(a,b,N,m=None):
    assert b[0]==0
    z=[0]*N
    for x in reversed(a[:N]):
        z=mul(z,b,N,m)
        z[0]+=x
        if m:
            z[0]%=m
    return z


def subst(a,d,N):
    return [a[i//d] if i%d==0 and i//d<len(a) else 0 for i in range(N)]


def F(N,m=None):
    if m:
        return [comb(2*k,k)**2*pow(16,-k,m)%m for k in range(N)]
    return [Q(comb(2*k,k)**2,16**k) for k in range(N)]


def check_transformations():
    N=30
    f=F(N); g=mul(f,f,N)
    pfaff=[0]+[-1]*(N-1)
    assert mul(compose(g,pfaff,N),[1]*N,N)==g
    landen=[0]+[4*(-1)**(n-1)*n for n in range(1,N)]
    assert compose(g,landen,N)==mul([1,2,1],subst(g,2,N),N)
    print('Pfaff and Landen: exact through degree',N-1)


def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def pgcd(a,b,p):
    a,b=trim(a[:]),trim(b[:])
    while b:
        while a and len(a)>=len(b):
            c=a[-1]*pow(b[-1],-1,p)%p
            j=len(a)-len(b)
            for i,x in enumerate(b):
                a[i+j]=(a[i+j]-c*x)%p
            trim(a)
        a,b=b,a
    return a


def H(p):
    return [comb((p-1)//2,i)**2%p for i in range((p+1)//2)]


def check_lucas():
    primes=[p for p in range(3,102,2) if all(p%d for d in range(2,isqrt(p)+1))]
    count=0
    for p in primes:
        h=H(p); a=F(601,p)
        assert h==a[:len(h)] and not any(a[len(h):p])
        assert len(pgcd(h,[i*h[i]%p for i in range(1,len(h))],p))==1
        assert sum(h)%p and h[0]==1 and h[-1]==1
        for n in range(601):
            assert a[n]==a[n//p]*a[n%p]%p
            count+=1
    print('squarefree Hasse polynomials:',len(primes),'Lucas checks:',count)


def signed_divisors(S):
    return [(prod(d),(-1)**k) for k in range(len(S)+1) for d in combinations(S,k)]


def product_series(pairs,N,m):
    z=[1]+[0]*(N-1)
    for a,e in pairs:
        for _ in range(abs(e)):
            z=mul(z,a if e>0 else inv(a,N,m),N,m)
    return z


def check_dwork():
    N=180
    count=0
    for p in (3,5,7,11):
        for k in (1,2,3):
            m=p**k; f=F(N,m); fp=subst(f,p,N)
            tr=f[:min(N,p**k)]; prev=subst(f[:min(N,p**(k-1))],p,N)
            assert mul(f,prev,N,m)==mul(tr,fp,N,m)
            count+=1
    print('Dwork truncation congruences:',count,'through degree',N-1)


def check_mobius():
    N=55
    count=0
    for S in ((3,),(5,),(3,5),(3,7),(5,7),(3,5,7),(3,5,7,11)):
        for p in S:
            for m in (p,p*p):
                f=F(N,m); g=mul(f,f,N,m)
                base=product_series([(subst(g,d,N),e) for d,e in signed_divisors(S)],N,m)
                others=tuple(q for q in S if q!=p)
                u=mul(f,inv(subst(f,p,N),N,m),N,m)
                alt=product_series([(subst(u,d,N),2*e) for d,e in signed_divisors(others)],N,m)
                assert base==alt
                if m==p:
                    red=product_series([(subst(H(p),d,N),2*e) for d,e in signed_divisors(others)],N,p)
                    assert base==red
                count+=1
    print('Mobius product/prime-specific descriptions:',count,'through degree',N-1)


def coord(a,b,d,N,m):
    c=a+b; gam=a*b*c; beta=a*a+a*b+b*b
    t=[0]+[comb(d,k)%m if k<=d else 0 for k in range(1,N)]
    t2=mul(t,t,N,m); t3=mul(t2,t,N,m)
    den=[(int(i==0)-beta*t2[i]-gam*t3[i])%m for i in range(N)]
    return mul([2*gam*x%m for x in t3],inv(den,N,m),N,m)


def odd_support(n):
    out=[]
    for p in range(3,n+1,2):
        if n%p==0 and all(p%d for d in range(2,isqrt(p)+1)):
            out.append(p)
    return tuple(out)


def check_q_variant():
    N=40; count=0
    for a,b in ((1,2),(2,3),(3,4),(1,8),(5,7),(3,7)):
        for S in (odd_support(a*b*(a+b)),(3,5,11)):
            ds=signed_divisors(S)
            for p in S:
                g=mul(F(N,p),F(N,p),N,p); other=signed_divisors(tuple(q for q in S if q!=p))
                coords={d:coord(a,b,d,N,p) for d,e in ds}
                for d,e in other:
                    assert coords[p*d]==subst(coords[d],p,N)
                base=product_series([(compose(g,coords[d],N,p),e) for d,e in ds],N,p)
                red=product_series([(compose(H(p),coords[d],N,p),2*e) for d,e in other],N,p)
                assert base==red
                if a*b*(a+b)%p:
                    assert any(base[1:])  # nontrivial reduction at a selected good prime
                count+=1
    print('tuple-dependent q-coordinate reductions:',count,'through degree',N-1)


if __name__=='__main__':
    check_transformations()
    check_lucas()
    check_dwork()
    check_mobius()
    check_q_variant()
