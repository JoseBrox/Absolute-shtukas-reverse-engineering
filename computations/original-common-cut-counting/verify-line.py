#!/usr/bin/env python3
"""Finite exact controls for the true CD counting-line construction.

The proof supplies the original modes and Gaussian frames. This replay checks
the score margins from the stated rational bounds, the literal full-output
witnesses, the unimodular full extension, and the integer-minor lower.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random

tau2=Q(1,256)
for k in (2,3,4,8,16,128,10000):
    d=Q(1,48_000_000*(k+1))
    K=2*(k+6)*d
    tau=Q(1,64*k*k)
    assert K< Q(1,100)
    assert K-(1+2*tau)*d-5*k*d/4>10*d
    assert (Q(5*k,4)+2+3*tau)*d < Q(15,100)
    assert Q(5,24)-d>Q(20,100)
    assert 2*(Q(8,100)-tau*d)>Q(15,100)
    assert 1-10*d>Q(9,10)

# Original W lower/upper estimates suffice without numerical Gaussian calls.
assert Q(1,2)+Q(2,5)*Q(2,5)<Q(2,3)-Q(128,48000)
assert Q(78,100)-Q(118,100)==-Q(2,5)
assert -Q(4,5)+Q(95,100)+Q(2,5)==Q(55,100)
assert Q(95,100)-Q(1,2)==Q(45,100)
assert Q(1,5)-Q(2,200)-Q(18,100)>0
assert Q(1,5)+Q(2,200)<Q(45,100)

def flip(v,i,c):
    return v[:i]+c+v[i+1:]
words=[''.join(u) for u in product('ab',repeat=2)]
basis=[''.join(u) for u in product('jab',repeat=2)]
gamma=(-Q(1,32),Q(1,32))
r='ab'
lifts=[]
cuts=[]
for q in range(3):
    x=-Q(2*q-2,32)
    lam=Q(q*(q-2),16)+x*(2*q-2)+Q(1,32)
    mask=[]
    for w in words:
        signs=tuple(1 if c=='b' else -1 for c in w)
        slack=sum(e*t for e,t in zip(signs,gamma))+x*sum(signs)-lam
        assert abs(slack)>3*tau2
        if slack>0: mask.append(w)
    assert set(words)-set(mask)=={'b'*q+'a'*(2-q)}
    cuts.append(set(mask))
assert set.intersection(*cuts)=={r}

# True integer coefficient columns in their actual untransformed full rows.
J,A,B,G=(1,0,0),(0,1,0),(1,1,1),(1,0,3)
D=dict(j=J,a=A,b=B,g=G)
def tensor(w):
    z=(1,)
    for c in w:z=tuple(x*y for x in z for y in D[c])
    return z
def put(u,key,x):
    u[key]=u.get(key,0)+x
    if not u[key]:del u[key]
def generate(u):
    return tuple(sum(t*tensor(w)[i] for w,t in u.items()) for i in range(9))
def paid_path(v):
    u={r:3}; s=r
    for i,c in enumerate(v):
        if c==s[i]:continue
        sign=1 if c=='b' else -1
        put(u,flip(s,i,'g'),sign)
        put(u,flip(s,i,'j'),2*sign)
        s=flip(s,i,c)
    assert generate(u)==tuple(3*z for z in tensor(v))
    return u

W0={r:6,'jj':1}
target=generate(W0)
assert sum(x*x for x in W0.values())==37 and target[0]==1
pair_norms=[]
for q in range(3):
    v='b'*q+'a'*(2-q)
    pm=set.intersection(*(cuts[i] for i in range(3) if i!=q))
    assert pm=={r,v}
    u={v:3,'jj':1}
    for w,c in paid_path(v).items():put(u,w,-c)
    put(u,r,6)
    assert generate(u)==target
    assert all(w in pm or 'g' in w or 'j' in w for w in u)
    m=sum(a!=b for a,b in zip(r,v))
    pair_norms.append(sum(x*x for x in u.values()))
    assert pair_norms[-1]==19+5*m<37
assert pair_norms==[24,29,24]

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

# Chosen paths agree with one increasing-Hamming forest on this k=2 cube.
ls={w:({w:1} if 'j' in w or w==r else paid_path(w)) for w in basis}
rows=sorted(set().union(*(set(x) for x in ls.values())))
assert len(rows)==len(basis)==9
assert abs(det([[ls[w].get(x,0) for w in basis] for x in rows]))==1
ls['jj']=W0
assert abs(det([[ls[w].get(x,0) for w in basis] for x in rows]))==1

rng=Random(270303)
mchecks=0
for n,t in product((1,2,3),(2,3,4,5)):
    for _ in range(5):
        dlist=[[[rng.randrange(-2,3) for _ in range(n)] for _ in range(n)]
                for _ in range(t-1)]
        last=[[6*(i==j)-sum(b[i][j] for b in dlist) for j in range(n)]
              for i in range(n)]
        blocks=dlist+[last]
        stack=[row for block in blocks for row in block]
        distinct=[]
        terms=[]
        for choice in product(range(t),repeat=n):
            inds=[n*choice[i]+i for i in range(n)]
            distinct.append(tuple(sorted(inds)))
            terms.append(det([stack[i] for i in inds]))
        assert len(distinct)==len(set(distinct))
        assert sum(terms)==6**n
        sums=0
        for inds in combinations(range(n*t),n):
            sums+=det([stack[i] for i in inds])**2
        gram=[[sum(row[i]*row[j] for row in stack) for j in range(n)] for i in range(n)]
        assert sums==det(gram)>=sum(x*x for x in terms)>=6**n
        mchecks+=1
assert mchecks==60
print("true narrow-left and strict right margin bounds: PASS")
print("three original k=2 CD pair masks and exact full-word repair costs: 24 29 24")
print("common line cost squared 37; literal whole-target forest remains unimodular")
print("distinct row-choice integer-minor tests:",mchecks)
print("exact counting-line replay: PASS")
