"""Exact finite checks for the supplied composite-width tame repair.
No intrinsic geometry or full theorem formalization."""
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
def ks(m,i,p):
    def power(a):
        if a< p:return False
        while a%p==0:a//=p
        return a==1
    return pp(phi(e) for e in range(1,i+1) if m%e==0 and power(i//e+1) and i//e+1<m//e)
def formula(m,k,i,g):
    if k<=i or k-i>m:return (0,)
    a=mul(pp(phi(e) for e in range(i+1,k+1)),qbin(m,k-i))
    a=div(a,div(sub(mon(m),(1,)),g))
    return mul(a,mon(k*(k-1)//2-i*(i-1)//2+i*(m-k+i)))
def prime(p):return p>=2 and all(p%x for x in range(2,isqrt(p)+1))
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
            f=rem(formula(m,k,i,g),g)
            ck(raw==f,"exact_laurent_column")
            fs.append(f)
        C.append(fs)
    allcols=[]
    for row in C:
        for _ in range(m):
            allcols.append(tuple(x for z in row for x in z))
            row=[rem(mul(mon(1),z),g) for z,g in zip(row,G)]
    return G,C,allcols

for m in range(2,17):
    G,C,cols=data(m);N0=sum(len(g)-1 for g in G)
    for e in range(1,m+1):
        if m%e:continue
        for k in range(m+1):
            actual=rem(qbin(m,k),phi(e));expected=comb(m//e,k//e) if k%e==0 else 0
            ck(actual==(expected,)+(0,)*(len(phi(e))-2),"root_binomial")
    for p in range(2,m+3):
        if not prime(p) or m%p==0:continue
        K=[ks(m,i,p) for i in range(1,m)]
        for c in C:
            ck(all(all(t%p==0 for t in rem(z,k)) for z,k in zip(c,K)),"tame_named_containment")
        expect=sum(len(k)-1 for k in K)
        ck(N0-rank_mod(list(zip(*cols)),p)==expect,"tame_exact_laurent_span")

# Wild width six: table and Laurent multiples on the named first two rows.
G,C,cols=data(6)
for k,c in enumerate(C,2):
    a=tuple(v%2 for poly in c[:2] for v in poly)
    ck(a==((1,1,1) if k==3 else (0,0,0)),"wild_named_coupling")
ck(all((c[0]-c[1])%2==0 for c in cols) and any(c[0]%2 for c in cols),"wild_laurent_coupling")
ck(sum(len(g)-1 for g in G)-rank_mod(list(zip(*cols)),2)==4,"wild_mod_two_cokernel_dimension")

# Ordinary specialized column operations on the unchanged evaluation rows,
# independent of Laurent quotient-space rank.
INF=10**9
def v(x,p):
    if x==0:return INF
    a=0
    while x%p==0:x//=p;a+=1
    return a
def vf(x,p):return v(x.numerator,p)-v(x.denominator,p) if x else INF
def smith(M,p):
    M=[list(map(F,row)) for row in M];n,k=len(M),len(M[0]);es=[]
    for j in range(min(n,k)):
        a,i,t=min((vf(M[i][t],p),i,t) for i in range(j,n) for t in range(j,k))
        if a==INF:break
        es.append(a);M[j],M[i]=M[i],M[j]
        for row in M:row[j],row[t]=row[t],row[j]
        for i in range(j+1,n):
            if not M[i][j]:continue
            u=M[i][j]/M[j][j]
            assert vf(u,p)>=0
            for t in range(j+1,k):M[i][t]-=u*M[j][t]
            M[i][j]=0
    return es
def ev(a,q):
    z=0
    for x in a[::-1]:z=z*q+x
    return z
def stock(m,q):
    rows=list(product(range(2),range(m)))
    P=[[ev(mul(b(k),N(i+m*j,k)),q) for k in range(2*m)] for j,i in rows]
    T=[[ev(mul(b(t),N(i,t)),q)*ev(mul(b(l),N(j,l)),q**m) for l,t in rows] for j,i in rows]
    return P,T
for m in range(2,10):
    G=gs(m)
    for p in (2,3,5,7):
        if m%p==0:continue
        for q in (2,3,4,5,7):
            if q%p==0:continue
            P,T=stock(m,q);S=[a+b for a,b in zip(P,T)]
            H=[v(ev(b(i),q),p) for i in range(m)]+[v(q**m-1,p)]
            A=H[:]
            for i,g in enumerate(G,1):
                h=div(mul(b(i),sub(mon(m),(1,))),g)
                beta=v(ev(h,q),p);eta=min(1,v(ev(ks(m,i,p),q),p))
                H.append(beta);A.append(beta+eta)
            ck(smith(S,p)==sorted(A),"actual_specialized_smith")
            if (m,q,p) in ((8,2,3),(8,4,3)):
                expected=2 if q==2 else 1
                ck(sum(min(2,a) for a in A)-sum(min(2,h) for h in H)==expected,"nonidentity_named_cap")
            if m<=6 and q in (2,3,4):
                mixed=[(*a,*b,*(x*y for x in a for y in b)) for a,b in zip(P,T)]
                ck(smith(mixed,p)==sorted(A),"specialized_algebra_closure")

for k in sorted(cnt):print(k,cnt[k])
print("total",sum(cnt.values()))
print("PASS: exact evaluation controls; no intrinsic overlap or full theorem Lean verification")
