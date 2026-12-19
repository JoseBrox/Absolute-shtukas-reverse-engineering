"""Independent exact controls for the all-digit tagged rails."""
from itertools import product
from random import Random

# Integer ghost recursion in epsilon Z[epsilon]/epsilon^3.
def scalar(m,x): return (m*x[0],m*x[1])
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y): return (0,x[0]*y[0])
def pow2(x,j): return x if j==1 else mul(x,x) if j==2 else (0,0)
def gh(X,p,n):
    r=(0,0)
    for i in range(len(X)): r=add(r,scalar(p**i,pow2(X[i],p**(n-i))))
    return r
def next_digit(X,Y,Z,p,n,op):
    g=add(op(gh(X,p,n),gh(Y,p,n)),scalar(-1,gh(Z,p,n)))
    assert not any(t%p**n for t in g)
    return tuple(t//p**n for t in g)
rng=Random(394)
for p in (2,3):
    for k in range(32):
        X=[tuple(rng.randrange(-7,8) for j in range(2)) for i in range(16)]
        Y=[tuple(rng.randrange(-7,8) for j in range(2)) for i in range(16)]
        S=[]; T=[]
        for n in range(16):
            SN=next_digit(X[:n+1],Y[:n+1],S,p,n,add)
            TN=next_digit(X[:n+1],Y[:n+1],T,p,n,mul)
            expected=add(X[n],Y[n])
            if p==2 and n: expected=add(expected,scalar(-1,mul(X[n-1],Y[n-1])))
            assert SN==expected and TN==scalar(p**n,mul(X[n],Y[n]))
            S.append(SN); T.append(TN)

# Physical monic supports (finite calculation of checked lanes).
LIMIT=125
def sh(X,h): return {x+h for x in X if x+h<LIMIT}
def I(s,k,order):
    if order!="emb": return set(range(s*k,LIMIT))
    return {s*(k+i)+7*j for i in range(LIMIT//s+1) for j in range(LIMIT//7+1)
            if s*(k+i)+7*j<LIMIT}
def J(p,s,order,k): return sh(I(s,2*k,order),7 if p==2 else 0)|I(s,k+7,order)
table={
    "old": {11:(12,12)},
    "emb": {22:(23,23),23:(17,24),25:(19,26)},
    "sat": {22:(23,23),23:(24,24)},
}
for order in table:
    s=1 if order=="old" else 2
    J4=J(2,s,order,4); J5=J(2,s,order,5); K=J4-J5
    for n,r in product(range(1,13),range(3)):
        u,v=sh(I(s,8,order),s*r),sh(I(s,11,order),s*r)
        data={}
        for q in (sh(u,7)|v)&K:
            full=max(([q-7+7*n+1] if q-7 in u else [])+([q+7*n+1] if q in v else []))
            summed=q+7*n+1
            assert full<=12*s+s*r+7*n and summed<=15*s+s*r+7*n
            data[q]=full-7*n,summed-7*n
        assert data==(table[order] if r==0 else {25:(19,26)} if order=="emb" and r==1 else {})
        assert not (sh(J4,s*(2**n))&K)
        assert not(sh(J4,7*n)&K)
for order,n in product(table,range(13)):
    s=1 if order=="old" else 3
    J4=J(3,s,order,4); J5=J(3,s,order,5); K=J4-J5
    expected=[e for e in (24,27,31,34,38,41) if e>=24+7*n] if order=="emb" else []
    if n==0 and order!="emb": expected=list(range(8,10)) if order=="old" else list(range(24,30))
    assert sh(J4,7*n)&K==set(expected)
    if n: assert not(sh(J4,7*n+s*3**n)&K)
    if order=="emb" and n<3:
        for i,j in product(range(2),range(3-n)):
            e=24+7*n+3*i+7*j
            cutoff=e-7*n-12+1
            for N in (cutoff-1,cutoff):
                # min other rail is U^12; complement over the actual I4
                D={q+g+7*n for q,g in product(I(s,4,order),I(s,4,order)) if g>=N}
                assert (e in D)==(N<cutoff)

# Clipped lower-bound certificates: every retained downward-closure
# exponent can be transported by a genuine monic multiple into a blind lane.
for n,N,M in product(range(3),range(23,44),range(20,59)):
    e=lambda i,j:24+7*n+3*i+7*j
    L={(i,j) for i,j in product(range(2),range(3-n)) if e(i,j)<N}
    D={(i,j) for i,j in L if e(i,j)+7*n>=M}
    low={(i,j) for i,j in L if any(a>=i and b>=j for a,b in D)}
    for i,j in low:
        a,b=next((a,b) for a,b in D if a>=i and b>=j)
        d=3*(a-i)+7*(b-j)
        assert e(i,j)+d+7*n>=M and e(i,j)+d<N
        assert all(e(*q)+d+7*n>=M for q in L if e(*q)>e(i,j))
    U=L-low
    assert all(v in U for i,j in U for v in ((i+1,j),(i,j+1)) if v in L)
    assert not(D&U)
    if N>=42 and D: assert low==L

# Exact actual n=7 witness in Z[w]/(w^7-c), short second word.
def mon(a,i=0):
    return tuple(a if j==i else 0 for j in range(7))
def sc(a,x): return tuple(a*y for y in x)
def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def times(x,y,c):
    out=[0]*7
    for i,j in product(range(7),repeat=2):
        out[(i+j)%7]+=x[i]*y[j]*(c if i+j>=7 else 1)
    return tuple(out)
def power(x,n,c):
    u=mon(1)
    while n:
        if n&1: u=times(u,x,c)
        x=times(x,x,c); n//=2
    return u
def g(X,n,c):
    a=mon(0)
    for i,x in enumerate(X): a=plus(a,sc(2**i,power(x,2**(n-i),c)))
    return a
def S(X,Y,c):
    R=[]
    for n in range(len(X)):
        d=plus(plus(g(X[:n+1],n,c),g(Y[:n+1],n,c)),sc(-1,g(R,n,c)))
        assert all(z%2**n==0 for z in d)
        R.append(tuple(z//2**n for z in d))
    return R
def ordp(x,p):
    r=0
    while x%p==0: x//=p; r+=1
    return r
def vmin(x,p):
    return min((j+7*ordp(a,p) for j,a in enumerate(x) if a),default=100000)
def embed2(x):
    z=[0]*7
    for j,a in enumerate(x): z[(2*j)%7]=a*6**((2*j)//7)
    return tuple(z)
D=7
for c,s in ((6,1),(36,2)):
    a=[mon(0)]*10; b=a[:]
    a[D-1]=mon(1,4)
    b[D-1]=mon(c)  # common total w^7
    ans=S(a,b,c)
    zeros=[mon(0)]*10; sums=[plus(x,y) for x,y in zip(a,b)]
    ref=S(zeros,sums,c)
    assert ans[:D]==ref[:D]
    assert ans[D]==sc(-1,power(mon(1,1),11,c)) and ref[D]==mon(0)
    if s==2:
        native=sc(2**D,ans[D])
        assert min(ordp(z,2) for z in native if z)==D+2
        image=embed2(native)
        assert vmin(image,2)==22+7*D
        assert all(vmin(sc(2**j,embed2(ans[j])),2)>22+7*D for j in range(D+1,10))
    else:
        assert vmin(sc(2**D,ans[D]),2)==11+7*D
        assert all(vmin(sc(2**j,ans[j]),2)>11+7*D for j in range(D+1,10))
print("1024 signed-degree tests, all-digit budgets and clocks, clipped supplements, and n=7 native/embedded witness passed.")
