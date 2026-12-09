"""Enumerate the complete second-layer test for 2<=k<p-1 at the given prime cutoff."""
from math import ceil
from sympy import primerange
import sys

def mul(a,b,p,n):
    # Kronecker spacing prevents coefficient carries and permits one exact product.
    stride=((min(len(a),len(b))*(p-1)**2).bit_length()+7)//8
    aa=int.from_bytes(b''.join(t.to_bytes(stride,'little') for t in a),'little')
    bb=int.from_bytes(b''.join(t.to_bytes(stride,'little') for t in b),'little')
    prod=(aa*bb).to_bytes((len(a)+len(b)-1)*stride,'little')
    return [int.from_bytes(prod[start:start+stride],'little')%p for start in range(0,n*stride,stride)]

def irregular(p):
    # B_j/j! via formal inversion modulo p with all j+1<p.
    n=p-2
    coef=[1]*(n+1)
    for i in range(1,n+1): coef[i]=coef[i-1]*i%p
    invfac=pow(coef[-1],-1,p)
    for i in range(n,0,-1):
        coef[i]=invfac
        invfac=i*invfac%p
    a=coef[1:]
    g=[1]
    while len(g)<n:
        h=min(2*len(g),n)
        diff=mul(a[:h],g,p,h)
        diff=[(2-diff[0])%p]+[(-x)%p for x in diff[1:]]
        g=mul(g,diff,p,h)
    return [i for i in range(2,n,2) if g[i]==0]

def ceildiv(x,y): return -(-x//y)

def large2(p,k):
    c=next(g for g in range(2,p) if pow(g,k,p)!=1)
    # A162 residue numerator doubled and with unit c-factor removed.
    M=p*p
    n=k+1
    total=0
    for b0 in range(1,p):
        u=pow(b0,-1,M)
        bp=pow(u,n,M)
        prev=0
        for i in range(c):
            stop=max(0,min(p,ceildiv(ceildiv((i+1)*M,c)-b0,p)))
            if prev!=stop:
                suml=(stop*(stop-1)-prev*(prev-1))//2
                total+=(c-1-2*i)*bp*((stop-prev)-n*p*u*suml)
            prev=stop
    assert total%p==0
    return total%M==0

if __name__=='__main__':
    top=int(sys.argv[1])
    count=0
    prim=0
    second=[]
    irregular_primes=0
    for p in primerange(3,top+1):
        ids=irregular(p)
        if ids: irregular_primes+=1
        for m in ids:
            k=p-1-m
            if large2(p,k): second.append((p,k,m))
            count+=1
        prim+=(p-3)//2
    print(top,prim,irregular_primes,count,second)
