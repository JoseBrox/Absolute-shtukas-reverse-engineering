#!/usr/bin/env python3
"""Independent determinantal divisors on the fixed signed moving-band leaves."""
from itertools import combinations, product
from math import gcd

r={'1+':(1,2,0),'1-':(1,0,0),'2+':(1,1,1),'2-':(0,1,0),'3+':(1,0,3),'3-':(0,0,1)}
T={
 'P1':(('1+','2+','3+'),('2+',4),('1-',4)),
 'H12':(('1-','2+','3+'),('2+',4),('1+',4)),
 'H23':(('1-','2-','3+'),('2-',4),('1+',4)),
}

def coeff(name,l):
 c={1:(1,0),3:(1,1),4:(1,7 if name=='2+' else 2)}[l]
 return tuple(x*y for x in r[name] for y in c)

def cols(tag,peak,replace):
 ns,discard,incoming=T[tag]
 a=[(n,j) for n in ns for j in (1,4 if peak or n.startswith('1') else 3)]
 if replace:
  old=(discard[0],4 if peak else 3)
  assert old in a and incoming not in a
  a[a.index(old)]=incoming
 return tuple(coeff(*x) for x in a)

def det(A):
 A=[list(row) for row in A]; prev=1; sign=1
 for j in range(len(A)-1):
  k=next((k for k in range(j,len(A)) if A[k][j]),None)
  if k is None:return 0
  if k!=j:
   A[j],A[k]=A[k],A[j];sign=-sign
  a=A[j][j]
  for i in range(j+1,len(A)):
   for k in range(j+1,len(A)):
    x=A[i][k]*a-A[i][j]*A[j][k]
    q,rem=divmod(x,prev);assert rem==0
    A[i][k]=q
   A[i][j]=0
  prev=a
 return sign*A[-1][-1]

def divisors(C):
 out=[1]
 for k in range(1,7):
  d=0
  for rs in combinations(range(6),k):
   for cs in combinations(range(6),k):
    d=gcd(d,det([[C[j][i] for j in cs] for i in rs]))
  out.append(d)
 assert all(out) and all(y%x==0 for x,y in zip(out,out[1:]))
 return out[1:],tuple(y//x for x,y in zip(out,out[1:]))

def red(cols,mod):
 return {tuple(sum(a*x[j] for a,x in zip(t,cols))%mod for j in range(6))
         for t in product(range(mod),repeat=len(cols))}

expected={
 ('P1',True):[(1,1,1,1,2,14),(1,1,1,2,2,12)],
 ('P1',False):[(1,1,1,1,1,2),(1,1,1,1,2,12)],
 ('H12',True):[(1,1,1,1,6,42),(1,1,1,2,6,12)],
 ('H12',False):[(1,1,1,1,3,6),(1,1,1,1,6,12)],
 ('H23',True):[(1,1,1,2,6,6),(1,1,1,2,6,12)],
 ('H23',False):[(1,1,1,1,3,6),(1,1,1,1,6,12)],
}
for tag,peak in product(T,(True,False)):
 ans=[divisors(cols(tag,peak,b)) for b in (False,True)]
 assert [s for d,s in ans]==expected[tag,peak]
 print(tag,'P_V' if peak else 'B_delta','determinantal divisors and invariant factors:',ans)

lo,hi=cols('H23',True,False),cols('H23',True,True)
assert hi[3]==tuple(x+2*y for x,y in zip(lo[1],lo[3]))
assert red(lo,2)==red(hi,2)
A,B=red(lo,4),red(hi,4)
assert B<A and {x[3] for x in A}=={0,2} and {x[3] for x in B}=={0}
print('H23 x P_V: identical full image mod 2; at mod 4 literal e2⊗e2 row has old {0,2}, repaired {0}.')
for peak in (True,False):
 lo,hi=cols('H12',peak,False),cols('H12',peak,True)
 A,B=red(lo,3),red(hi,3)
 assert len(A)==len(B)==3**4 and A!=B
 assert all((a[2]-a[4])%3==0 for a in A)
 assert (hi[3][2]-hi[3][4])%3==2
 print('H12',peak,'same length mod 3, different images detected by e2⊗e1 minus e3⊗e1.')

def row_gcd(C,j):
 return gcd(*(Ck[j] for Ck in C))
A,B=cols('H12',True,False),cols('H12',True,True)
assert [(row_gcd(A,j),row_gcd(B,j)) for j in (1,5,3)]==[(1,2),(1,6),(7,4)]
print('H12 x P_V named row gcds (e1⊗e2,e3⊗e2,e2⊗e2): 1→2,1→6,7→4.')
