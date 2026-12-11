from math import comb
from fractions import Fraction
from collections import Counter

def primes(n):
    sieve=bytearray(b'\x01')*(n+1); sieve[:2]=b'\0\0'
    for i in range(2,int(n**.5)+1):
        if sieve[i]: sieve[i*i::i]=b'\0'*((n-i*i)//i+1)
    return [i for i in range(n+1) if sieve[i]]

def Bwindow(p,n,r):
    # C_n=pB_n modulo p^(r+1), via exact Faulhaber, r <= p-3.
    assert 0<=r<=p-3 and n>=r
    C={}
    for j in range(r,-1,-1):
        N=n-j; M=p**(r+1-j)
        z=sum(pow(a,N,M) for a in range(p))%M
        for i in range(1,r-j+1):
            z-=comb(N,i)*p**i*pow(i+1,-1,M)*C[j+i]
        C[j]=z%M
    return C[0]

def weights(p,r):
    M=p**r; M1=M*p
    g=pow(1+p,p-1,M1); nodes=[pow(g,j,M1) for j in range(1,r+1)]
    w=[]
    for j in range(r):
        z=1
        for i in range(r):
            if i!=j:
                z=z*((1-nodes[i])//p)*pow((nodes[j]-nodes[i])//p,-1,M)%M
        w.append(z)
    assert sum(w)%M==1
    return w

def order_residue(p,k,r):
    assert k>0 and k%2==0 and k+r<p and r<=p-3
    M=p**r; vals=[]
    for j in range(1,r+1):
        n=j*(p-1)-k
        C=Bwindow(p,n,r)
        assert C%p==0
        vals.append((1-pow(p,n-1,M))*(C//p)*pow(n,-1,M)%M)
    return sum(a*b for a,b in zip(weights(p,r),vals))%M

def bernoulli(n):
    B=[Fraction(1)]
    for j in range(1,n+1):
        if j>1 and j%2: B.append(Fraction(0)); continue
        B.append(-sum(comb(j+1,i)*B[i] for i in range(j))/(j+1))
    return B

def fracmod(x,M): return x.numerator*pow(x.denominator,-1,M)%M

def check_small():
    B=bernoulli(5*36); c=0; d=0
    for p in primes(37):
        if p<5: continue
        for r in range(1,min(5,p-3)+1):
            for k in range(2,p-r,2):
                M=p**r; M1=M*p; g=pow(1+p,p-1,M1)
                ws=weights(p,r); v=[]
                for j in range(1,r+1):
                    n=j*(p-1)-k
                    x=Bwindow(p,n,r); assert x==fracmod(p*B[n],M1); c+=1
                    v.append(fracmod((1-p**(n-1))*B[n]/n,M))
                # Independently solve the rational Lagrange weights with Fractions.
                G=(1+p)**(p-1)
                ws2=[]
                for j in range(1,r+1):
                    w=Fraction(1)
                    for i in range(1,r+1):
                        if i!=j: w*=Fraction(1-G**i,G**j-G**i)
                    ws2.append(fracmod(w,M))
                assert ws2==ws
                assert order_residue(p,k,r)==sum(a*b for a,b in zip(ws2,v))%M; d+=1
    return c,d

def batch3(p,K):
    r=3; M=p**r; M1=M*p; ws=weights(p,r)
    assert K+3<p
    # Generate the window of power sums by walking powers consecutively.
    result=[0]*(K//2)
    for j,w in enumerate(ws,1):
        base=j*(p-1); lo=base-K-3; hi=base-2
        sums=[0]*(hi-lo+1)
        for a in range(1,p):
            v=pow(a,lo,M1)
            for i in range(len(sums)):
                sums[i]=(sums[i]+v)%M1; v=v*a%M1
        C=[]
        for n in range(lo,hi+1):
            z=sums[n-lo]
            for i in range(1,min(3,n-lo)+1): z-=comb(n,i)*p**i*pow(i+1,-1,M1)*C[n-lo-i]
            C.append(z%M1)
        # For positions >=lo+3 the first three unavailable lower entries cannot affect C modulo p^4.
        for k in range(2,K+1,2):
            n=base-k; v=C[n-lo]; assert v%p==0
            result[k//2-1]=(result[k//2-1]+w*(1-pow(p,n-1,M))*(v//p)*pow(n,-1,M))%M
    return result

def main():
    print('independent Bernoulli and interpolation checks',check_small())
    count=Counter(); pairs=[]; n=0
    for p in primes(2000):
        if p<=43: continue
        vals=batch3(p,40)
        if p<100:
            assert vals==[order_residue(p,k,3) for k in range(2,41,2)]
        for k,v in zip(range(2,41,2),vals):
            n+=1; s=0
            while s<3 and v%p**(s+1)==0: s+=1
            count[s]+=1
            if s: pairs.append((p,k,s))
    print('incidence',n,sorted(count.items())); print('positive pairs',pairs)
if __name__=='__main__': main()
