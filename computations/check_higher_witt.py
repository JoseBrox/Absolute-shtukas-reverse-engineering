"""Exact checks of higher-jet index and odd-prime Witt carries."""
from math import comb, gcd

def valuation(n,p):
    if n == 0: return float('inf')
    n=abs(n); k=0
    while n%p==0: k+=1; n//=p
    return k

def image_length(p,e,N):
    # Smith elimination modulo p**e; length of the image.
    if N == 0: return 0
    m=p**e
    A=[[comb(m,i-j+1)%m if 0<=i-j<m else 0 for j in range(N)] for i in range(N)]
    total=0
    for k in range(N):
        s,i,j=min((valuation(A[i][j],p),i,j) for i in range(k,N) for j in range(k,N))
        if s>=e: break
        A[k],A[i]=A[i],A[k]
        for row in A: row[k],row[j]=row[j],row[k]
        t=p**s; inv=pow(A[k][k]//t,-1,m)
        A[k]=[(x*inv)%m for x in A[k]]
        for i in range(k+1,N):
            assert A[i][k]%t==0
            q=A[i][k]//t
            for j in range(k,N): A[i][j]=(A[i][j]-q*A[k][j])%m
        total+=e-s
    return total

def main():
    cases=0
    for p,e in [(2,1),(3,1),(5,1),(7,1),(2,2),(3,2),(2,3)]:
        d=p**e-1
        prev=0
        for N in range(1,e*d+4):
            z=image_length(p,e,N)
            assert prev<=z<=prev+e
            if e==1: assert z==max(0,N-p+1)
            if N>=e*d: assert z==e*(N-d)
            prev=z; cases+=1
    checks=balanced=0
    for c in range(2,61):
        for a in range(1,c):
            b=c-a
            if gcd(a,b)!=1: continue
            for p in (3,5,7):
                w=[]
                for r in range(1,4):
                    P=p**r
                    q=a**P+b**P-c**P-sum(p**i*d**(p**(r-i)) for i,d in enumerate(w,1))
                    assert q%p**r==0
                    v=q//p**r; w.append(v)
                    if (a*b*c)%p==0:
                        n=next(n for n in (a,b,c) if n%p==0)
                        sign=1 if n==c else -1
                        assert valuation(v,p)==valuation(n,p)
                        assert (v-sign*n)%(p**(valuation(n,p)+1))==0
                        checks+=1
                    if 3*a>=c and 3*b>=c:
                        assert v<0 and 24*p**r*(-v)>=13*c**P and p**r*(-v)<=c**P
                        balanced+=1
    print(f'{cases} higher-layer index checks; {checks} exact odd-prime carry valuations; {balanced} balanced archimedean inequalities.')

if __name__=='__main__': main()
