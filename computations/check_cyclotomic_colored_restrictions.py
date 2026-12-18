"""Exact finite tests in Z[zeta_p] for the named quotient maps. Python 3 + SymPy."""
from functools import cache
from itertools import permutations
from sympy import Poly, Symbol, cyclotomic_poly, resultant
from math import comb
from operator import mul as _mul

def check(p,N):
    d=p-1
    zero=(0,)*d; one=(1,)+(0,)*(d-1)
    def add(x,y):return tuple(a+b for a,b in zip(x,y))
    def neg(x):return tuple(-a for a in x)
    def mul(x,y):
        if x==zero or y==zero:return zero
        v=[0]*p
        for i,a in enumerate(x):
            if a:
                for j,b in enumerate(y):
                    if b:v[(i+j)%p]+=a*b
        last=v[-1];return tuple(c-last for c in v[:-1])
    def power(e):
        k=e%p
        return (tuple(int(i==k) for i in range(d)) if k<d else (-1,)*d)
    def bar(x):
        v=[0]*p
        for i,a in enumerate(x):v[-i%p]=a
        return tuple(c-v[-1] for c in v[:-1])
    def matbar(A):return tuple(tuple(bar(z) for z in row) for row in A)
    def scale(c,A):return tuple(tuple(mul(c,z) for z in row) for row in A)
    def diag_rect(m,n,shift):
        return tuple(tuple(one if j==i+shift else zero for j in range(n)) for i in range(m))
    def mm(A,B):
        def dot(r,s):
            acc=zero
            for a,b in zip(r,s):
                if a!=zero and b!=zero:acc=add(acc,mul(a,b))
            return acc
        cols=tuple(zip(*B))
        return tuple(tuple(dot(r,s) for s in cols) for r in A)
    def H(j,k):
        if j<0 or j>k:return zero
        if not j or j==k:return one
        return add(H(j,k-1),mul(power(-(k-j)),H(j-1,k-1)))
    H=cache(H)
    @cache
    def U(n):
        D=[scale_sign(power(-comb(j,2)),j%2) for j in range(n)]
        return tuple(tuple(mul(H(j,k),D[j]) for j in range(n)) for k in range(n))
    def scale_sign(v,b):return neg(v) if b else v
    kappa=pow(3,-1,p)
    def c(n):return scale_sign(power(-kappa*comb(n-1,2)),(n-1)%2)
    @cache
    def T(name,n,m):
        if name=='A':return diag_rect(m,n,0)
        if name=='B':return scale(mul(c(m),bar(c(n))),diag_rect(m,n,n-m))
        return mm(U(m),matbar(mm(T('B',n,m),U(n))))
    mixed=0; single=0; equiv=0
    for n in range(2,N+1):
        for m in range(1,n):
            # Direct checks of X and Y crossing all named quotient arrows
            Xn=scale(c(n),diag_rect(n,n,0)[::-1]); Xm=scale(c(m),diag_rect(m,m,0)[::-1])
            for coords,SN,SM in [('BAC',Xn,Xm),('ACB',U(n),U(m))]:
                for r,s in zip("ABC",coords):
                    assert mm(SM,matbar(T(r,n,m)))==mm(T(s,n,m),SN)
                    equiv+=1
            for l in range(1,m):
                for r in "ABC":
                    assert mm(T(r,m,l),T(r,n,m))==T(r,n,l)
                    single+=1
                for r,s in permutations('ABC',2):
                    a,b=n-m,m-l
                    ps=-1 if r+s in ('AB','BC','CA') else 1
                    lhs=mm(T(s,m,l),T(r,n,m))
                    rhs=mm(T(r,n-b,l),T(s,n,n-b))
                    assert lhs==scale(power(ps*kappa*a*b),rhs),(r,s,n,m,l)
                    mixed+=1
    print(f'p={p}, N={N}: {equiv} actual equivariances, {single} same-color compositions, {mixed} oriented mixed scalars.')
    return equiv,single,mixed

def counter(p,e):
    x=Symbol('x')
    phi=Poly(cyclotomic_poly(p,x),x)
    a,b,c,d=(x**i for i in e)
    num=(a-b)*(a+b-c-d); den=(a-c)*(a-d)
    nf=lambda f:abs(int(resultant(phi,Poly(f,x))))
    assert nf(num)%nf(den)==0
    val=nf(num)//nf(den)
    print(f'p={p}, exponents={e}, determinant norm={val}.')
    return val

if __name__=='__main__':
    check(5,5);check(7,7);check(11,8)
    assert counter(7,(0,1,2,4))==8 and counter(5,(0,3,1,2))==5
