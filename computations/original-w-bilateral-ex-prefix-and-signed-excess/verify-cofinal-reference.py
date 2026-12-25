#!/usr/bin/env python3
"""FN actual EX endpoint identities and independent delayed-floor controls."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product

r=F(1);w=F(1,16);kap=F(1,16);lam=F(1,256)
def subset(A,B):return B[0]<=A[0] and A[1]<=B[1]
def meet(A,B):return max(A[0],B[0])<min(A[1],B[1])
def width(A):return A[1]-A[0]
scenes=charges=0
for n,theta in product(range(9,24),(F(-1,131072),F(0),F(1,131072))):
 a=lambda x:-3*r/2+w*x-theta
 b=lambda x:3*r/2+w*x+theta
 A=lambda x:(a(x),b(x))
 T=lambda x:(-r+kap*w*x+theta,r-kap*w*x-theta)
 C=lambda x:(a(x),b(1-x))
 small=(-lam/2+theta,lam/2-theta)
 for t in range(1,(n+1)//2):
  u=F(t,n)
  assert u<F(1,2)
  assert a(u)<=a(1-u)<a(1)<b(1-u)
  assert subset(small,T(1))
  for m in (3,5,7,9,13):
   R=[F(j,m-1)for j in range(m)]
   cells=defaultdict(list)
   for x in R:
    if u<=x<=1-u:
     assert subset(A(x),C(u)) and subset(small,T(x))
     continue
    g=F(-((-x*n)//1),n)
    assert x<=g and g-x<F(1,n)
    if x==g:continue
    edge=C(u)if x<u and g==u else A(g)
    src=small if x<u and g==u else T(g)
    sgn=0 if x<u else 1
    assert a(g)==edge[0] and subset(src,T(x))
    cells[sgn,g].append((x,edge))
   E=[]
   for (sgn,g),items in sorted(cells.items()):
    x0=min(x for x,_ in items);Z=(a(x0),a(g))
    room=(a(0),a(u))if not sgn else (a(1-u),a(1))
    assert subset(Z,room)
    for x,head in items:
     assert not meet(Z,head)
     assert subset(A(x),(Z[0],head[1])) and Z[1]==head[0]
    E.append(Z)
   assert all(not meet(Y,Z)for i,Y in enumerate(E)for Z in E[i+1:])
   assert sum(map(width,E),F(0))<=w*min(2*u,F(m-2,n))
   scenes+=1;charges+=len(E)
 for q in (F(1,10),F(1,6),F(1,3),F(2,5)):
  for k in (F(1,9),F(1,5),F(1,4)):
   u,v=sorted((q,k));AA,BB=C(u),C(v)
   assert subset(BB,AA)
   strips=((AA[0],BB[0]),(BB[1],AA[1]))
   assert sum(map(width,strips))==2*w*(v-u)
   assert all(not meet(EE,BB)for EE in strips)

def img(cols,m):
 return {tuple(sum(d*v[i]for d,v in zip(x,cols))%m for i in range(len(cols[0])))
         for x in product(range(m),repeat=len(cols))}
def red(S,m):return {tuple(t%m for t in x)for x in S}
def lg(x,p):
 n=0
 while x%p==0:x//=p;n+=1
 assert x==1
 return n
cases=smaller=nonliteral=0
for p,J,j,s,a,d,c in product((2,3),(2,3),(1,),(1,2),(0,1),(0,1),(0,1)):
 m=p**J;n=p**j
 # Single primitive missing strip E=second axis, local finer graph y=sx.
 P=img([(p**a,p**d),(0,p**c)],m)
 Q={ (x,y)for x,y in P if (y-s*x)%m==0 }
 D={(y-s*x)%m for x,y in P}
 lo=lg(len(red(P,n)),p)-lg(len(red(Q,n)),p)
 intrinsic=lg(len(D),p)-lg(len({p**j*d%m for d in D}),p)
 cap=lg(len({d for d in D if p**j*d%m==0}),p)
 assert lg(len(P),p)-lg(len(Q),p)==lg(len(D),p)
 assert 0<=lo<=intrinsic==cap<=j
 smaller+=lo<intrinsic
 nonliteral+=D!={y for x,y in P if not x}
 cases+=1
assert smaller and nonliteral
print('FN rational actual EX reference band controls:',scenes,'rosters;',charges,'distinct charged supports')
print('FN exact delayed subgroup quotient/ambient multiplication controls:',cases,'cases; strict low-floor credits',smaller)
print('FN genuine cofinal rank profile is not numerically evaluated; no unrestricted weighted fresh sum.')
