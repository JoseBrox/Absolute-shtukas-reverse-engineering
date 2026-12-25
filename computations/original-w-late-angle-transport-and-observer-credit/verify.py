#!/usr/bin/env python3
"""AP28H exact controls; no native Hilbert realization or angles simulated.
Use STOCK_W AP28B_COMPANION AP28E_PRIMARY, or --stdin JSON fields w,b,e.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import itertools,json,sys
PINS=(
 (23524,'23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1'),
 (13691,'616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49'),
 (16293,'e3ad3278e6dfb9a78d746ab3e24b53144e1d761e61faafb040c2dce1e4c0c4b2'))
if sys.argv[1:]==['--stdin']:
 m=json.load(sys.stdin);assert set(m)=={'w','b','e'}
 inputs=[m[k].encode()for k in ('w','b','e')]
else:
 assert len(sys.argv)==4
 inputs=[Path(p).read_bytes()for p in sys.argv[1:]]
assert [(len(t),sha256(t).hexdigest())for t in inputs]==list(PINS)

r=F(1,192000000)
n=0
for m,lf,ef,sf,sg in itertools.product(
 (F(1,10**11),F(1,10**8),F(1,10**5),F(1,10)),
 (F(1,3),F(3,4),F(63,64)),(F(1,4),F(2,3),F(63,64)),
 (F(0),F(2,3),F(1)),(-1,0,1)):
 H=min(r/8,m/100)/2
 lam=lf*min(r/128,m/100)
 eta=ef*lam/16
 eps=eta/8
 sa=sf*H
 th=sg*eps
 # All near-earlier endpoints are measured relative to actual a0.
 A,B=-3*r/2,3*r/2
 assert A-eps<=A+sa-th<=A+H+eps
 assert B-eps<=B+sa+th<=B+H+eps
 assert A+H+eps<-r/8<r/8<B-eps
 assert F(4,5)*(H+eta/4)<F(33,8000)*m
 n+=1
assert n==324
assert F(5,12)-F(1,96000)>4*r
print("AP28H immutable inputs and 324 fixed native corridor bound checks; debit < 33/8000 of mu.")

for q in (2,3,7,9,27,49):
 for u,x,v,p,w in itertools.product(range(3),repeat=5):
  z=u+x+v
  a,b,c,d,e,f=-3*u,v,6*u,p,-z-2*u,4*z+w
  assert ((a+b+c+e)%q,(2*a+c+d)%q,(c+3*e+f)%q)==((-x)%q,p%q,(z+w)%q)
assert [(3*x)%9 for x in range(3)]==[0,3,6]
print("AP28H unchanged six rows, literal section and first-3 digit: 1458 finite arithmetic controls.")

def eye(n):return [[F(i==j)for j in range(n)]for i in range(n)]
def transpose(A):return [list(x)for x in zip(*A)]
def mp(A,B):
 BT=transpose(B)
 return [[sum(a*b for a,b in zip(u,v))for v in BT]for u in A]
def plus(A,B):
 return [[x+y for x,y in zip(u,v)]for u,v in zip(A,B)]
def det(A):
 A=[list(map(F,r))for r in A];n=len(A);out=F(1)
 for j in range(n):
  k=next((k for k in range(j,n)if A[k][j]),None)
  if k is None:return F(0)
  if k!=j:A[k],A[j]=A[j],A[k];out=-out
  p=A[j][j];out*=p
  for k in range(j+1,n):
   a=A[k][j]/p
   if a:A[k]=[x-a*y for x,y in zip(A[k],A[j])]
 return out
def gram(A):return mp(transpose(A),A)
def concat(A,B):return [x+y for x,y in zip(A,B)]
def trans(A,B):
 return F(det(gram(concat(A,B))),det(gram(A))*det(gram(B)))
def tensor(A,B):
 return [[a*b for a in r for b in t]for r in A for t in B]
M0=[[1,0],[0,1],[0,0],[0,0],[0,0]]
D0=[[1,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0]]
m=0;tensors=0
for a,b,c in itertools.product(range(-2,3),range(-1,2),range(-1,2)):
 K=[[a,b],[1,c],[c+1,a-1]]
 W=K+eye(2)
 G1=plus(eye(2),gram(K))
 G2=plus(eye(2),gram([K[-1]]))
 D=trans(M0,W)
 assert D==det(G2)/det(G1)
 assert D>=trans(D0,W)>0
 m+=1
 # Use nonorthonormal spectator Gram to test true multiplicity, not a rescaling of the original.
 if c==0:
  for T in ([[2]],[[2,1],[1,1]],[[2,0,1],[1,1,0],[0,1,2]]):
   k=len(T[0])
   assert trans(tensor(M0,T),tensor(W,T))==D**k
   tensors+=1
assert (m,tensors)==(45,45)
print("AP28H 45 fixed-graph Schur identities, subspace monotonicity and 45 exact tensor determinant checks.")
for a in range(1,20):
 K=[[a],[a]]
 # An unbounded full graph can have a uniformly bounded protected effective cost.
 assert F(1+a*a,1+2*a*a)>F(1,2)
print("AP28H projected log-tail localization control: discarded graph spill is not charged.")
