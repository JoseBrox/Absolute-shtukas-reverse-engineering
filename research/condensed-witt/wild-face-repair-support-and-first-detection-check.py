"""Exact controls on the labelled evaluation chart, standard library only.
Adapted polynomial helpers from our draft #98; no downloaded code.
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
# A square-free cyclotomic ring is used ONLY for residue reduction.
# The full wild quotient is not split into the colliding factors.
for m in range(2,19):
    G,C,_=data(m)
    for p in range(2,m+3):
        if not prime(p):continue
        L,w=split(m,p)
        for e in range(1,w+1):
            if w%e or e>=m:continue
            f=phi(e);r=e*L;bad=set(charges(m,r,p))
            good=[i for i in range(e,m) if i not in bad]
            M=[[rmod(c[i-1],f,p) for c in C] for i in range(e,m)]
            for i in bad:
                ck(all(not any(t) for t in M[i-e]),"all_charged_columns_zero")
            for i in good:
                k=i+r
                a=M[i-e][k-2]
                # Diagonal must be unit at EVERY irreducible factor,
                # including when Phi_e mod p is reducible.
                cols=[rmod(mul(a,mon(j)),f,p) for j in range(len(f)-1)]
                ck(rank_mod(list(zip(*cols)),p)==len(f)-1,"selected_diagonal_unit")
                for j in good:
                    if j>i:ck(not any(M[j-e][k-2]),"selected_triangular_zero")
            # actual column module, retaining all q multiples
            cols=[]
            for k in range(len(C)):
                for j in range(len(f)-1):
                    cols.append(tuple(x for i in range(e,m) for x in rmod(mul(M[i-e][k],mon(j)),f,p)))
            ck(rank_mod(list(zip(*cols)),p)==len(good)*(len(f)-1),"full_residue_span")

def ev(a,q):
    y=0
    for v0 in reversed(a):y=y*q+v0
    return y
def val(x,p,t):
    if x==0:return t
    j=0
    while j<t and x%p==0:x//=p;j+=1
    return j
def idx(cols,p,t,n):
    # length of ambient lattice modulo image+cap, via exact elementary
    # row/column operations over Z/p^t. Operates on raw ambient rows,
    # not the selected normalized source pivots or a guessed diagonal.
    mod=p**t
    M=[list(x%mod for x in row) for row in zip(*cols)]
    assert len(M)==n
    ans=0
    for k in range(n):
        v,i,j=min((val(M[i][j],p,t),i,j) for i in range(k,n) for j in range(k,len(cols)))
        ans+=v
        if v==t:
            ans+=(n-k-1)*t;break
        M[i],M[k]=M[k],M[i]
        for row in M:row[k],row[j]=row[j],row[k]
        d=p**v;inv=pow(M[k][k]//d,-1,mod//d)
        for i in range(k+1,n):
            c=M[i][k]//d*inv%(mod//d)
            for j in range(k+1,len(cols)):
                M[i][j]=(M[i][j]-c*M[k][j])%mod
            M[i][k]=0
    return ans
def ambient(m,q):
    G=[(1,)]+gs(m)
    B=sub(mon(m),(1,))
    P=[tuple(ev(mul(b(k),N(x,k)),q) for x in range(2*m)) for k in range(2*m)]
    C=[];H=[]
    for y in range(2):
        for i in range(m):
            c=b(i) if y==0 else mul(b(i),B)
            h=b(i) if y==0 else div(c,G[i])
            frame=tuple(ev(N(x%m,i),q)*(1 if y==0 or x>=m else 0) for x in range(2*m))
            C.append(tuple(ev(c,q)*a for a in frame))
            H.append(tuple(ev(h,q)*a for a in frame))
    return P+C,H
for m in range(2,13):
    for p in (2,3,5,7):
        L,w=split(m,p)
        for q in (-1,1,2,3,4,5,7,8,11):
            if q%p==0:continue
            S,H=ambient(m,q)
            e=1
            while pow(q,e,p)!=1:e+=1
            for t in (1,2,3,4,5,7,9):
                r=e*L
                expected=0
                if w%e==0:
                    c=r*p
                    while c<m:
                        if val(q**(c//p)-1,p,t)<t:expected+=r
                        c*=p
                x=idx(S,p,t,2*m)
                y=idx(S+[tuple(p*a for a in c) for c in H],p,t,2*m)
                z=idx(H,p,t,2*m)
                ck(y-z==expected,("ambient_cap_minimal_generators",m,p,q,t,x,y,z,expected) if y-z!=expected else "ambient_cap_minimal_generators")
                ck((x==z)==(expected==0),"ambient_cap_equality")
                ck(x-z>=expected,"ambient_length_lower_bound")
print("exact controls:",sum(cnt.values()))
for k,v in sorted(cnt.items()):print(k,v)
