#!/usr/bin/env python3
"""Exact finite controls for the native sign-box correlation comparison."""
from fractions import Fraction as Q
from itertools import product, combinations

rho=Q(999,1000); eps=1-rho
assert eps==Q(1,1000)

def det(A):
    A=[list(row) for row in A]
    n=len(A);prev=1;sgn=1
    for j in range(n-1):
        p=next((i for i in range(j,n) if A[i][j]),None)
        if p is None:return 0
        if p!=j:
            A[p],A[j]=A[j],A[p];sgn=-sgn
        t=A[j][j]
        for i in range(j+1,n):
            for h in range(j+1,n):
                c=A[i][h]*t-A[i][j]*A[j][h]
                assert c%prev==0
                A[i][h]=c//prev
            A[i][j]=0
        prev=t
    return sgn*A[-1][-1]

def sign_words(k):return [''.join(w) for w in product('ab',repeat=k)]
def sorted_words(k):return ['b'*i+'a'*(k-i) for i in range(k+1)]
def find_mask(word,k,q):
    # Literal CD score slack in units of d/(8*k*k).
    w=sum(2*(c=='b')-1 for c in word)
    G=sum((2*(c=='b')-1)*(2*i-k-1) for i,c in enumerate(word,1))
    xx=2*q-k
    la=2*q*(q-k)-xx*xx+1
    return G-xx*w-la

mc=0
for k in range(3,12):
    words=sign_words(k); sorted0=sorted_words(k)
    for q in range(k+1):
        bad=[]
        for w in words:
            s=find_mask(w,k,q)
            assert abs(s)>=1
            if s<0:bad.append(w)
            mc+=1
        assert bad==[sorted0[q]]
for k in (3,4,8,16,128,10000):
    d=Q(1,48_000_000*(k+1));tau=Q(1,64*k*k)
    x=Q(1,4)+tau/k
    # True maximum combined deficit of a fixed 1+ marker and all others:
    assert tau*d+(x+(k-1)*(Q(5,4)+tau/k))*d-Q(5,24)<-(1+tau)*d
    assert 2**(k-1)>=k+1

def put(u,w,z):
    u[w]=u.get(w,0)+z
    if not u[w]:del u[w]
def flip(w,i,c):return w[:i]+c+w[i+1:]
def direct_edge(k,q):
    v=sorted_words(k)[q]
    i=k-1 if q<=k-2 else 0
    a=flip(v,i,'a' if v[i]=='b' else 'b')
    s=1 if v[i]=='b' else -1
    assert a not in sorted_words(k)
    return {a:3,flip(a,i,'g'):s,flip(a,i,'j'):2*s}

def literal(word):
    coords={'j':(1,0,0),'a':(0,1,0),'b':(0,0,1),'g':(-2,-3,3)}
    z=[1]
    for c in word:z=[a*b for a in z for b in coords[c]]
    return z

checks=0
for k,pairs in ((3,list(combinations(range(4),2))),(4,[(0,1),(2,3),(0,4)])):
    base=[''.join(w) for w in product('jab',repeat=k)]
    sorted0=sorted_words(k)
    n=len(base)
    dead={'x'+w for w in sign_words(k-1)[:k+1]}
    assert len(dead)==k+1
    for p in pairs:
        rejected={sorted0[i] for i in p}
        cheap=set(sorted0)-rejected
        C={}
        for w in base:
            if w in rejected:C[w]=direct_edge(k,sorted0.index(w))
            else:C[w]={w:3 if w in cheap else 1}
            expected=3 if w in sorted0 else 1
            out=[0]*n
            for z,c in C[w].items():
                assert 'j' in z or 'g' in z or z not in rejected
                for a,x in enumerate(literal(z)):out[a]+=c*x
            assert out==[expected*x for x in literal(w)]
        rows=sorted(set().union(*(set(x) for x in C.values())))
        assert len(rows)==n and cheap.issubset(rows) and dead.isdisjoint(rows)
        M=[[C[w].get(x,0) for w in base] for x in rows]
        DD=det(M)
        assert abs(DD)==3**(k-1)
        ix=[i for i,w in enumerate(rows) if w in cheap]
        T=[[1000*x for x in row] for row in M]
        for i in ix:
            for j in ix:
                if i!=j:
                    for l in range(n): T[i][l]+=999*M[j][l]
        G=[[sum(M[h][i]*T[h][j] for h in range(n)) for j in range(n)] for i in range(n)]
        t=k-1
        assert Q(det(G),1000**n)==3**(2*t)*eps**(t-1)*(1+(t-1)*rho)
        assert Q(det(G),1000**n)<1
        checks+=1
assert checks==9
assert 81*eps*(1+rho)<Q(162,1000)
for t in range(2,100):
    assert 9*eps*(1+t*rho)/(1+(t-1)*rho)<Q(18,1000)
print("actual CD joint sign-mask checks:",mc)
print("literal always-rejected boxes: native cap and count pass")
print("independent full-word weighted Gram determinant checks:",checks)
print("unit-diagonal nonorthogonal compression and same-spectrum zero control: PASS")
