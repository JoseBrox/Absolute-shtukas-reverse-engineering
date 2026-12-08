"""Exact arithmetic for multiplicative mirror-coordinate finite differences."""
from fractions import Fraction as Q
from math import comb, factorial, gcd


def val(n,p):
    n=abs(n); assert n
    v=0
    while n%p==0: v+=1; n//=p
    return v


def mul(a,b,N,M=None):
    z=[0]*N
    for i,x in enumerate(a[:N]):
        for j,y in enumerate(b[:N-i]): z[i+j]+=x*y
    return z if M is None else [x%M for x in z]


def inv(a,N,M=None):
    ai=1/a[0] if M is None else pow(a[0],-1,M)
    b=[ai]
    for i in range(1,N):
        x=-ai*sum(a[j]*b[i-j] for j in range(1,min(i+1,len(a))))
        b.append(x if M is None else x%M)
    return b


def power(a,k,N,M):
    if k<0: a=inv(a,N,M); k=-k
    b=[1]+[0]*(N-1)
    while k:
        if k&1: b=mul(b,a,N,M)
        a=mul(a,a,N,M); k//=2
    return b


def reduce(a,M): return [v.numerator*pow(v.denominator,-1,M)%M for v in a]


def main():
    # Stirling recurrence; verify denominator budget for arbitrary order.
    maxn=100; S=[[0]*(maxn+1) for _ in range(maxn+1)]; S[0][0]=1
    for n in range(1,maxn+1):
        for r in range(1,n+1): S[n][r]=r*S[n-1][r]+S[n-1][r-1]
    count=0
    for n in range(1,maxn+1):
        for r in range(1,n+1):
            v=Q(r*S[n][r],n)
            rhs=sum(Q(comb(n-1,k-1)*S[n-k][r-1],k) for k in range(1,n-r+2))
            assert v==rhs
            for p in (3,5,7,11):
                k=n-r+1; log=0
                while k>=p: k//=p; log+=1
                assert val(v.denominator,p)<=log
                count+=1
    print(f'{count} exact Stirling denominator checks.')
    # J from (log Q)'=A(s)/s, A=((1-s)F(s)^2)^(-1).
    N=12
    F=[Q(comb(2*n,n)**2,16**n) for n in range(N)]
    A=inv(mul([Q(1),Q(-1)],mul(F,F,N),N),N)
    J=[Q(1)]
    for n in range(1,N): J.append(sum(A[k]*J[n-k] for k in range(1,n+1))/n)
    assert all(v.denominator&(v.denominator-1)==0 for v in J)
    tests=0
    for p in (3,5,7,11):
        for r in sorted(set((1,2,p-1,p,p+1,2*p+1))):
            k=1
            scale=factorial(r-1)*p**(k*r); v=val(scale,p); M=p**(v+1)
            j=reduce(J,M); jinv=inv(j,N,M)
            U=[1]+[0]*(N-1)
            for i in range(r+1):
                a=1+i*p**k
                q=mul([x*pow(a,n+1,M)%M for n,x in enumerate(j)],jinv,N,M)
                U=mul(U,power(q,(-1)**(r-i)*comb(r,i),N,M),N,M)
            U[0]=(U[0]-1)%M
            assert all(x%p**v==0 for x in U)
            actual=[x//p**v*pow(scale//p**v,-1,p)%p for x in U]
            # s^r D^[r-1](A/s): coefficient at s^n is
            # A_n times binom(n-1,r-1), including n=0.
            desired=[(-1)**(r-1)] + [A[n]*comb(n-1,r-1) if n>=r else Q(0) for n in range(1,N)]
            assert actual==reduce(list(map(Q,desired)),p)
            tests+=1
    print(f'{tests} exact normalized mirror-stencil congruences, including orders above p.')


if __name__=='__main__':main()
