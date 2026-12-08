"""Exact checks of the local cycle pairing, rank fraction, and Heisenberg covering.
No test of a global cotangent inequality or of the Lean proof.
"""
from itertools import product
from fractions import Fraction as Q
from math import comb
from random import Random

def val(n,p):
    n=abs(n); assert n
    v=0
    while n%p==0: n//=p; v+=1
    return v

def cycle_test(p,rng):
    # F_{p^2}=F_p[z]/(z^2-a), encoded as a pair of integers.
    a=next(x for x in range(1,p) if pow(x,(p-1)//2,p)==p-1)
    Z=(0,0); O=(1,0)
    def add(x,y):return ((x[0]+y[0])%p,(x[1]+y[1])%p)
    def neg(x):return ((-x[0])%p,(-x[1])%p)
    def mul(x,y):return ((x[0]*y[0]+a*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
    def power(x,n):
        y=O
        while n:
            if n&1:y=mul(y,x)
            x=mul(x,x);n//=2
        return y
    def rand():return (rng.randrange(p),rng.randrange(p))
    def dot(x,y):return add(mul(x[0],y[0]),mul(x[1],y[1]))
    def mv(M,x):return tuple(dot(row,x) for row in M)
    def frob(x):return power(x,p)
    def B(x,y):return dot(tuple(map(frob,x)),y)
    # Column-vector convention here. Transpose of source's variable action.
    def tr(M):return tuple(zip(*M))
    count=0
    for _ in range(100):
        while True:
            g=((rand(),rand()),(rand(),rand()))
            det=add(mul(g[0][0],g[1][1]),neg(mul(g[0][1],g[1][0])))
            if det!=Z:break
        di=power(det,p*p-2)
        dual=((mul(di,g[1][1]),mul(di,neg(g[1][0]))),(mul(di,neg(g[0][1])),mul(di,g[0][0])))
        gf=tuple(tuple(map(frob,row)) for row in g)
        df=tuple(tuple(map(frob,row)) for row in dual)
        x,y=(rand(),rand()),(rand(),rand())
        assert B(mv(g,x),mv(df,y))==B(x,y)
        assert B(mv(df,y),mv(g,x))==B(y,x)
        count+=2
    return count

def main():
    rng=Random(72)
    count=sum(cycle_test(p,rng) for p in (5,7,11,13))
    print(f'{count} exact F_(p^2) alternating-pairing checks')
    count=0
    for p in (2,3,5,7,11):
        for f in (1,2,3):
            P=p**f
            assert val(p**P-p,p)==1
            assert val((-p)**P+p,p)==1
            count+=2
    print(f'{count} exact sharp local valuation checks')
    count=0
    for k,N,P in product(range(2,7),(2,4,6),(5,7,11)):
        for _ in range(100):
            n=rng.randrange(1,151)
            rs=[rng.randrange(n//(P+1)+1) for _ in range(N)]
            cs=[P*rs[s]+rs[s-1] for s in range(N)]
            assert all(c<=n for c in cs)
            ratio=Q(1)
            for c in cs:ratio*=Q(comb(n-c+k-1,k-1),comb(n+k-1,k-1))
            assert 0<ratio<=1
            assert ratio>=1-Q((k-1)*(P+1)*sum(rs),n+1)
            count+=1
    print(f'{count} exact rank-fraction bounds')
    count=0
    for n in (5,7,9,25,27,49):
        for s in range(1,n+1):
            S=set(rng.sample(range(n),s));hits=[0]*n
            for a in range(n):
                for i in S:hits[(i+a)%n]+=1
            assert hits==[s]*n
            count+=1
    print(f'{count} exact cyclic-translation covering checks')
if __name__=='__main__':main()
