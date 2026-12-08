"""Exact tests for the divided outer-stencil operator."""
from math import comb

def mul(a,b,p):
    n=len(a); z=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b): z[(i+j)%n]=(z[(i+j)%n]+x*y)%p
    return z

def diff(a,p): return [(a[(j-1)%p]-a[j])%p for j in range(p)]

def test(p):
    B=[0]+[pow(i,-1,p) for i in range(1,p)]
    powers=[[1]+[0]*(p-1)]
    for _ in range(p-1): powers.append(mul(powers[-1],B,p))
    ds=[[1]+[0]*(p-1)]
    for _ in range(p-1): ds.append(diff(ds[-1],p))
    cases=0
    for r in range(1,p*p-p+1):
        h,d=divmod(r,p); M=p**(h+1)
        weights=[(-1)**(r-j)*comb(r,j)%M for j in range(r+1)]
        operators=[mul(powers[h-n],ds[d],p) for n in range(h+1)]
        for l in list(range(0,2*p+2))+[r,r+1,r+p]:
            v=sum(w*pow(j,l,M) for j,w in enumerate(weights))%M
            assert v%(p**h)==0
            rhs=0; falling=1
            for n in range(min(l,h)+1):
                if n: falling=falling*(l-n+1)%p
                rhs+=comb(h,n)*falling*sum(a*pow(j,l-n,p) for j,a in enumerate(operators[n]))
            assert (v//p**h-rhs)%p==0
            cases+=1
    return cases

if __name__=='__main__':
    total=sum(test(p) for p in (3,5,7,11,13))
    print(f'{total} exact divided-shift checks, including orders divisible by p.')
