"""Exact controls for the supplied labelled product-face comparison.
No intrinsic geometry or full-theorem formalization. Python stdlib only.
"""
from fractions import Fraction as F
from itertools import product,combinations
from functools import lru_cache
from random import Random
from math import prod,gcd,comb,isqrt
from collections import Counter
cnt=Counter()
def ck(ok,k):
    if not ok:raise AssertionError(k)
    cnt[k]+=1

def dd(nodes,vals):
    return sum((F(vals[x])/prod(x-y for y in nodes if y!=x) for x in nodes),F(0))
def cuts(start,end,k):
    if k==1:
        yield (start,end)
    else:
        for j in range(start,end+1):
            for tail in cuts(j,end,k-1):yield (start,)+tail
rng=Random(20261229)
for A,B in product(range(4),repeat=2):
    for _ in range(30):
        while True:
            X=rng.sample([i for i in range(-15,16) if i],A+1)
            Y=rng.sample([i for i in range(-15,16) if i],B+1)
            Z=[x*y for x in X for y in Y]
            if len(set(Z))==len(Z):break
        f={z:F(rng.randrange(-20,21),rng.randrange(1,8)) for z in Z}
        ys={y:dd(X,{x:f[x*y] for x in X}) for y in Y}
        lhs=dd(Y,ys)
        rhs=F(0)
        for k in range(B+1):
            front=dd(Y[:k+1],{y:y**A for y in Y[:k+1]})
            for I in cuts(k,B,A+1):
                T=[X[l]*Y[j] for l in range(A+1) for j in range(I[l],I[l+1]+1)]
                coeff=prod(X[l]**(I[l+1]-I[l]) for l in range(A+1))
                rhs+=front*coeff*dd(T,f)
        ck(lhs==rhs,"mixed_divided_difference")

# Exact directly-fresh subsets and tensor images over finite rings
class Ring:
    def __init__(self,p,h,charp=False):
        self.p=p;self.h=h;self.q=p**h;self.charp=charp
        if charp:self.digits=[tuple((x//p**k)%p for k in range(h)) for x in range(self.q)]
    @lru_cache(None)
    def add(self,x,y):
        if not self.charp:return (x+y)%self.q
        return sum(((a+b)%self.p)*self.p**j for j,(a,b) in enumerate(zip(self.digits[x],self.digits[y])))
    @lru_cache(None)
    def mul(self,x,y):
        if not self.charp:return x*y%self.q
        a,b=self.digits[x],self.digits[y]
        return sum(sum(a[k]*b[j-k] for k in range(j+1))%self.p*self.p**j for j in range(self.h))
    def pow(self,x,k):
        z=1
        for _ in range(k):z=self.mul(z,x)
        return z
    def span(self,gens,n):
        V={(0,)*n}
        for g in gens:
            if g in V: # V is a submodule, hence also contains all scalar multiples
                continue
            tr={tuple(self.mul(a,x) for x in g) for a in range(self.q)}
            V={tuple(self.add(x,y) for x,y in zip(a,b)) for a in V for b in tr}
        return V
    @lru_cache(None)
    def face(self,S,r):
        n=len(S);r=min(n,r)
        C={T:self.span([tuple(self.pow(S[i],k) for i in T) for k in range(r)],r)
           for T in combinations(range(n),r)}
        return frozenset(u for u in product(range(self.q),repeat=n)
                    if all(tuple(u[i] for i in T) in W for T,W in C.items()))
    def tensor(self,F,G):
        n=len(next(iter(F)))*len(next(iter(G)))
        return self.span((tuple(self.mul(x,y) for y in b for x in a) for a in F for b in G),n)

for p,h,charp in ((2,2,False),(2,3,False),(3,2,False),(3,1,False),
                  (2,2,True),(2,3,True),(3,2,True)):
    R=Ring(p,h,charp);Q=R.q
    units=[u for u in range(1,Q) if u%p]
    for m,n in ((2,2),(3,2),(2,3)):
        if Q**(m*n)>20000:continue
        for _ in range(8):
            X=tuple(rng.choice(units) for i in range(m))
            Y=tuple(rng.choice(units) for j in range(n))
            Z=tuple(R.mul(x,y) for y in Y for x in X)
            for s,t in product(range(1,m+1),range(1,n+1)):
                V=R.face(Z,s+t-1);W=R.tensor(R.face(X,s),R.face(Y,t))
                ck(V<=W,"fresh_product_face_inclusion")
    R.face.cache_clear();R.add.cache_clear();R.mul.cache_clear()

# Exact ordinary p-local Smith elimination; no clipping until AFTER
# computing the actual column sum lattice.
INF=10**9
def v(x,p):
    if x==0:return INF
    e=0
    while x%p==0:x//=p;e+=1
    return e
def vf(x,p):return v(x.numerator,p)-v(x.denominator,p) if x else INF
def smith(M,p):
    M=[list(map(F,row)) for row in M];m,n=len(M),len(M[0]);d=[]
    for j in range(min(m,n)):
        a,i,k=min((vf(M[i][k],p),i,k) for i in range(j,m) for k in range(j,n))
        if a==INF:break
        d.append(a);M[j],M[i]=M[i],M[j]
        for row in M:row[j],row[k]=row[k],row[j]
        for i in range(j+1,m):
            if not M[i][j]:continue
            t=M[i][j]/M[j][j]
            assert vf(t,p)>=0
            M[i][j]=F(0)
            for k in range(j+1,n):M[i][k]-=t*M[j][k]
    return d
@lru_cache(None)
def phi_value(q,e):
    a=q**e-1
    for k in range(1,e):
        if e%k==0:
            a,rem=divmod(a,phi_value(q,k));assert not rem
    return a
@lru_cache(None)
def newton(q,i,j):
    if i<j:return 0
    a=prod(q**i-q**k for k in range(j));b=prod(q**k-1 for k in range(1,j+1))
    z,rem=divmod(a,b);assert not rem;return z
@lru_cache(None)
def factor(q,j,r):return prod(phi_value(q,e)**min(j//e,r-1) for e in range(1,j+1))

def stock(q,dims,rs,r):
    M=[prod(dims[:i]) for i in range(len(dims))]
    N=prod(dims)
    labels=sorted(product(*(range(m) for m in dims)),key=lambda J:sum(i*v for i,v in zip(J,M)))
    T=[[prod(newton(q**a,i,j)*factor(q**a,j,s) for a,i,j,s in zip(M,I,J,rs))
        for J in labels] for I in labels]
    P=[[newton(q,k,j)*factor(q,j,r) for j in range(N)] for k in range(N)]
    return M,labels,T,P

def costs(dims,rs,e,J):
    return sum(min(s-1,j//(e//gcd(e,prod(dims[:i])))) for i,(s,j) in enumerate(zip(rs,J)))
def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def order(q,p):
    a=q%p;z=1;k=0
    while True:
        z=z*a%p;k+=1
        if z==1:return k

# To simulate a *single* Laurent cyclotomic divisor, choose p>N,
# residue order e with simple valuation one through all indices <N.
for dims in ((2,2),(3,2),(2,3),(3,3),(2,2,2)):
    N=prod(dims)
    for e in range(1,N):
        p=next(p for p in range(N+1,1000) if prime(p) and (p-1)%e==0)
        q=next(t for t in range(1,p) if order(t,p)==e)
        if q==1 or v(q**e-1,p)!=1:q+=p
        if v(q**e-1,p)!=1:q+=p
        assert q>1 and v(q**e-1,p)==1
        for rs in product(*(range(1,m+1) for m in dims)):
            for r in range(1,min(N,1+sum(dims))+1):
                M,J,T,P=stock(q,dims,rs,r)
                c=sorted(costs(dims,rs,e,j) for j in J)
                trueT=smith(T,p);trueSum=smith([x+y for x,y in zip(T,P)],p)
                ck(trueT==c,"single_cyclotomic_target")
                ck(trueSum==[min(r-1,x) for x in c],"single_cyclotomic_sum")
                ck(sum(trueT)-sum(trueSum)==sum(max(0,x-r+1) for x in c),"relative_loss")
                if e==1:
                    ck((trueSum==trueT)==(r>=1+sum(s-1 for s in rs)),"sharp_budget")

# Exact Laurent polynomial controls for the six-row quotient H/C. Work
# in Z[q] (division by q in these particular entries is exact).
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
@lru_cache(None)
def PHI(e):
    a=sub(mon(e),(1,))
    for k in range(1,e):
        if e%k==0:a=div(a,PHI(k))
    return a
def D(j):
    a=(1,)
    for k in range(1,j+1):a=mul(a,sub(mon(k),(1,)))
    return a
def NN(i,j):
    if i<j:return (0,)
    a=(1,)
    for k in range(j):a=mul(a,sub(mon(i),mon(k)))
    return div(a,D(j))
def BB(j):
    a=(1,)
    for k in range(1,j+1):a=mul(a,PHI(k))
    return a
h1=mul(PHI(1),PHI(3));h2=mul(h1,PHI(2))
expected=[(0,0),(0,0),(2,0),(6,3),(4,6),(0,10)]
for k in range(6):
    w=[mul(BB(k),NN(i,k)) for i in range(6)]
    d=[sub(w[i+3],w[i]) for i in range(3)]
    a=sub(d[1],d[0])
    b=div(sub(plus(d[2],mul(mon(1),d[0])),mul(plus(mon(1),(1,)),d[1])),mon(1))
    col=(sum(div(a,h1)),sum(div(b,h2)))
    ck(col==expected[k],"mixed_characteristic_integral_column")
    if k:
        u=sum(div(BB(k),PHI(1)))
        def bc(i):return comb(i,k) if i>=k else 0
        dy=[bc(i+3)-bc(i) for i in range(3)]
        ck((F(u*(dy[1]-dy[0]),3),F(u*(dy[2]+dy[0]-2*dy[1]),6))==col,"binomial_specialization_column")
M2=[[a for a,b in expected],[b for a,b in expected]]
ck(smith(M2,2)==[0,1] and all(x%2==0 for x in M2[0]),"exact_boundary_index")
ck(gcd(*(abs(a*d-b*c) for (a,b),(c,d) in combinations(expected,2)))==2,"boundary_determinantal_gcd")

q=3;dims=(3,2);rs=(2,2);r=2
M,J,T,P=stock(q,dims,rs,r)
H=[]
for I in J:
    row=[]
    for K in J:
        b=prod(phi_value(q,e)**min(costs(dims,rs,e,K),r-1) for e in range(1,6))
        row.append(b*prod(newton(q**a,i,j) for a,i,j in zip(M,I,K)))
    H.append(row)
ck(smith([x+y for x,y in zip(T,P)],2)==[0,1,1,2,3,3],"wild_actual_sum_smith")
ck(smith(H,2)==[0,1,1,1,3,3],"wild_clipped_sum_smith")
for h in (1,2):
    R=Ring(2,h);X=tuple(q**i%R.q for i in range(3));Y=tuple(q**(3*j)%R.q for j in range(2))
    Z=tuple(R.mul(x,y) for y in Y for x in X)
    trueP=R.face(Z,2);trueC=R.tensor(R.face(X,2),R.face(Y,2))
    trueSum={tuple(R.add(a,b) for a,b in zip(x,y)) for x in trueP for y in trueC}
    predSum=R.span([tuple(x%R.q for x in g) for g in list(zip(*T))+list(zip(*P))],6)
    HH=R.span([tuple(x%R.q for x in g) for g in zip(*H)],6)
    ck(trueSum==predSum and trueSum<=HH,"wild_direct_fresh_sum")
    if h==1:ck(trueSum==HH,"wild_shared_first_cap")
    else:
        witness=(0,0,0,0,2,0);row=(0,1,1,0,1,1)
        ck(len(trueSum)==16 and len(HH)==32,"wild_cap_sizes")
        ck(witness in HH-trueSum and all(sum(a*b for a,b in zip(row,w))%4==0 for w in trueSum)
           and sum(a*b for a,b in zip(row,witness))%4==2,"wild_cap_named_witness")

for k in sorted(cnt):print(k,cnt[k])
print("total",sum(cnt.values()))
print("PASS: exact supplied evaluation tests; no intrinsic overlap or full-theorem Lean verification")
