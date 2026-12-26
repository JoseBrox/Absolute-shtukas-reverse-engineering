#!/usr/bin/env python3
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations, product
from math import factorial, prod
import json,sys

s=json.load(sys.stdin)
pins=dict(o="9499d81eeda0f330a24f9d1a24eef7cffeb056e85547dc64429439f8dc7f7837",
a="ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568",
q="9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe")
assert set(s)==set(pins)
assert all(sha256(s[k].encode()).hexdigest()==v for k,v in pins.items())

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def fillers(shape):
 i=0;rows=[]
 for l in shape:
  rows.append(tuple(range(i,i+l)));i+=l
 return rows
def shape_cols(R):return [tuple(r[j] for r in R if j<len(r)) for j in range(len(R[0]))]
def young(w,shape):
 R=fillers(shape);C=shape_cols(R)
 ret=defaultdict(Q)
 for cc in product(*(permutations(range(len(c))) for c in C)):
  s=prod(sign(p) for p in cc);v=list(w)
  for c,p in zip(C,cc):
   for j,k in enumerate(p):v[c[j]]=w[c[k]]
  for rr in product(*(permutations(range(len(r))) for r in R)):
   z=v[:]
   for r,p in zip(R,rr):
    for j,k in enumerate(p):z[r[j]]=v[r[k]]
   ret[tuple(z)]+=Q(s,prod(factorial(len(r)) for r in R))
 return {w:x for w,x in ret.items() if x}
def rowkey(w,shape,d):
 return tuple(sum(w[j]==a for j in r) for r in fillers(shape) for a in range(d))
def rowsum(Y,shape,d):
 ret=defaultdict(Q)
 for w,v in Y.items():ret[rowkey(w,shape,d)]+=v
 return {w:x for w,x in ret.items() if x}
def detpol(w,shape,d):
 q={(0,)*(d*len(shape)):1}
 for col in shape_cols(fillers(shape)):
  h=len(col);P=defaultdict(int)
  for p in permutations(range(h)):
   z=[0]*(d*len(shape))
   for j,k in enumerate(p):z[j*d+w[col[k]]]+=1
   P[tuple(z)]+=sign(p)
  T=defaultdict(int)
  for a,x in q.items():
   for b,y in P.items():T[tuple(i+j for i,j in zip(a,b))]+=x*y
  q={w:x for w,x in T.items() if x}
 return q

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def tr(M):return list(map(list,zip(*M)))
def mul(M,N):return [[dot(a,b) for b in tr(N)] for a in M]
def inv(M):
 d=len(M);z=[[Q(x) for x in r]+[Q(j==i) for j in range(d)] for i,r in enumerate(M)]
 for i in range(d):
  j=next(j for j in range(i,d) if z[j][i]);z[i],z[j]=z[j],z[i]
  c=z[i][i];z[i]=[x/c for x in z[i]]
  for j in range(d):
   if j!=i:
    c=z[j][i]
    if c:z[j]=[x-c*y for x,y in zip(z[j],z[i])]
 return [r[d:] for r in z]
def det(M):
 z=[[Q(x) for x in r] for r in M];v=Q(1)
 for i in range(len(z)):
  j=next(j for j in range(i,len(z)) if z[j][i])
  if j!=i:z[i],z[j]=z[j],z[i];v=-v
  c=z[i][i];v*=c;z[i]=[x/c for x in z[i]]
  for j in range(i+1,len(z)):
   a=z[j][i]
   if a:z[j]=[x-a*y for x,y in zip(z[j],z[i])]
 return v
def basis(vectors):
 keep=[];rows=[]
 for a in vectors:
  q=list(map(Q,a))
  for j,b in rows:
   c=q[j]
   if c:q=[x-c*y for x,y in zip(q,b)]
  where=[j for j,x in enumerate(q) if x]
  if where:
   j=where[0];c=q[j];rows.append((j,[x/c for x in q]));keep.append(a)
 return keep

matches=0
for shape in [(2,1),(3,1),(2,2),(2,1,1),(1,1,1)]:
 for d in (2,3):
  for w in product(range(d),repeat=sum(shape)):
   assert rowsum(young(w,shape),shape,d)==detpol(w,shape,d)
   matches+=1
# Exact dimensions for a primitive Young image in two/three-letter tensors.
for shape,d,expected in [((2,1),2,2),((2,1),3,8),((2,2),3,6),((1,1,1),2,0),((1,1,1),3,1)]:
 W=list(product(range(d),repeat=sum(shape)))
 B=[]
 for w in W:
  v=young(w,shape);B.append([v.get(x,0) for x in W])
 assert len(basis(B))==expected

# A complete entangled algebra control, with ordered active alternatives
# and an admission condition that depends jointly on active index and filler weight.
E=list(product(range(3),repeat=3));F=list(product(range(2),repeat=3))
H=[[2,1,0],[1,2,1],[0,1,2]]; K=[[2,1],[1,2]]
A=[[1,0,1],[0,1,2]]
EH=[[prod(H[i][j] for i,j in zip(e,f)) for f in E] for e in E]
FA=[[prod(A[i][j] for i,j in zip(f,e)) for e in E] for f in F]
def incl(W,shape,actual):
 v=[]
 if shape is None:return [[Q(i==j) for j in range(len(W))] for i,w in enumerate(W) if actual(w)]
 for w in W:
  if actual(w):
   p=young(w,shape);v.append([p.get(t,0) for t in W])
 return basis(v)
def covariance_det(shape,bound):
 U=[(a,u) for a in range(2) for u in incl(E,shape,lambda w:w.count(2)<=a+bound)]
 Y=[(a,y) for a in range(2) for y in incl(F,shape,lambda w:True)]
 Gram=[[K[a][b]*dot(u,[dot(r,v) for r in EH]) for b,v in U] for a,u in U]
 Out=[[int(a==b)*dot(y,[dot(r,u) for r in FA]) for b,u in U] for a,y in Y]
 C=mul(mul(Out,inv(Gram)),tr(Out))
 return det(C)
R=lambda shape:covariance_det(shape,1)/covariance_det(shape,0)
assert R(None)==R((3,))*R((2,1))**2
assert R(None)>1

print("three exact native proof pins")
print(f"{matches} direct Young images = products of column minors; five exact dimensions")
print("full entangled relative determinant = Specht-weighted block product")
print("ordered active admission and nonorthogonal factor Gram both retained")
print("no native strictness or asymptotic sign inferred")
