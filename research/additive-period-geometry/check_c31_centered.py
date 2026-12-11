from fractions import Fraction
from math import comb

B = [Fraction(1)]
for j in range(1, 13):
    B.append(-sum(comb(j+1,i)*B[i] for i in range(j))/(j+1))

def res(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

def primes(n):
    return [p for p in range(3,n+1,2) if all(p%d for d in range(2,int(p**.5)+1))]

n=c2=c4=0
for p in primes(97):
    for r in range(1,min(10,p-3)+1):
        m=p**(r+1)
        for k in range(2,p-r,2):
            H=lambda s:sum(pow(a,-s,m) for a in range(1,p))%m
            S=lambda s:sum(pow(a,-s,m) for a in range(1,p,2))%m
            a=sum((-1)**i*comb(k+i-1,i)*p**i*res(B[i],m)*H(k+i) for i in range(r+1))%m
            b=(pow(2,k+1,m)*sum(comb(k+i-1,i)*(2*p)**i*res((Fraction(2)**(1-i)-1)*B[i],m)*S(k+i) for i in range(0,r+1,2)))%m
            assert a==b,(p,k,r)
            n+=1
            if r in (1,2) and k+2<p-1:
                assert b==pow(2,k+1,m)*S(k)%m
                c2+=1
            if r in (3,4) and k+r<p-1:
                assert b==pow(2,k+1,m)*(S(k)-k*(k+1)*p*p*pow(6,-1,m)*S(k+2))%m
                c4+=1
assert (n,c2,c4)==(4488,940,918)
print(n,c2,c4)
