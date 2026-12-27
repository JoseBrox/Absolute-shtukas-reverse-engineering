#!/usr/bin/env python3
"""Replay literal AP26p word orbits and the marked local source columns."""
from itertools import product
from math import gcd

# Rows u,w2,w3,x,y of the d=2 unit-entry stock, in the actual table order.
P=((0,-1,0,1),(0,1,0,0),(-1,0,-1,0),(0,0,-1,-1),(0,0,0,0))
Q=((0,1,0,0),(1,0,0,1),(0,0,0,-1),(0,0,0,0),(0,0,-1,1))
PQ=tuple(tuple(a+b for a,b in zip(p,q)) for p,q in zip(P,Q))
T={-1:P,0:Q,1:PQ}
W2=(0,1,0,0,0)
X=(0,0,0,1,0)
Y=(0,0,0,0,1)
W2src={-1:(1,1,-1,1),0:(1,0,0,0),1:(0,1,0,0)}
Xsrc=(1,0,-1,0)
Ysrc=(0,0,-1,0)
normal=(-2,0,0,-1,1)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def mv(A,x):
    return tuple(dot(row,x) for row in A)

assert mv(P,Xsrc)==X and mv(Q,Ysrc)==Y
for i in (-1,0,1):
    assert mv(T[i],W2src[i])==W2
assert Q[3]==(0,0,0,0) and P[4]==(0,0,0,0)
assert all(dot(normal,col)==0 for col in zip(*PQ))
assert dot(normal,Y)==1

def permute(w,cycles):
    z=list(w)
    for cycle in cycles:
        for i,j in zip(cycle, cycle[1:]+cycle[:1]):
            z[j-1]=w[i-1]
    return tuple(z)

s2=((1,2),(3,4),(5,6),(7,8),(9,10))
s3=((5,7,9),(6,8,10))
def pair12(w):return w[0]==w[1]
def pair34(w):return w[2]==w[3]
def good(w):return abs(sum(w))<=1
def joint(w):return pair12(w) and pair34(w)

words=tuple(w for w in product((-1,0,1),repeat=10) if good(w))
only12=set(w for w in words if pair12(w))
only34=set(w for w in words if pair34(w))
both=only12 & only34
for name,S in (("12",only12),("34",only34),("joint",both)):
    fixed={w for w in S if permute(w,s2)==w}
    assert all(permute(w,s2) in S for w in S)
    assert all(sum(w)==0 for w in fixed)
    assert (len(S)-len(fixed))%2==0
    assert (len(S),len(fixed))==((2397,51) if name=="joint" else (7747,51))
    print("outside restriction",name,"words",len(S),"sigma2 fixed",len(fixed),"paired",(len(S)-len(fixed))//2)

w=(0,0,0,0,1,0,0,0,0,0)   # rare label -1 is forced, total shared +1
assert w in both
assert permute(w,s2)!=w and permute(w, tuple(z for z in s2 if z!=(5,6)))==w
allzero=(0,)*10
assert allzero in both and permute(allzero,s2)==allzero
assert all(W2==mv(T[i],W2src[i]) for i in w) # original local witness factors
assert all(Y==mv(T[i],Ysrc) for i in w[:4]) # sibling's designated label 0
print("same primitive rare x witness, all-w2 and reduced-involution controls pass")

fixed3={w for w in both if permute(w,s3)==w}
test3={w for w in fixed3 if w[0]==w[2]==0}
assert all(permute(w,s3) in both for w in both)
assert all(sum(w)==0 for w in test3)
assert all(permute(permute(w,s3),s2)==permute(permute(w,s2),s3)
           for w in both)
assert (len(both)-len(fixed3))%3==0
orbit={w,permute(w,s2)}
for _ in range(2):
    orbit |= {permute(z,s3) for z in tuple(orbit)}
assert len(orbit)==6 and orbit <= both
control3=(1,1,1,1,-1,0,-1,0,-1,0)
assert control3 in both and sum(control3)==1 and permute(control3,s3)==control3
print("joint sigma3 fixed",len(fixed3),"fixed with both designated labels 0",len(test3),"sibling witness orbit",len(orbit))
for h in range(1,7):
    m=2**h
    assert {2*t %m for t in range(m)}=={t for t in range(m) if t%2==0}
    for p in (2,3,7):
        m=p**h
        assert {6*t%m for t in range(m)}=={t for t in range(m) if t%gcd(6,m)==0}
print("scalar ray cap arithmetic checked at six depths; no minimum denominator claimed")
