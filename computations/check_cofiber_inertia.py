"""Exact cyclotomic projection and cyclic cofiber H^1 determinant checks."""
from math import gcd

def reduce_power(n,p):
    n%=p*p;e=p*(p-1);a=[0]*e
    if n<e:a[n]=1
    else:
        for j in range(p-1):a[n-e+j*p]=-1
    return a

def det(a):
    a=[row[:] for row in a];n=len(a);sign=1;old=1
    for k in range(n-1):
        i=next((i for i in range(k,n) if a[i][k]),None)
        if i is None:return 0
        if i!=k:a[i],a[k]=a[k],a[i];sign=-sign
        q=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                x=a[i][j]*q-a[i][k]*a[k][j]
                assert x%old==0
                a[i][j]=x//old
            a[i][k]=0
        old=q
    return sign*a[-1][-1]

def check(p):
    e=p*(p-1);m=p*p
    for i in range(e):
        s=[sum(reduce_power(i*(1+k*p),p)[j] for k in range(p)) for j in range(e)]
        assert s==[p*int(j==i and i%p==0) for j in range(e)]
    a=next(a for a in range(2,m) if gcd(a,m)==1 and len({pow(a,j,m) for j in range(e)})==e)
    cols=[reduce_power(a*i,p)[1:] for i in range(1,e)]
    D=[[cols[j][i]-int(i==j) for j in range(e-1)] for i in range(e-1)]
    assert abs(det(D))==e
    return e

if __name__=='__main__':
    tests=sum(check(p) for p in (3,5,7,11))
    print(f'{tests} exact relative trace-projection column checks; 4 full cyclic inertia H^1 determinants verified')
