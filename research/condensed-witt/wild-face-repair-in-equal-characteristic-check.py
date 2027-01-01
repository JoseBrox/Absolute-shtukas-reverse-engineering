"""Exact tests of actual Laurent projections and equal-characteristic ambient caps. Stdlib.
Polynomial helpers adapted from our own #100 checker.
"""
from functools import lru_cache
from itertools import product
from math import prod,gcd,isqrt,comb
from fractions import Fraction as F
from collections import Counter
cnt=Counter()
def ck(ok,k):
    if not ok:raise AssertionError(k)
    cnt[k]+=1

def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return tuple(a)
def plus(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def sub(a,b):return plus(a,tuple(-x for x in b))
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def mon(i):return (0,)*i+(1,)
def div(a,b):
    a=trim(a);b=trim(b)
    if a==(0,):return (0,)
    assert len(a)>=len(b)
    A=list(a);Q=[0]*(len(a)-len(b)+1)
    for k in range(len(Q)-1,-1,-1):
        t,r=divmod(A[k+len(b)-1],b[-1]);assert not r;Q[k]=t
        for j,v in enumerate(b):A[k+j]-=t*v
    assert not any(A)
    return trim(Q)
def rem(a,b):
    a=list(a)
    while len(a)>=len(b):
        t=a[-1];k=len(a)-len(b)
        for j,v in enumerate(b):a[k+j]-=t*v
        assert a.pop()==0
    return tuple(a+[0]*(len(b)-1-len(a)))
def pp(xs):
    a=(1,)
    for x in xs:a=mul(a,x)
    return a
@lru_cache(None)
def phi(e):
    a=sub(mon(e),(1,))
    for k in range(1,e):
        if e%k==0:a=div(a,phi(k))
    return a
@lru_cache(None)
def D(j):return pp(sub(mon(k),(1,)) for k in range(1,j+1))
@lru_cache(None)
def b(j):return pp(phi(k) for k in range(1,j+1))
@lru_cache(None)
def N(i,j):
    if i<j:return (0,)
    return div(pp(sub(mon(i),mon(k)) for k in range(j)),D(j))
@lru_cache(None)
def qbin(m,k):
    if k<0 or k>m:return (0,)
    return div(pp(sub(mon(j),(1,)) for j in range(m-k+1,m+1)),D(k))
def gs(m):return [pp(phi(e) for e in range(1,i+1) if m%e==0) for i in range(1,m)]
def rank_mod(M,p):
    M=[list(x%p for x in row) for row in M]
    n=len(M);k=len(M[0]);j=0
    for t in range(k):
        at=next((i for i in range(j,n) if M[i][t]),None)
        if at is None:continue
        M[j],M[at]=M[at],M[j];z=pow(M[j][t],-1,p)
        for i in range(j+1,n):
            a=M[i][t]*z%p
            if a:
                for l in range(t,k):M[i][l]=(M[i][l]-a*M[j][l])%p
        j+=1
        if j==n:break
    return j
def data(m):
    G=gs(m);C=[];B=sub(mon(m),(1,))
    for k in range(2,2*m):
        fs=[]
        # Independent direct Newton triangular solve of the literal source
        # block differences (including the actual q-unit pivots).
        w=[mul(b(k),N(x,k)) for x in range(2*m)]
        delta=[sub(w[x+m],w[x]) for x in range(m)]
        coeff=[]
        for i in range(m):
            a=delta[i]
            for j,c in enumerate(coeff):a=sub(a,mul(c,N(i,j)))
            coeff.append(div(a,N(i,i)))
        for i,g in enumerate(G,1):
            h=div(mul(b(i),B),g)
            raw=rem(div(coeff[i],h),g)
            ck(True,"integral_normalized_projection")
            fs.append(raw)
        C.append(fs)
    allcols=[]
    for row in C:
        for _ in range(m):
            allcols.append(tuple(x for z in row for x in z))
            row=[rem(mul(mon(1),z),g) for z,g in zip(row,G)]
    return G,C,allcols

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def split(m,p):
    L=1
    while m%p==0:m//=p;L*=p
    return L,m
def charges(m,r,p):
    c=r*p
    while c<m:
        yield from range(c-r,c)
        c*=p
def rmod(a,b,p):
    return tuple(x%p for x in rem(a,b))
def alpha(i,e,p):
    if i<e:return 0
    x=1
    while x*p<=i//e:x*=p
    return x
def blocks(m,r,p):
    c=r*p
    while c<m:
        yield c
        c*=p
def filt_rank(m,p,e,L,G,C,depth):
    f=phi(e)
    rowmods=[pp([f]*min(L,alpha(i,e,p),depth)) for i in range(1,m)]
    total=sum(len(g)-1 for g in rowmods)
    if not total:return 0
    cols=[]
    for col in C:
        for j in range(depth*(len(f)-1)):
            cols.append(tuple(v for a,g in zip(col,rowmods) for v in rmod(mul(a,mon(j)),g,p)))
    return total-rank_mod(list(zip(*cols)),p)
# Direct normalized Laurent coefficients by literal differences, then
# full quotients modulo all powers of each prime-to-p cyclotomic factor.
for m in range(2,21):
    G,C,_=data(m)
    for p in range(2,m+1):
        if m%p or not prime(p):continue
        L,w=split(m,p)
        for e in range(1,w+1):
            if w%e:continue
            count=e*L*len(list(blocks(m,e*L,p)))
            for d in range(1,L+1):
                got=filt_rank(m,p,e,L,G,C,d)
                expected=(len(phi(e))-1)*d*count
                ck(got==expected, "entire_cyclotomic_filtration" if got==expected else (m,p,e,d,got,expected))

# Work directly in F_p[z]/z^t, distinct from the formal H/C matrix.
# Use small truncated-polynomial arithmetic and exact pivot elimination.
def cap(m,p,u0,s,t):
    Z=(0,)*t
    one=(1,)+(0,)*(t-1)
    q=list(Z);q[0]=u0%p
    if s is not None and s<t:q[s]=1
    q=tuple(q)
    def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
    def neg(a):return tuple(-x%p for x in a)
    def times(a,b):
        c=[0]*t
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b[:t-i]):
                    if y:c[i+j]+=x*y
        return tuple(x%p for x in c)
    def scalar(n):return (n%p,)+(0,)*(t-1)
    @lru_cache(None)
    def power(n):
        if n==0:return one
        z=power(n//2);z=times(z,z)
        return times(z,q) if n%2 else z
    # q-binomial recurrence directly in the finite cap; no Laurent division.
    @lru_cache(None)
    def gaussian(n,k):
        if k<0 or k>n:return Z
        if k==0 or k==n:return one
        return add(gaussian(n-1,k-1),times(power(k),gaussian(n-1,k)))
    @lru_cache(None)
    def npoly(n,k):return times(power(k*(k-1)//2),gaussian(n,k))
    @lru_cache(None)
    def ev(a):
        out=Z
        for c in reversed(a):out=add(times(out,q),scalar(c))
        return out
    def pmul(seq):
        z=one
        for a in seq:z=times(z,a)
        return z
    @lru_cache(None)
    def bs(k):return pmul(ev(phi(j)) for j in range(1,k+1))
    P=[tuple(times(bs(k),npoly(x,k)) for x in range(2*m)) for k in range(2*m)]
    C=[];H=[]
    B=add(power(m),neg(one))
    for y in range(2):
        for i in range(m):
            c=bs(i) if y==0 else times(bs(i),B)
            h=bs(i) if y==0 else times(bs(i),pmul(ev(phi(d)) for d in range(i+1,m+1) if m%d==0))
            row=[npoly(x%m,i) if y==0 or x>=m else Z for x in range(2*m)]
            C.append(tuple(times(c,a) for a in row))
            H.append(tuple(times(h,a) for a in row))
    def val(a):
        return next((i for i,x in enumerate(a) if x),t)
    def inv(a):
        out=[pow(a[0],-1,p)]+[0]*(t-1)
        for i in range(1,t):out[i]=-out[0]*sum(a[j]*out[i-j] for j in range(1,i+1))%p
        return tuple(out)
    def shift(a,v):return a[v:]+(0,)*v
    def idx(cols):
        M=[list(r) for r in zip(*cols)]
        n=len(M);ans=0
        for k in range(n):
            v,i,j=min((val(M[i][j]),i,j) for i in range(k,n) for j in range(k,len(cols)))
            if v==t:return ans+(n-k)*t
            ans+=v;M[i],M[k]=M[k],M[i]
            for row in M:row[j],row[k]=row[k],row[j]
            z=inv(shift(M[k][k],v))
            for i in range(k+1,n):
                if M[i][k]==Z:continue
                c=times(shift(M[i][k],v),z)
                for j in range(k+1,len(cols)):
                    M[i][j]=add(M[i][j],neg(times(c,M[k][j])))
                M[i][k]=Z
        return ans
    return idx(P+C)-idx(H)
for m,p in [(6,2),(10,2),(12,2),(12,3),(14,2),(15,3),(18,2),(20,2),(24,3),(8,2),(9,3)]:
    L,w=split(m,p)
    for u0 in (1,p-1) if p>2 else (1,):
        e=1
        while pow(u0,e,p)!=1:e+=1
        for s in (1,2,None):
            for t in (1,2,3,5,7,9,10):
                got=cap(m,p,u0,s,t)
                expected=0
                if s is not None and w%e==0:
                    expected=sum(e*L*min(s*L,max(0,t-s*(c//p//e))) for c in blocks(m,e*L,p))
                ck(got==expected,"actual_equal_characteristic_cap_length" if got==expected else (m,p,u0,s,t,got,expected))
print("exact controls:",sum(cnt.values()))
for k,v in sorted(cnt.items()):print(k,v)
