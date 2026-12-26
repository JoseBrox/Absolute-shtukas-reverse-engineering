#!/usr/bin/env python3
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import factorial, prod
import json,sys

s=json.load(sys.stdin)
pins=dict(w="23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1",
x="b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915",
q="9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",
g="bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731",
v="c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5",
y="76666e38d0cd480c4d0aa75b61bd82afc607b4147b7b30d1a968d091206d6f71",
a="ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568",
t="92534c8ed873a9f66e4724d1ea73197853206b656e30d298c364360c9cb476c9")
assert set(s)==set(pins)
assert all(sha256(s[k].encode()).hexdigest()==v for k,v in pins.items())
V=((1,0),(0,1),(1,1),(1,7))
assert tuple(6*a+b-c for a,b,c in zip(V[1],V[2],V[3]))==(0,0)
assert 6**2+1+1==38

# Fixed rational/integral algebra controls, not source-admission models.
bases=(((1,0),(0,1)),((1,1),(0,1)),((1,0),(1,1)),((2,1),(1,1)))
G=((2,1),(1,1))
def bil(x,y):return sum(x[i]*G[i][j]*y[j] for i in range(2) for j in range(2))
H=[[int(a//2==b//2)*bil(bases[a//2][a%2],bases[b//2][b%2]) for b in range(8)] for a in range(8)]
A=[tuple(v*h for v in V[a//2] for h in bases[a//2][a%2]) for a in range(8)]
assert H[2][3]==2
def occ(w,n):return tuple(w.count(j) for j in range(n))
def arrangements(a):
 return factorial(sum(a))//prod(factorial(k) for k in a)
def gm(w,x):
 return prod(H[a][b] for a,b in zip(w,x))
def tables(first,last):
 # Pick one row multiset at a time; sparse local tag compatibility.
 rows=[(a,z) for a,z in enumerate(first) if z]
 last=list(last)
 def visit(i,w,p):
  if i==len(rows):
   assert not any(last)
   yield w,p
   return
  a,z=rows[i]
  for seq in product(range(8),repeat=z):
   if tuple(sorted(seq))!=seq or any(not H[a][b] for b in seq):continue
   c=Counter(seq)
   if any(last[b]<j for b,j in c.items()):continue
   for b,j in c.items():last[b]-=j
   yield from visit(i+1,w*prod(factorial(j) for j in c.values()),p*prod(H[a][b] for b in seq))
   for b,j in c.items():last[b]+=j
 return visit(0,1,1)
def formula(v,w):return sum(factorial(sum(v))//k*p for k,p in tables(v,w))
def column(w,row):
 return prod(A[a][b] for a,b in zip(w,row))
def poly(v):
 z={(0,)*4:1}
 for a,k in enumerate(v):
  for _ in range(k):
   t=defaultdict(int)
   for rr,p in z.items():
    for b,x in enumerate(A[a]):
     u=list(rr);u[b]+=1;t[tuple(u)]+=p*x
   z=t
 return z

checks=rows=0
for m in (1,2,3):
 a=defaultdict(list)
 for w in product(range(8),repeat=m):a[occ(w,8)].append(w)
 for v,words in a.items():
  assert len(words)==arrangements(v)
  b=defaultdict(int)
  for rr in product(range(4),repeat=m):
   b[occ(rr,4)]+=sum(column(w,rr) for w in words)
  f=poly(v)
  assert all(t==arrangements(v)*f.get(k,0) for k,t in b.items())
  rows+=1
  for w,x in a.items():
   assert sum(gm(p,q) for p in words for q in x)==formula(v,w)
   checks+=1

def eliminate(S,y):
 # Square nonsingular KKT block in complete output rows.
 t=[[F(v) for v in row]+[F(z)] for row,z in zip(S,y)]
 for i in range(len(t)):
  j=next(j for j in range(i,len(t)) if t[j][i])
  t[i],t[j]=t[j],t[i]
  v=t[i][i];t[i]=[x/v for x in t[i]]
  for j in range(len(t)):
   if j!=i:
    c=t[j][i]
    if c:t[j]=[x-c*y for x,y in zip(t[j],t[i])]
 return [r[-1] for r in t]
def cost(gram,cols,y):
 ns=len(cols);nr=len(y)
 B=[list(row)+[col[j] for j in range(nr)] for row,col in zip(gram,cols)]
 B += [[col[j] for col in cols]+[0]*nr for j in range(nr)]
 vals=eliminate(B,[0]*ns+y)
 return sum(yj*lj for yj,lj in zip(y,vals[ns:]))*(-1)
for bound in (0,1):
 words=[w for w in product(range(8),repeat=2) if sum(a//2==2 for a in w)<=bound]
 jrows=list(product(range(4),repeat=2))
 G0=[[gm(x,y) for y in words] for x in words]
 D=[[column(x,y) for y in jrows] for x in words]
 y=[int(x==(0,0)) for x in jrows]
 full=cost(G0,D,y)
 occs=sorted({occ(w,8) for w in words})
 ro=sorted({occ(w,4) for w in jrows})
 invG=[[formula(v,w) for w in occs] for v in occs]
 invD=[[arrangements(v)*poly(v).get(r,0) for r in ro] for v in occs]
 invy=[int(r==(2,0,0,0)) for r in ro]
 assert full==cost(invG,invD,invy)>0

for ell in [(1,0),(2,1,4),(1,0,0,0),(6,2,-3,1,5)]:
 d=len(ell);c=min(x*x for x in ell);tot=sum(x*x for x in ell)
 assert d*c<=tot
 for k in range(1,9):assert F(c,tot)**k<=F(1,d)**k

print("eight exact original/accepted source pins")
print(f"{checks} exact contingency Gram entries; {rows} complete orbit row-sum controls")
print("two unrestricted-versus-invariant exact KKT comparisons")
print("actual q7 kernel identity; unit off-line fraction >= 1-d^(-k)")
print("no unbounded fixed-count nonvanishing inferred")
