"""Exact round trips, ordinary pole bounds, and marked endpoint defects."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from random import Random

Z=(F(0),)*7
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(k,a):return tuple(k*x for x in a)
def mul(a,b):return tuple(sum(comb(n,j)*a[j]*b[n-j] for j in range(n+1)) for n in range(7))
def log(w):
    a=[F(0)]
    for n in range(1,7):
        a.append(w[n]-sum(comb(n-1,j)*w[j]*a[n-j] for j in range(1,n)))
    return tuple(a)
def f(w):return add(sc(6,w),sc(-1,log(w)))
def inv(q,k=6):
    w=Z
    for _ in range(k):
        w=sc(F(1,5),add(q,add(log(w),sc(-1,w))))
    return w
def e(j):return tuple(F(int(i==j)) for i in range(7))
def div(a):return tuple(x/factorial(j) for j,x in enumerate(a))
def mod(x,n):return F(x).numerator*pow(F(x).denominator,-1,n)%n
def good(x,p):return F(x).denominator%p!=0
def endpoint_sum(u,v):return add(add(u,v),mul(u,v))
def endpoint_sign(w):
    out=p=Z
    for n in range(1,7):
        p=w if n==1 else mul(p,w)
        out=add(out,sc((-1)**n,p))
    return out

rng=Random(72)
for d in (1,2):
    for _ in range(25):
        q,r=[tuple(F(rng.randint(-6,6)) if j>=d else F(0) for j in range(7)) for s in range(2)]
        u,v=inv(q,6//d),inv(r,6//d)
        assert f(u)==q and f(v)==r
        assert f(endpoint_sum(u,v))==add(add(q,r),sc(6,mul(u,v)))
        assert f(endpoint_sign(u))==add(sc(-1,q),sc(6,add(endpoint_sign(u),u)))
        assert endpoint_sign(endpoint_sum(u,v))==endpoint_sum(endpoint_sign(u),endpoint_sign(v))
assert div(inv(e(1)))==(0,F(1,5),F(-1,250),F(13,18750),F(-53,375000),F(1481,46875000),F(-52709,7031250000))
assert div(log(inv(e(1))))==(0,F(1,5),F(-3,125),F(13,3125),F(-53,62500),F(1481,7812500),F(-52709,1171875000))
for qs in product(range(2),repeat=6):
    q=(0,)+qs
    Q=tuple(F(x*factorial(j)) for j,x in enumerate(q))
    W=inv(Q)
    w=div(W)
    l=div(log(W))
    for p in (2,3):
        d=next((j for j in range(1,7) if q[j]%p),7)
        m=next((j for j in range(1,7) if not good(w[j],p)),7)
        assert m==min(7,p*d)
        if m<=6:
            assert mod(p*w[m],p)==pow(q[d],p,p)
        assert all(good(x,p) for x in l)==(q[1]%p==0)
for d,expect in [(1,(7,3,2,7,2,2)),(2,(7,6,4,7,5,4))]:
    for (p,h),n in zip(product((2,3),(1,2,3)),expect):
        pairs=[(i,j) for i in range(d,7) for j in range(d,7-i) if 6*comb(i+j,i)%(p**h)]
        assert min((i+j for i,j in pairs),default=7)==n
        if n!=7:
            i,j=next(x for x in pairs if sum(x)==n)
            u,v=e(i),e(j)
            q=add(f(u),f(v))
            w=endpoint_sum(u,v)
            assert next(k for k in range(1,7) if mod(f(w)[k]-q[k],p**h))==n
            assert next(k for k in range(1,7) if mod(w[k]-inv(q)[k],p**h))==n
X=B=e(1)
Q=add(add(B,sc(-1,X)),sc(-2,mul(X,X)))
W=inv(Q)
raw_def=add(sc(4,mul(X,X)),sc(6,add(endpoint_sign(W),W)))
assert raw_def[2]==8 and mod(raw_def[2],3)==2
assert div(W)[2::2]==(F(-2,5),F(-2,125),F(-52,9375))
print("Varying pivot, endpoint transport, ordinary pole and log, and exact depth checks passed.")
