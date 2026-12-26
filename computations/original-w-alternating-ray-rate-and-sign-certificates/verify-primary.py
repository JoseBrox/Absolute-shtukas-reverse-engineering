#!/usr/bin/env python3
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import factorial, prod, comb
import json,sys

s=json.load(sys.stdin)
pins=dict(r="bb00043362dea1f5d1c4c7eac7a03d1b8edaa7c1af4f83c6f790189a87ceee70",
b="3fae56563cbdfae71f1d68f4749160dbb1c30bc75be126b402dcb9333d8d539c",
y="ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568")
assert set(s)==set(pins)
assert all(sha256(s[k].encode()).hexdigest()==v for k,v in pins.items())

def partitions(m,d,upper=None):
 if not d:
  if m==0:yield ()
  return
 for j in range(min(m, m if upper is None else upper),-1,-1):
  for t in partitions(m-j,d-1,j):yield (j,)+t

def dims(l):
 d=len(l);m=sum(l)
 hook=prod((l[i]-j)+sum(r>j for r in l[i+1:]) for i in range(d) for j in range(l[i]))
 f=Q(factorial(m),hook)
 D=prod(Q(l[i]-l[j]+j-i,j-i) for i in range(d) for j in range(i+1,d))
 assert f.denominator==D.denominator==1
 return int(f),int(D)

sizes=shapes=0;tails=0
for d in range(1,6):
 for m in range(1,22):
  z=0; bound=(m+d)**(d*(d-1))
  entries=[]
  for l in partitions(m,d):
   f,D=dims(l)
   multi=factorial(m)//prod(factorial(j) for j in l)
   assert f<=multi and D<=bound
   assert dims(tuple(l[0]-x for x in l[::-1]))[1]==D
   assert sum(l[j]-l[-1] for j in range(d))==m-d*l[-1]
   entries.append((l,f*D,multi))
   z+=f*D;shapes+=1
  assert z==d**m;sizes+=1
  # The exact combinatorial domination before the elementary Chernoff step.
  for e in [Q(1,7),Q(1,3)]:
   W=[(n,t) for l,n,t in entries if any(abs(Q(x,m)-Q(1,d))>e for x in l)]
   assert sum(n for n,t in W)<=bound*sum(t for n,t in W)
   tails+=1

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def tensor(a,b):return [x*y for x in a for y in b]
def basis(v):
 z=[0]*8
 z[4*v[0]+2*v[1]+v[2]]=1
 return z
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(k,a):return [k*x for x in a]
u=add(basis((0,0,1)),scale(-Q(1,2),add(basis((1,0,0)),basis((0,1,0)))))
v=list(reversed(u))
assert dot(u,v)==0 and dot(u,u)==dot(v,v)==Q(3,2)
# Direct determinant isotype in four slots by two products of two alternants.
def rect(i,j,k,l):
 w=[]
 for t in product(range(2),repeat=4):
  w.append((int(t[i]==0 and t[j]==1)-int(t[i]==1 and t[j]==0))*
           (int(t[k]==0 and t[l]==1)-int(t[k]==1 and t[l]==0)))
 return w
R=(rect(0,1,2,3),rect(0,2,1,3))
G=[[dot(r,t) for t in R] for r in R]
detG=G[0][0]*G[1][1]-G[0][1]**2
assert detG>0
project=0
for a,b in product(range(-4,5),repeat=2):
 if not a and not b:continue
 y=add(scale(a,u),scale(b,v))
 for x,ratio in [([b,a],Q(1,2)),([a,-b],0)]:
  target=tensor(y,x)
  p,q=[dot(target,r) for r in R]
  observed=Q(G[1][1]*p*p-2*G[0][1]*p*q+G[0][0]*q*q,detG)
  assert observed==ratio*dot(target,target)
  project+=1
for x in [(1,0),(0,1),(2,3)]:
 y=tensor((0,1,-1,0),x)
 assert all(sum(a for a,w in zip(y,product(range(2),repeat=3)) if sum(w)==d)==0 for d in range(4))

def mscale(c,A):return [[c*x for x in r] for r in A]
def msub(A,B):return [[x-y for x,y in zip(r,s)] for r,s in zip(A,B)]
def psd(A):
 return A[0][0]>=0 and A[1][1]>=0 and A[0][1]==A[1][0] and A[0][0]*A[1][1]>=A[0][1]**2
cases=0
# A noncommuting fixed-shape numerical control of (6), not a physical model.
for k,v,D in product(range(1,8),range(-2,3),range(1,5)):
 # q_R(lambda_1,c-)/(9D), q_R(lambda_ell,c+),
 # q_P(lambda_1,c-)/(9D), q_P(lambda_ell,c+)
 a,b,c,d=Q(1,100*k*D),Q(1,5*k),Q(1,150*k*D),Q(1,7*k)
 P=[[2*c,Q(v,16)*c],[Q(v,16)*c,3*c]]
 R0=[[b/2,Q(1,8)*b],[Q(1,8)*b,2*b/3]]
 Id=[[1,0],[0,1]]
 assert psd(msub(P,mscale(c,Id))) and psd(msub(mscale(d,Id),P))
 assert psd(msub(R0,mscale(a,Id))) and psd(msub(mscale(b,Id),R0))
 assert psd(msub(R0,P))
 assert psd(msub(R0,mscale(max(1,a/d),P)))
 assert psd(msub(mscale(b/c,P),R0))
 cases+=1

lam=(Q(1),-Q(8,51))
assert sum(dot(lam,w)**2 for w in [(1,0),(0,1),(1,1),(1,7)])==Q(89,51)
print("three exact native proof pins")
print(f"{sizes} held tensor dimensions; {shapes} shapes; {tails} exact exceptional-count envelopes")
print(f"{project} exact determinant-complement projections in actual tensor coordinates")
print(f"{cases} exact two-form finite shape bounds; original q7 reader")
print("no native sign inferred from finite algebra controls")
