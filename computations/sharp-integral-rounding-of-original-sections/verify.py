#!/usr/bin/env python3
"""Exact finite checks for AP27CJ; no dependencies, files or floating point."""
from itertools import product
from random import Random
from collections import Counter, deque

def zero(m,n): return [[0]*n for _ in range(m)]
def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def tr(a): return list(map(list,zip(*a)))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mm(a,b):
    c=tr(b)
    return [[dot(row,col) for col in c] for row in a]
def add(a,b,m=1,n=1):
    return [[m*x+n*y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,m): return [[x*m for x in r] for r in a]
def hcat(a,b): return [r+s for r,s in zip(a,b)]
def inc(d,k,c):
    d[k]+=c
    if not d[k]: del d[k]
def words(alphabet,k): return map(''.join,product(alphabet,repeat=k))

v=(-2,-3,3)
literal=[[1,0,1,1],[0,1,1,0],[0,0,1,3]]
assert [dot(r[:3],v) for r in literal]==[r[3] for r in literal]
assert mm(literal,tr(literal))==[[3,1,4],[1,2,1],[4,1,10]]
def val(w):
    # Synthesis in the original unimodular marker basis, no output metric.
    if 'g' not in w: return {w:1}
    i=w.index('g')
    return {w[:i]+c+w[i+1:]:a for c,a in zip('jab',v)}
def native(k):
    pure=set(words('ab',k)); old=set(words('jab',k))
    bad={'b'*i+'a'*(k-i) for i in range(k+1)}
    roots=pure-bad
    ad=sorted(roots); work=deque(ad); parent={x:None for x in ad}
    while work:
        x=work.popleft()
        for i in range(k):
            y=x[:i]+('b' if x[i]=='a' else 'a')+x[i+1:]
            if y not in parent: parent[y]=x; work.append(y)
    assert set(parent)==pure
    selected=old-bad; P={}
    for x in sorted(bad):
        t=x; coeff=Counter()
        while t not in roots:
            p=parent[t]; i=next(i for i in range(k) if t[i]!=p[i])
            g=t[:i]+'g'+t[i+1:]; j=t[:i]+'j'+t[i+1:]
            a=1 if t[i]=='b' else -1
            inc(coeff,g,a); inc(coeff,j,2*a)
            if t==x:
                assert g not in selected
                selected.add(g); P[t]=g
            t=p
        inc(coeff,t,3); out=Counter()
        for name,c in coeff.items():
            for z,e in val(name).items(): inc(out,z,c*e)
        assert out=={x:3}
    assert len(selected)==3**k and len(P)==k+1
    suffixes=sorted(s for s in words('jab',k-1) if 'j' in s)
    new={'g'+w for w in suffixes}
    assert not (selected&new)
    triples=[c+w for w in suffixes for c in 'jab']
    assert len(set(triples))==3*len(suffixes) and set(triples)<=selected
    for w in suffixes: assert val('g'+w)==dict(zip((c+w for c in 'jab'),v))
    assert len(suffixes)==3**(k-1)-2**(k-1)
    assert len(selected-set(triples))==3*2**(k-1)
    return sorted(selected),suffixes

samples=[native(k) for k in range(3,8)]
print('Actual marker/CE forests k=3..7: raw axes', [len(a) for a,b in samples],
      'unused admitted g-suffix blocks',[len(b) for a,b in samples])
# Admission uses CD's actual margin theorem and is not inferred by this replay.
def setup(k=3,f=1):
    old,suff=samples[k-3]
    R=len(old)*f; n=len(suff)*f; pos={w:i for i,w in enumerate(old)}
    V=zero(R,n)
    for t,w in enumerate(suff):
        for i in range(f):
            for c,a in zip('jab',v): V[pos[c+w]*f+i][t*f+i]=a
    J=eye(R); I=eye(n); Vt=tr(V); M=hcat(J,V); H=scale(V,-1)+I
    S0=J+zero(n,R); A=mm(M,tr(M)); Q23=add(J,mm(V,Vt),23,-1)
    Sstar23=mm(tr(M),Q23)
    assert mm(A,Q23)==scale(J,23)
    assert mm(M,H)==zero(R,n) and mm(tr(H),H)==scale(I,23)
    assert mm(M,Sstar23)==scale(J,23) and mm(tr(H),Sstar23)==zero(n,R)
    assert mm(tr(Sstar23),Sstar23)==scale(Q23,23)
    assert Sstar23==add(S0,mm(H,Vt),23,1)
    return R,n,V,Vt,I,S0,M,H,A,Q23,Sstar23
def quadratic(K,dat,direct=False):
    R,n,V,Vt,I,S0,M,H,A,Q23,Sstar23=dat
    Z=add(K,Vt,23,-1); u=add(mm(K,V),I,1,-1)
    B=add(add(mm(K,tr(K)),mm(u,tr(u))),I,23,-1)
    assert mm(mm(Z,A),tr(Z))==scale(B,23)
    for i,r in enumerate(K):
        assert B[i][i]>= (45 if any(r) else 22)
        assert (B[i][i]==22)==(not any(r))
    if direct:
        S=add(S0,mm(H,K)); E23=add(S,Sstar23,23,-1)
        assert mm(M,S)==eye(R) and E23==mm(H,Z)
        assert mm(tr(Sstar23),E23)==zero(R,R)
        # Compare actual source correction with kernel-coordinate Gram;
        # nonzero singular squares agree by an isometry H/sqrt(23).
        assert mm(mm(E23,A),tr(E23))==scale(mm(mm(H,B),tr(H)),23)
    return B

for f in (1,2):
    d=setup(f=f); R,n,V,Vt,I,*_=d; Z=zero(n,R)
    assert quadratic(Z,d,True)==scale(I,22)
    untouched=next(j for j,r in enumerate(V) if not any(r))
    Z[n-1][untouched]=1; ans=scale(I,22); ans[n-1][n-1]=45
    assert quadratic(Z,d,True)==ans
print('Full k=3 operator and sharp off-minimum witness: (R,n)=(27,5),(54,10)')
from fractions import Fraction as F
ax=setup(); R,n,V,Vt,I,*_=ax
own=[j for j in range(R) if V[j][0]]
# Enumerate in original coefficient order, allowing arbitrary integer signs.
loc=[[int(i==j)+V[own[i]][0]*V[own[j]][0] for j in range(3)] for i in range(3)]
ls=0
for tup in product(range(-4,5),repeat=3):
    off=[F(tup[t])-F(V[own[t]][0],23) for t in range(3)]
    direct=23*sum(off[i]*loc[i][j]*off[j] for i in range(3) for j in range(3))
    ck=23*(dot(tup,tup)+(sum(tup[i]*V[own[i]][0] for i in range(3))-1)**2)-1
    assert direct==ck and ck>=(45 if any(tup) else 22)
    ls+=1
rng=Random(270327)
cnt=0
for it in range(60):
    K=[[rng.choice([0,0,0,-1,1,-2,2,3]) for j in range(R)] for i in range(n)]
    B=quadratic(K,ax,it<4)
    assert sum(B[i][i] for i in range(n))>=22*n+23*sum(any(row) for row in K)
    cnt+=n
# A different v containing a unit would break the one-row uniqueness argument.
host=(1,1,1); q=1+dot(host,host); hrow=(1,0,0)
assert q*(dot(hrow,hrow)+(dot(hrow,host)-1)**2)-1==q-1
print('Fractional own-triple tests:',ls,'; arbitrary mixed full-matrix row tests:',cnt)
print('Verified exact Gram, kernel orthogonality, CE optimum, strict gap, attaining second cost, and hostile unit-entry control.')
