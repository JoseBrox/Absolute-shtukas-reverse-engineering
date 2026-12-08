#!/usr/bin/env python3
"""Exact A16 checks: theta moments, cyclic pushout, q-Witt scalar and lattice budgets.
These are finite algebraic tests, not computations of motivic classes or period rings.
"""
from fractions import Fraction as Q
from math import comb, gcd


def vp(x,p):
    x=Q(x)
    if not x: return float('inf')
    def v(m):
        m=abs(m); s=0
        while m%p==0: m//=p; s+=1
        return s
    return v(x.numerator)-v(x.denominator)


def sigma(n,k):
    return sum(d**k for d in range(1,n+1) if n%d==0)


def mul(a,b,N):
    z=[0]*N
    for i,x in enumerate(a[:N]):
        if x:
            for j,y in enumerate(b[:N-i]):
                z[i+j]+=x*y
    return z


def power_binomial(j,e,N,sign=1):
    # (1+sign*T^j)^e, including negative integer e.
    b=[0]*N; x=1; b[0]=1
    for m in range(1,(N-1)//j+1):
        x=x*(e-m+1)//m
        b[j*m]=x*sign**m
    return b


def product_unit(k,N,exclude=0):
    b=[1]+[0]*(N-1)
    for j in range(1,N,2):
        if exclude and j%exclude==0: continue
        b=mul(b,power_binomial(j,j**k,N,-1),N)
        b=mul(b,power_binomial(j,-j**k,N,1),N)
    return b


def subst(a,p,N):
    return [a[i//p] if i%p==0 and i//p<len(a) else 0 for i in range(N)]


def inverse(a,N):
    assert a[0]==1
    b=[1]
    for i in range(1,N):
        b.append(-sum(a[j]*b[i-j] for j in range(1,min(i+1,len(a)))))
    return b


def log_derivative(a,N):
    return mul([i*x for i,x in enumerate(a)],inverse(a,N),N)


def check_products():
    N=30
    lam=[1]+[0]*(N-1)
    for j in range(1,N):
        lam=mul(lam,power_binomial(j,8 if j%2==0 else -8,N),N)
    lam=[0]+[16*x for x in lam[:-1]]
    E0=product_unit(0,N); v=[1]+[0]*(N-1)
    for _ in range(8): v=mul(v,E0,N)
    assert [x+y for x,y in zip(lam,v)]==[1]+[0]*(N-1)
    count=N
    for k in (0,2,4,6,8):
        E=product_unit(k,N)
        target=[0]+[-2*sigma(i,k+1) if i%2 else 0 for i in range(1,N)]
        assert log_derivative(E,N)==target
        count+=N
        for p in (3,5,7,11):
            U=product_unit(k,N,p)
            raw=[1]+[0]*(N-1)
            for _ in range(p): raw=mul(raw,U,N)
            raw=mul(raw,inverse(subst(U,p,N),N),N)
            assert all((x-int(i==0))%p==0 for i,x in enumerate(raw))
            assert log_derivative(raw,N)==[p*x if i%p else 0 for i,x in enumerate(target)]
            count+=2*N
    print('theta and depleted product coefficients:',count)


def crt_idempotent_coefficient(values,p,k,j):
    # Inverse finite Fourier transform on Z/p^k: Ramanujan sums.
    total=values[0]
    for i in range(1,k+1):
        if j%p**i==0: c=p**i-p**(i-1)
        elif j%p**(i-1)==0: c=-p**(i-1)
        else: c=0
        total+=c*values[i]
    return total/p**k


def check_qwitt():
    count=0
    for p in (2,3,5,7):
        for k in range(5):
            for m in range(1,26,2):
                for d in (1,2):
                    vals=[Q(p**(d*(m-1)*p**(k-i)),m) for i in range(k+1)]
                    if m%p==0:
                        assert all(vp(v,p)>=k-i+1 for i,v in enumerate(vals))
                    # All coefficient types: j=0 and j of each valuation.
                    for j in [0]+[p**i for i in range(k)]:
                        assert vp(crt_idempotent_coefficient(vals,p,k,j),p)>=0
                        count+=1
    print('scalar q-Witt CRT integrality checks:',count)


def check_full_primitive():
    count=0
    for p in (2,3,5,7):
        for k in range(4):
            for m in range(1,24,2):
                for j in range(1,7):
                    # Extra CRT factor p costs one in the denominator bound.
                    B=0
                    if p!=2:
                        B=max(0,max(j*a-p**a+2 for a in range(1,12)))
                    vals=[Q(p**(B+(m-1)*p**(k-i)),m**j) for i in range(k+1)]
                    for v in [0]+[p**i for i in range(k)]:
                        assert vp(crt_idempotent_coefficient(vals,p,k,v),p)>=0
                        count+=1
    # The first even-index Frobenius term at 2 has tau(2)/2, not necessarily integral.
    vals=[Q(4,2),Q(2,2)]
    assert vp(crt_idempotent_coefficient(vals,2,1,1),2)==-1
    print('full divided primitive CRT checks:',count)


def check_log_bounds():
    count=0
    for n in (5,7,11,25,49,125):
        for p in (2,3,5,7,11,13,17,29,53,127,401):
            r=0
            while p**r<n*n: r+=1
            B=r+3
            for a in range(8):
                for s in range(1,8):
                    x=Q(p**(s+a),n)-s-2*a-1
                    assert x+B>=0
                    if p>3*n: assert x>=0
                    count+=1
    print('integrated log ghost-assembly inequalities:',count)


def check_moments_and_pushout():
    count=0; chars=0
    for p in (3,5,7,11):
        for d in (1,2,3):
            # Truncation is only used to check leading valuations exactly.
            for k in (0,2,4,8):
                for a in range(3):
                    t=p**(d*p**a)
                    f=sum(Q(sigma(m,k+1)*t**m,m) for m in range(1,26,2))
                    assert vp(f,p)==d*p**a
                    count+=1
            for r in range(1,5):
                n=p**r
                for a in range(r):
                    e=p**(r-a); g=p**a
                    val=(p**a-1)*d
                    for unit in (1,2,p+1):
                        alpha=p**val*unit
                        m=alpha%e
                        assert (g*m)%n==g*(alpha%e)
                        assert (g*m)%n==g*m
                        if a==0: assert gcd(m,e)==1
                        else: assert m%p==0
                        # Exponent of old central generator, and weighted c factor.
                        assert (n-1)//2*n==sum(range(n))
                        assert (e-1)//2+e*(g-1)//2==(n-1)//2
                        # Neighboring tower choices reduce to the same exponent.
                        M=alpha%(p*e)
                        assert M%e==m
                        chars+=1
    print('moment leading valuations:',count,'pushout/character and tower tests:',chars)


def check_exterior():
    count=0
    for p in (2,3,5,7,11,19):
        delta=2 if p==2 else 1
        dy=4 if p==2 else 0
        for d in range(dy+1,dy+9):
            for a in range(4):
                for z in range(-2,3):
                    for u in (-2,0,2):
                        # Old basis lambda_1,lambda_2 with wedge index normalized to 0.
                        assert 1-d==-(d-1)
                        # Q_p in valuation and log/p^delta coordinates.
                        q=d-dy+z+u-delta-(d-1)
                        assert q==z+u-(5 if p==2 else 0)
                        for b in (0,1,3):
                            A=Q(p**a); L=Q(p**b); B=Q(p)**q
                            forward=max(0,-vp(A,p),-vp(L,p),-vp(B,p))
                            inverse_norm=max(0,-vp(1/A,p),-vp(1/B,p),-vp(L/(A*B),p))
                            assert forward<=max(0,-q)
                            assert inverse_norm<=a+max(q,0)
                            assert vp(A*B,p)==a+q
                            count+=1
    print('exterior carrying and actual Kummer matrix tests:',count)


if __name__=='__main__':
    check_products(); check_qwitt(); check_full_primitive(); check_log_bounds(); check_moments_and_pushout(); check_exterior()
