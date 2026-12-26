#!/usr/bin/env python3
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
import json, sys

a=json.load(sys.stdin)
pins=dict(w="23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1",n="55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c",x="b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915",q="9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",s="f0f5cfa2f17c2145c347d9cc461dbdac044ce896e5e0f294ad56c8ce15a7ebd6",t="a743dee2a5de9c337c40612e04cd49b67ec73f55158f75a631f475ab0fcff209")
assert set(a)==set(pins)
assert all(sha256(a[k].encode()).hexdigest()==v for k,v in pins.items())
for k,s in [('x','s_i=i\\omega/n'),('s','240 N h'),('t','d_2/N'),('q','left2')]:
 assert s in a[k],(k,s)
for q in [2,7]:
 v1=(1,0); v3=(1,1); v4=(1,q)
 assert tuple(F(q-1,q)*p+F(1,q)*r for p,r in zip(v1,v4))==v3

V=F(2,5); A=F(5,6); cut=F(-7,20)
assert min(2*(cut+V),2*cut+V+A)==F(1,10)
assert min(2*(F(-38,100)+V),2*F(-38,100)+V+A)==F(1,25)
assert F(240,10000)<F(1,25)
assert F(-1)+F(6,5)+F(9,100)==F(29,100)<F(3,10)<F(78,100)
assert F(59,100)*(2+A)-F(41,100)*F(14,100)>F(8,5)>F(1228,1000)
cases=0
for N in [2000,2001,2007,3000,4096,10000,50001]:
 for gamma in [F(1,100),F(1,30),F(1,20),F(1,10)]:
  ell=(gamma*N).__ceil__()
  lo=(F(3,25)*N).__floor__()+1
  assert lo-ell+1>0 and F(round(F(2,5)*N),N)<=F(41,100)
  for k in [1,2,ell//2]:
   if 1<=k<=ell//2:
    assert F(comb(N,k),comb(ell,k)) <= (2/gamma)**k
    cases+=1

# Small exact occurrence routing, physical sides are fixed along each path.
rows={}
for source in product([1,3,4],repeat=5):
 U=[i for i in range(5) if source[i]==3 and i!=1]
 if len(U)<2: continue
 cs=0
 for i in U:
  q=2 if i==0 else 7
  for new,c in [(1,F(q-1,q)),(4,F(1,q))]:
   word=source[:i]+(new,)+source[i+1:]
   rows[word]=rows.get(word,F(0))+c/len(U)
   cs+=c/len(U)
 assert cs==1
assert max(rows.values())<=F(5,2)

def tr(M): return list(map(list,zip(*M)))
def mul(M,N): return [[sum(x*y for x,y in zip(row,col)) for col in tr(N)] for row in M]
def add(M,N): return [[x+y for x,y in zip(r,s)] for r,s in zip(M,N)]
def neg(M): return [[-x for x in r] for r in M]
def I(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def inv(M):
 R=[[F(x) for x in r]+s for r,s in zip(M,I(len(M)))]
 for i in range(len(M)):
  j=next(j for j in range(i,len(M)) if R[j][i])
  R[i],R[j]=R[j],R[i]
  d=R[i][i]; R[i]=[x/d for x in R[i]]
  for j in range(len(M)):
   if j!=i:
    d=R[j][i]; R[j]=[x-d*y for x,y in zip(R[j],R[i])]
 return [r[len(M):] for r in R]
Q=[[F(2),F(0)],[F(0),F(1)]]
# B0 basis is (1,1,0),(0,0,1), and Q is its inherited Gram.
P=[[1,0],[1,0],[0,1]]
trials=0
for a0,b0,c0 in product(range(-2,3),repeat=3):
 E=[[a0,1,b0],[0,b0,c0],[1,-1,0]]
 assert mul(E,P)[2]==[0,0]
 L=mul(E,P)[:2]
 C=add(I(2),mul(mul(L,inv(Q)),tr(L)))
 direct=add(I(2),neg(mul(mul(L,inv(add(Q,mul(tr(L),L)))),tr(L))))
 assert direct==inv(C)
 for v in [[[1],[0]],[[1],[1]],[[0],[1]]]:
  b=neg(mul(mul(inv(add(Q,mul(tr(L),L))),tr(L)),v))
  z=add(v,mul(L,b))
  actual=add(mul(tr(z),z),mul(mul(tr(b),Q),b))[0][0]
  assert actual==mul(mul(tr(v),direct),v)[0][0]
  assert (actual<mul(tr(v),v)[0][0])==any(r[0] for r in mul(tr(L),v))
 trials+=1

print("six exact source pins; actual q=2,7 signed substitutions")
print("same-word score upgrade >=1/10; hostile 1/25 > 3/125")
print(f"{cases} exact drift/dense-edit row bounds; {len(rows)} receiving word controls")
print(f"{trials} exact conditioned quotients; high read alone does not imply a held gap")
print("native fixed-mesh residual scope: h=sigma/(10000N), no new prime section")
