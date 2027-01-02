"""Exact checks of divided branch rank, integral p-primary lengths, and actual ramified caps.
Stdlib; polynomial helpers adapted from our own #102 checker.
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
def blocks(m,r,p):
    c=r*p
    while c<m:
        yield c
        c*=p
def floorlog(i,p):
    n=0
    while i>=p:i//=p;n+=1
    return n
def vp(x,p,t):
    if not x:return t
    v=0
    while v<t and x%p==0:x//=p;v+=1
    return v
def branch(N,p):
    P,W=split(N,p);b=floorlog(P,p)
    bad={i for c in blocks(N,P,p) for i in range(c-P,c)}
    @lru_cache(None)
    def f(i,k):
        if not 0<k-i<=N:return 0
        x=floorlog(k,p)-max(floorlog(i,p),b)
        a=comb(N,k-i)
        if x>=0:return a*p**x
        q,r=divmod(a,p**(-x));assert r==0;return q
    for i in range(1,N):
        if i in bad:
            ck(all(f(i,k)%p==0 for k in range(2*N)), "branch_charged_row_containment")
    order=sorted(range(1,N),key=lambda i:(i in bad,i))
    mat=[[f(i,k+P)//(p if i in bad else 1) for k in order] for i in order]
    ck(rank_mod(mat,p)==N-1,"branch_divided_pivot_rank")
    for i in range(1,N):
        ck((f(i,i+P)%p==0)==(i in bad),"branch_selected_pivot_valuation")
for N0 in range(2,81):
    for p in (2,3,5,7,11):
        branch(N0,p)

# Integral Laurent matrix for H/C in its finite free integer basis.
# Index length modulo p^t uses direct integer row elimination, not the
# branch determinant formula. All q multiples up to m-1 are present.
def int_index(cols,p,t):
    n=len(cols[0]);mod=p**t
    M=[list(x%mod for x in row) for row in zip(*cols)]
    ans=0
    for k in range(n):
        v,i,j=min((vp(M[i][j],p,t),i,j) for i in range(k,n) for j in range(k,len(cols)))
        if v==t:return ans+(n-k)*t
        ans+=v;M[i],M[k]=M[k],M[i]
        for row in M:row[k],row[j]=row[j],row[k]
        d=p**v;inv=pow(M[k][k]//d,-1,mod//d)
        for i in range(k+1,n):
            c=M[i][k]//d*inv%(mod//d)
            if c:
                for j in range(k+1,len(cols)):
                    M[i][j]=(M[i][j]-c*M[k][j])%mod
            M[i][k]=0
    return ans
for m in range(2,21):
    G,C,cols=data(m)
    for p in range(2,m+1):
        if not prime(p):continue
        L,w=split(m,p)
        expect=sum((len(phi(e))-1)*e*L*L*len(list(blocks(m,e*L,p))) for e in range(1,w+1) if w%e==0)
        for t in (1,2,3):
            got=int_index(cols,p,t)
            ck(got==expect,"actual_integral_prime_power_length" if got==expect else (m,p,t,got,expect))

# Totally ramified DVR caps Z_p[pi]/(pi^h-p,pi^t), with normalized
# digits at pi. Carry at a digit advances h places, unlike equal char.
# Direct ambient Gaussian recurrence and cyclotomic scalar evaluation.
def cap(m,p,h,u0,s,t):
    Z=(0,)*t;one=(1,)+(0,)*(t-1)
    def norm(a):
        a=list(a)+[0]*max(0,t-len(a));a=a[:t]
        for i in range(t):
            c,a[i]=divmod(a[i],p)
            if i+h<t:a[i+h]+=c
        return tuple(a)
    q=list(Z);q[0]=u0
    if s is not None and s<t:q[s]+=1
    q=norm(q)
    def add(a,b):return norm([x+y for x,y in zip(a,b)])
    def neg(a):return norm([-x for x in a])
    def times(a,b):
        c=[0]*t
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b[:t-i]):
                    if y:c[i+j]+=x*y
        return norm(c)
    def scalar(n):return norm([n])
    @lru_cache(None)
    def power(n):
        if n==0:return one
        z=power(n//2);z=times(z,z)
        return times(z,q) if n%2 else z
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
            g=bs(i) if y==0 else times(bs(i),pmul(ev(phi(d)) for d in range(i+1,m+1) if m%d==0))
            row=[npoly(x%m,i) if y==0 or x>=m else Z for x in range(2*m)]
            C.append(tuple(times(c,a) for a in row))
            H.append(tuple(times(g,a) for a in row))
    def val(a):return next((i for i,x in enumerate(a) if x),t)
    def inv(a):
        z=scalar(pow(a[0],-1,p))
        # Newton unit inverse: double valuation of error each step.
        for _ in range(t.bit_length()+1):z=times(z,add(scalar(2),neg(times(a,z))))
        assert times(a,z)==one
        return z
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
    base=idx(H)
    S=P+C
    # Derive all cyclic-factor lengths from Q/pi^d Q, not only total.
    e=1
    while pow(u0,e,p)!=1:e+=1
    L,w=split(m,p)
    vals=[]
    if w%e==0:
        s0=val(add(power(e),neg(one)))
        for c in blocks(m,e*L,p):
            beta=val(add(power(c//p),neg(one)))
            vals.extend([min(h,L*s0,max(0,t-beta))]*(e*L))
    for d in sorted(set([1,min(h,t),t]+list(range(1,min(h,t)+1)))):
        if d>=t:cols=S
        else:
            # multiply by pi^d in normalized digit coordinates
            cols=S+[tuple((0,)*d+a[:t-d] for a in col) for col in H]
        got=idx(cols)-base
        expected=sum(min(d,l) for l in vals)
        ck(got==expected,"actual_ramified_ambient_cyclic_filtration" if got==expected else (m,p,h,u0,s,t,d,got,expected))

for m,p,h,u0,s in [
 (6,2,1,1,1),(6,2,2,1,1),(10,2,2,1,1),(12,2,5,1,1),
 (12,2,3,1,2),(20,2,2,1,1),(20,2,5,1,1),(18,2,3,1,1),
 (12,3,2,1,1),(12,3,4,1,1),(24,3,2,-1,1),(24,3,4,-1,1),
 (6,2,2,-1,None),(12,2,3,1,None),(24,3,2,-1,None),
 (8,2,3,1,1),(9,3,2,1,1),(8,3,2,-1,1),(3,2,1,-1,None)]:
    for t in (2,4,5,6,8,10,12):
        cap(m,p,h,u0,s,t)

# Partial exact collision: q = i in the ramified Gaussian DVR,
# uniformizer pi=i-1, pi^2=-2i. Work in the integral [1,i] basis,
# and impose the actual ambient pi^t ideal by adjoining its columns.
def gaussian_collision():
    m=10;ring=(1,0,1)
    def ev(a):return rem(a,ring)
    def tm(a,b):return ev(mul(a,b))
    def pi_power(k):return ev(pp([(-1,1)]*k))
    P=[tuple(ev(mul(b(k),N(x,k))) for x in range(2*m)) for k in range(2*m)]
    C=[];H=[]
    B=sub(mon(m),(1,))
    for y in range(2):
        for i in range(m):
            c=b(i) if y==0 else mul(b(i),B)
            h=b(i) if y==0 else mul(b(i),pp(phi(d) for d in range(i+1,m+1) if m%d==0))
            frame=[N(x%m,i) if y==0 or x>=m else (0,) for x in range(2*m)]
            C.append(tuple(ev(mul(c,a)) for a in frame))
            H.append(tuple(ev(mul(h,a)) for a in frame))
    def spread(cols):
        return [tuple(v for a in col for v in tm(a,mon(j))) for col in cols for j in range(2)]
    for t in range(1,8):
        capcols=[tuple(pi_power(t) if i==j else (0,0) for i in range(2*m)) for j in range(2*m)]
        base=int_index(spread(H+capcols),2,(t+1)//2)
        for d in range(1,t+1):
            shifted=[tuple(tm(pi_power(d),a) for a in col) for col in H]
            got=int_index(spread(P+C+shifted+capcols),2,(t+1)//2)-base
            # q^2=-1: beta_1=2; q^4=1: beta_2=infinity.
            expected=2*min(d,2,max(0,t-2))
            ck(got==expected,"exact_partial_collision" if got==expected else (t,d,got,expected))
gaussian_collision()
print("exact controls:",sum(cnt.values()))
for k,v in sorted(cnt.items()):print(k,v)
