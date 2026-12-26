#!/usr/bin/env python3
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import comb
import json,sys

s=json.load(sys.stdin)
pins={"w":"23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1",
"x":"b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915",
"q":"9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",
"v":"c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5",
"p":"f0f5cfa2f17c2145c347d9cc461dbdac044ce896e5e0f294ad56c8ce15a7ebd6",
"f":"99c085716776aa06dc308d3ad3cf7b1f7dd1537e1ce135623b6f051c45dfebca"}
assert set(s)==set(pins)
assert all(sha256(s[k].encode()).hexdigest()==v for k,v in pins.items())
for k,v in [('v','500d+2035e'),('q','left2'),('p','49/400'),('x','s_i=i\\omega/n'),('f','1.228')]:
 assert v in s[k]
u=(1,0); v=(1,1); ell4=(1,7)
assert tuple(a+7*b for a,b in zip((-6,0),v))==ell4
assert tuple(7*a-b for a,b in zip(v,ell4))==(6,0)
assert Q(3)+Q(2,5)>Q(1228,1000)
assert Q(3)+Q(5,6)>Q(1228,1000)
assert 2*(Q(3)+Q(2,5))>6
lo=(Q(3025,1000)+Q(5,6)-Q(1228,1000))/Q(79,10)
hi=(Q(31,10)+Q(6,5)+Q(9,100)-Q(78,100))/(6+Q(5,6))
assert lo>Q(332,1000) and lo-Q(1,8000)>Q(33,100)
assert hi<Q(529,1000) and hi+Q(1,8000)<Q(53,100)

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def tensor(a,b): return [x*y for x in a for y in b]
def inv(M):
 n=len(M)
 A=[[Q(x) for x in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(M)]
 for i in range(n):
  k=next(k for k in range(i,n) if A[k][i])
  A[i],A[k]=A[k],A[i]
  c=A[i][i]; A[i]=[x/c for x in A[i]]
  for j in range(n):
   if j!=i:
    c=A[j][i]; A[j]=[x-c*y for x,y in zip(A[j],A[i])]
 return [r[n:] for r in A]
r0=(1,-6); r1=(0,7); rt=(6,1)
assert dot(r0,rt)==0 and dot(r0,r0)==dot(rt,rt)==37
assert tuple((-42*x+7*y)/Q(37) for x,y in zip(r0,rt))==r1
cases=0
for n in range(1,7):
 for m in range(n+1):
  rows=[]; orth=[]
  for B in product(range(2),repeat=n):
   if sum(B)>m:continue
   a=[1];b=[1]
   for j in B:
    a=tensor(a,(r0,r1)[j])
    b=tensor(b,(r0,rt)[j])
   rows.append(a);orth.append(b)
  G=inv([[dot(a,b) for b in rows] for a in rows])
  z=[r[0] for r in rows] # old source is all left1
  direct=sum(z[i]*G[i][j]*z[j] for i in range(len(G)) for j in range(len(G)))
  ortho=sum(Q(r[0]**2,dot(r,r)) for r in orth)
  formula=Q(sum(comb(n,k)*36**k for k in range(m+1)),37**n)
  assert direct==ortho==formula
  cases+=1

# Exact size-free bounds: if m<=n/7, 128^m<=2^n.
assert 7*63<500 and (500-7*63)*4000>=1000
assert 2*(1+36*Q(1,128))/37==Q(41,592)
assert 3*Q(41,592)==Q(123,592)<1
assert 3*Q(12,37)==Q(36,37)<1
lam=(Q(1),-Q(8,51))
tags=[(1,0),(0,1),(1,1),(1,7)]
assert dot(lam,u)==1 and sum(dot(lam,z)**2 for z in tags)==Q(89,51)
assert 9*(1+36*Q(1,27))/37==Q(21,37)
assert Q(89,51)*Q(21,37)==Q(1869,1887)<1
for N in [4000,4001,4043,4199]:
 n=N-2;m=63*N//500
 assert 7*m<=n
 p=Q(sum(comb(n,k)*36**k for k in range(m+1)),37**n)
 assert 0<p<=Q(41,592)**n
 assert 3**N*p<=9*Q(123,592)**n

print("six exact source pins; true high q7 score and signed synthesis guards")
print(f"{cases} exact native high-row projected minima by two rational routes")
print("damped complement <=9*(123/592)^(N-2) on every held direction")
print("half and optional two-thirds degree upper bounds; fixed-width native strip guards")
print("no unprojected pair/full least gap inferred")
