from math import comb
from itertools import product

def mul(a,b):
    z=0
    while b:
        if b&1: z^=a
        b>>=1; a<<=1
        if a&4: a^=7
    return z

def power(a,n):
    z=1
    for _ in range(n): z=mul(z,a)
    return z

def rank(A,n):
    A=[row[:] for row in A]; k=0
    for i in range(n):
        j=next((j for j in range(k,len(A)) if A[j][i]),None)
        if j is None: continue
        A[k],A[j]=A[j],A[k]; inv=power(A[k][i],2)
        A[k]=[mul(inv,x) for x in A[k]]
        for j in range(k+1,len(A)):
            if A[j][i]: A[j]=[x^mul(A[j][i],y) for x,y in zip(A[j],A[k])]
        k+=1
    return k

def invariant_checks():
    for k in range(1,65):
        # basis omega^(k-j) eta^j; two translations generate F4 additively.
        A=[]
        for r in (1,2):
            A.extend([[mul(comb(j,i)%2,power(r,j-i))^int(i==j) if j>=i else 0 for j in range(k+1)] for i in range(k+1)])
        b=k//4+1
        assert k+1-rank(A,k+1)==b
        C=[[power(2,(2*k-i)%3)^1 if i==j else 0 for j in range(k+1)] for i in range(k+1)]
        assert k+1-rank(A+C,k+1)==sum((2*k-j)%3==0 for j in range(b))
        weights=[(2*k-j)%3 for j in range(k+1)]
        # same weights as u^(2(k-j)+j); inverse pair symmetry.
        s=sum((-w)%3 for w in weights)
        assert 2*s==3*sum(w!=0 for w in weights)
        if k==4: assert s==6 and s+3*(k+1-b)==15
    return 64

def sync_checks():
    D=set(product(range(16),range(8),range(2),range(2)))
    def times(s,x): return (s*x[0]%16,s*x[1]%8,s*x[2]%2,s*x[3]%2)
    def add(x,y): return tuple((a+b)%d for a,b,d in zip(x,y,(16,8,2,2)))
    def subgroup(gs):
        S={(0,0,0,0)}
        for g in gs: S={add(x,times(i,g)) for x in S for i in range(16)}
        return S
    checks=0
    for a,b in product(range(2),repeat=2):
        u=(0,4*a,1,0); v=(0,4*b,0,1)
        for j in range(11):
            xj=min(4,max(0,j-1)); yj=min(3,max(0,j-4))
            gs=[(2**(4-xj)%16,0,0,0),(0,2**(3-yj)%8,0,0)]
            if j>=2: gs.append(u)
            if j>=3: gs.append(v)
            S=subgroup(gs)
            sj=(0,0,2,4,5,7,8,9,9,9,9)[j]
            assert len(S)==2**sj
            for m in range(1,11):
                P={times(2**m,x) for x in D}; Q={times(2**(m-1),x) for x in D}
                i=lambda k:min(xj,max(4-k,0))+min(yj,max(3-k,0))
                assert len(P&S)==2**i(m)
                n=m+j
                if m>=2: expected=int(m<=4 and n<6)+int(m<=3 and n<8)
                else: expected=(4,4,3,2,2,1,1,0,0,0,0)[j]
                denominator=len(P)*len(S&Q)//len(P&S)
                assert len(Q)==denominator*2**expected
                checks+=1
    return checks

if __name__=='__main__':
    print('F4 invariant degrees, synchronization models:',invariant_checks(),sync_checks())
