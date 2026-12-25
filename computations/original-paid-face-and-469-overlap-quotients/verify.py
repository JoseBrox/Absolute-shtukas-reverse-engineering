#!/usr/bin/env python3
"""Exact AP27CW checks; CD proves the genuine score and physical data."""
from fractions import Fraction as Q
from itertools import product

def words(a,n): return tuple(''.join(x) for x in product(a,repeat=n))
def tr(A): return [list(r) for r in zip(*A)]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def mm(A,B): return [[dot(r,c) for c in tr(B)] for r in A]
def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def gadd(A,B): return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def invdet(A):
    n=len(A)
    W=[[Q(x) for x in row+extra] for row,extra in zip(A,eye(n))]
    det=Q(1)
    for i in range(n):
        k=next((k for k in range(i,n) if W[k][i]),None)
        if k is None: return None,0
        if k!=i:
            W[k],W[i]=W[i],W[k]
            det=-det
        p=W[i][i];det*=p
        W[i]=[x/p for x in W[i]]
        for k in range(n):
            if k!=i:
                a=W[k][i]
                W[k]=[x-a*y for x,y in zip(W[k],W[i])]
    return [r[n:] for r in W],det
def tensor(x,y): return [a*b for a in x for b in y]
def embed(w,vectors):
    x=[1]
    for c in w:x=tensor(x,vectors[c])
    return x

# Independent literal full coefficient change in all 27 original rows.
original={'j':[1,0,0],'a':[0,1,0],'b':[1,1,1],'g':[1,0,3]}
target=words('jab',3)
P=tr([embed(w,original) for w in target]); Pi,d=invdet(P)
assert d==1 and mm(P,Pi)==eye(27)

k=3;tau=Q(1,64*k*k);den=8*k*k
pure=words('ab',k)
common=set(pure); score_checks=0
for q in range(4):
    x=k-2*q; cutoff=2*q*(q-k)+x*(2*q-k)+1
    assert abs(x)<=den and abs(cutoff)<=den
    for w in pure:
        e=[1 if c=='b' else -1 for c in w]
        margin=dot(e,[2*i-k-1 for i in range(1,k+1)])+x*sum(e)-cutoff
        assert Q(abs(margin),den)>3*tau
        assert (margin<0)==(w=='b'*q+'a'*(k-q))
        if margin<0:common.discard(w)
        score_checks+=1

face=words('jab',2)
bad={'aa','ba','bb'}
assert {w[:-1] for w in pure if w[-1]=='a' and w not in common}==bad
admitted={w for w in words('jabg',2) if {'j','g'}&set(w) or w+'a' in common}
base=('jj','ja','jb','aj','bj','ab','ag','gb','bg')
extra=('gj','ga','jg','gg')
assert len(admitted)==13 and admitted==set(base+extra)
pay=[3 if s in bad else 1 for s in face]
raw={}
for w in sorted(admitted):
    col=[dot(r,embed(w+'a',original)) for r in Pi]
    assert all(v==0 for u,v in zip(target,col) if u[-1]!='a')
    y=[col[target.index(s+'a')] for s in face]
    raw[w]=[v//a for v,a in zip(y,pay)]
    assert all(v.denominator==1 and v==z*a for v,z,a in zip(y,raw[w],pay))
M0=tr([raw[w] for w in base]);Mi,d=invdet(M0)
assert d==1 and mm(M0,Mi)==eye(9)
assert all(x.denominator==1 for r in Mi for x in r)
V=mm(Mi,tr([raw[w] for w in extra]))
assert tr(V)==[[-2,0,0,-3,3,0,0,0,0],[0,-2,2,2,-2,0,1,1,-1],
               [-2,-3,3,0,0,0,0,0,0],[4,6,-6,0,0,0,-3,0,3]]
assert mm(tr(V),V)==[[22,-12,4,-8],[-12,19,12,-30],
                      [4,12,22,-44],[-8,-30,-44,106]]
raw_checks=0;ds=[]
for cols in ((),(0,1),(2,),(0,1,2),(0,1,2,3)):
    words0=base+tuple(extra[j] for j in cols)
    M=tr([raw[w] for w in words0]);C=mm(Mi,M)
    _,d=invdet(mm(C,tr(C)))
    if cols:
        W=[[r[j] for j in cols] for r in V]
        _,d2=invdet(gadd(eye(len(cols)),mm(tr(W),W)))
        assert d==d2
    ds.append(d)
    for p,h in product((2,3,7,23),range(1,7)):
        mod=p**h
        # The base supplies the nine ordinary generators at each depth;
        # all remaining columns are integral combinations of those same generators.
        for j in range(9):
            c=[int(x[j]) for x in Mi]+[0]*len(cols)
            assert all((dot(r,c)*a-int(i==j)*a)%mod==0
                       for i,(r,a) in enumerate(zip(M,pay)))
        assert all((a*x)%3==0 for a,r in zip(pay,M) if a==3 for x in r)
        factors=[mod if a%p else mod//p for a in pay]
        assert factors.count(mod//p)==(3 if p==3 else 0)
        raw_checks+=1
assert ds==[1,316,23,2484,29624]
assert ds[1]*ds[2]==7268 and Q(ds[1]*ds[2],ds[3])==Q(79,27)
assert Q(ds[1]*ds[2],ds[4])==Q(79,322)
print(f"{score_checks} exact pure score-mask tests; 13 admitted full columns on the actual named face.")
print(f"{raw_checks} roster/prime/depth identities with the same unimodular paid-base witness.")
print("Covariance determinants base/first/second/joined/complete:",','.join(map(str,ds)))
print("Independent relative determinant product 7268; exact joined/complete volume-square ratios 79/27,79/322.")
