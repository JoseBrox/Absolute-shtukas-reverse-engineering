#!/usr/bin/env python3
"""Finite controls for the involution/return algebra; no physical W ranks."""
from itertools import product
from random import Random
from math import gcd
rng=Random(17041)

def v(A,x):
 return tuple(sum(a*b for a,b in zip(w,x)) for w in A)
def sub(x,y):
 return tuple(a-b for a,b in zip(x,y))
def add(x,y):
 return tuple(a+b for a,b in zip(x,y))

blocks=paths=floors=0
for k in range(160):
 P,R=4,5
 a=[rng.choice((-1,1)) for _ in range(P)]
 b=[rng.choice((-1,1)) for _ in range(R)]
 C=[[0 if u==w else rng.randrange(-8,9) for w in b] for u in a]
 S=[[(a[i] if j==i else 0) for j in range(P)]+C[i] for i in range(P)]
 S.extend([[0]*P+[(b[i] if j==i else 0) for j in range(R)] for i in range(R)])
 for i in range(P+R):
  e=tuple(int(i==j) for j in range(P+R))
  assert v(S,v(S,e))==e;blocks+=1
 for p,h in product((2,3,5,7),(1,2)):
  m=p**h
  def mod(x):return tuple(q%m for q in x)
  # L is internal, O is the whole two-coordinate overlap, and B
  # really is the fourth coordinate in the outer receiver.
  def reads(q):return q[0],q[1:3],q[3]
  # The same late frame contains the transported old, successor and
  # right-anchor domain intervals. Test arbitrary vectors in them.
  for a0,b0 in ((0,5),(1,5),(2,5),(3,5),(1,4)):
   cs=tuple(rng.randrange(m) if a0<=i<b0 else 0 for i in range(R))
   ca=tuple(rng.randrange(m) if 3<=i else 0 for i in range(R))
   old,anchor=mod(v(S,(0,)*P+cs)[:P]),mod(v(S,(0,)*P+ca)[:P])
   oo,aa=mod(v(C,cs)),mod(v(C,ca))
   assert reads(old)==reads(oo) and reads(anchor)==reads(aa);paths+=1
   assert mod(sub(old,anchor))[3]==mod(sub(oo,aa))[3];floors+=1
print('Synthetic exact involution columns:',blocks,'; shared return paths:',paths,'; outer observation floor reads:',floors)

caps=pay=0
for q in (3,5,7,11,13,17,19,23,29,31):
 # Original witness variables S sends early by C. The donor columns
 # are crossed-lower t, used u,v, and unused late w, in that order.
 C=((1,1,0,0),(0,1,q,1))
 assert v(C,(1,0,0,0))==(1,0) and v(C,(0,0,0,1))==(0,1)
 for p,h in product((2,3,5,7,11,13,17,19,23),(1,2)):
  m=p**h
  old={tuple(u%m for u in v(C,(0,a,b,0))) for a,b in product(range(m), repeat=2)}
  assert {x for x,y in old}==set(range(m))
  assert {x for x,y in old if y==0}==set(range(0,m,gcd(q,m)));caps+=1
  assert (1,0) in old if p!=q else (1,0) not in old
  pay+=(1,0) not in old
print('Prime-independent primitive full return; conditional strip controls:',caps,';',pay,'strict old losses.')
print('Scope: the finite controls test algebra, not the native projected-overlap torsion.')
