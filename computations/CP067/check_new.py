"""CP-067 algebraic tests. Not a prismatic, Galois, or analytic proof."""
from math import comb,isqrt,prod
from itertools import product
import random
from fractions import Fraction

def conv(a,b,m,N):
 c=[0]*N
 for i,x in enumerate(a):
  for j,y in enumerate(b[:N-i]):c[i+j]=(c[i+j]+x*y)%m
 return c

def compose(f,g,m,N):
 v=[0]*N
 for a in reversed(f):
  v=conv(v,g,m,N);v[0]=(v[0]+a)%m
 return v
rng=random.Random(67)
for _ in range(100):
 f=[0,0,1]+[rng.randrange(2) for _ in range(21)]
 v=[0,1]+[0]*22
 for r in range(1,6):
  v=compose(f,v,2,24)
  assert all(x==0 for x in v[:min(2**r,24)])
  if r<=4:assert v[2**r]==1
 assert not any(v)
print('Lag five and ordinary sharpness: 100 truncated series')

def det(A):
 A=[list(map(Fraction,row)) for row in A];n=len(A);d=1
 for i in range(n):
  j=next((j for j in range(i,n) if A[j][i]),None)
  if j is None:return 0
  if j!=i:A[i],A[j]=A[j],A[i];d=-d
  p=A[i][i];d*=p
  for j in range(i+1,n):
   t=A[j][i]/p
   for k in range(i+1,n):A[j][k]-=t*A[i][k]
  
 return int(d)
ct=0
for k in range(1,8):
 for _ in range(80):
  v=[(rng.randrange(-7,8),rng.randrange(-7,8)) for i in range(k+1)]
  A=[[comb(k,j)*a**(k-j)*b**j for a,b in v] for j in range(k+1)]
  rhs=prod(comb(k,j) for j in range(k+1))*prod(v[i][0]*v[j][1]-v[i][1]*v[j][0] for i in range(k+1) for j in range(i+1,k+1))
  assert det(A)==rhs;ct+=1
print('Homogeneous symmetric-power determinants:',ct)

def vp(a,p):
 if not a:return 0
 v=0
 while a%p==0:a//=p;v+=1
 return v

def sym(g,k):
 a,b,c,d=g
 return [[sum(comb(k-j,s)*comb(j,i-s)*a**(k-j-s)*c**s*b**(j-i+s)*d**(i-s) for s in range(k-j+1) if 0<=i-s<=j) for j in range(k+1)] for i in range(k+1)]
ct=0
for p in range(3,180,2):
 if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
 for a in range(-isqrt(4*p),isqrt(4*p)+1):
  if (a-1-p)%4:continue
  F=(1,2,(a-1-p)//2,a-1)
  S=sym(F,4);M=[[int(i==j)-S[i][j] for j in range(5)] for i in range(5)]
  D=det(M);assert D!=0
  # Max denominator exponent of M^{-1} equals largest 2-primary Smith exponent.
  m=max(vp(D,2)-vp(det([[M[r][c] for c in range(5) if c!=j] for r in range(5) if r!=i]),2) for i in range(5) for j in range(5) if det([[M[r][c] for c in range(5) if c!=j] for r in range(5) if r!=i]))
  assert 2**m<=128*p**6;ct+=1
print('Good-prime exponent-bound tests:',ct)
ct=0
for w,s,J in product((3,5,7,11,101),range(13),range(15)):
 u=w*2**s
 vals=[(1,1),(w,w-1)] + [(2**j,2**(j-1)) for j in range(1,s+1)]+[(w*2**j,(w-1)*2**(j-1)) for j in range(1,s+1)]
 assert sum(v for _,v in vals)==u
 assert sum(v for d,v in vals if d>2**s and d*w//w%w==0 and d*2**J<=u)<=Fraction(u,2**J)
 # sum of high-order factors with j<=s-J, including when w<=2**s
 assert sum(v for d,v in vals if d%w==0 and d*2**J<=u)<=Fraction(u,2**J)
 ct+=1
print('Prime-exponent tail totient tests:',ct)
