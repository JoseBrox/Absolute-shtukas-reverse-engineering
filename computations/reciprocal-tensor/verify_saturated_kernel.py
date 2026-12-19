
import sys,json,subprocess
from math import gcd,lcm
from fractions import Fraction as Q
import time,os
m=int(sys.argv[2]); h=int(sys.argv[3])
D=json.loads(subprocess.check_output(['node',sys.argv[1],str(m),str(h)]))
assert (D['m'],D['i'])==(m,h)
n=len(D['unknowns'])
def prim(A):
 if not A:return A
 g=gcd(*A.values())
 if A[min(A)]<0:g=-g
 return {c:v//g for c,v in A.items()} if g!=1 else A
def reduce(A):
 B={}
 elim=0
 for a in A:
  a={j:v for j,v in a if v}
  while a:
   j=min(a)
   if j not in B:
    B[j]=prim(a)
    break
   b=B[j];p=b[j];q=a[j];g=gcd(p,q);p//=g;q//=g
   if p!=1:a={j:x*p for j,x in a.items()}
   for j0,x in b.items():
    z=a.get(j0,0)-q*x
    if z:a[j0]=z
    elif j0 in a:del a[j0]
   a=prim(a)
   elim+=1
 return B,elim
def ints_kernel(B,n):
 F=sorted(set(range(n))-B.keys());P=sorted(B.keys(),reverse=True)
 allx=[]
 for f in F:
  x={f:Q(1)}
  for p in P:
   y=-sum(a*x[j] for j,a in B[p].items() if j!=p and j in x)
   if y:x[p]=y/B[p][p]
  d=lcm(*(a.denominator for a in x.values()))
  allx.append([int(x.get(j,0)*d) for j in range(n)])
 return allx
def sat(X):
 X=[x.copy() for x in X]
 n=len(X[0]); nD=0
 while True:
  B={};a0=None
  for i,x in enumerate(X):
   a=sum(1<<j for j,t in enumerate(x) if t%2); c=1<<i
   while a:
    j=(a&-a).bit_length()-1
    if j not in B:B[j]=(a,c);break
    b,d=B[j];a^=b;c^=d
   if not a:
    a0=i
    assert (c>>i)&1
    y=[sum(X[u][j] for u in range(len(X)) if (c>>u)&1) for j in range(n)]
    assert all(v%2==0 for v in y)
    X[i]=[v//2 for v in y];nD+=1
    break
  if a0 is None:return X,nD
def unit_rref(A,order):
 R=[v.copy() for v in A];k=0;P=[]
 for j in order:
  u=next((x for x in range(k,len(R)) if abs(R[x][j])==1),None)
  if u is None:
   assert not any(v[j] for v in R[k:]),('nonunit structure',j)
   continue
  R[u],R[k]=R[k],R[u]
  if R[k][j]==-1:R[k]=[-x for x in R[k]]
  for t,v in enumerate(R):
   if t!=k and v[j]:
    c=v[j];R[t]=[u-c*w for u,w in zip(v,R[k])]
  P.append(j);k+=1
 return R[:k],P
def target():
 S=[i for i in range(64) if D['sourceSigns'][i]&h]
 T=[i for i in range(64) if D['targetSigns'][i]&h]
 B,P=unit_rref(D['sourcePartnerGenerators'],S+[i for i in range(64) if i not in S])
 K=[r for r in B if not any(r[j] for j in S)]
 assert len(P)==48 and len(K)==33 and sum(j in S for j in P)==15
 B,P=unit_rref([[v[j] if j in T else 0 for j in range(64)] for v in D['targetPartnerGenerators']],T)
 C=[j for j in T if j not in P]
 assert len(P)==15 and len(C)==33
 u=D['unknowns']
 # 1089 row forms, indexed by source K vector and free target quotient coordinate.
 rows=[]
 for v in K:
  for t in C:
   z=[int(j==t) for j in range(64)]
   for b,j in zip(B,P):z[j]-=b[t]
   R=[(k,v[i]*z[j]) for k,(i,j) in enumerate(u) if i not in S and v[i] and z[j]]
   rows.append(R)
 return rows
def rank2(X):
 B={}
 for a in X:
  while a:
   j=(a&-a).bit_length()-1
   if j in B:a^=B[j]
   else:B[j]=a;break
 return len(B)
start=time.monotonic()
rows=[v['R'] for v in D['rows']]
B,steps=reduce(rows)
print('rational rank',len(B),'numvars',n,'eliminations',steps,'stored nnz',sum(map(len,B.values())),'pivot maxbits',max(abs(v).bit_length() for b in B.values() for v in b.values()),'secs',time.monotonic()-start,flush=True)
free=sorted(set(range(n))-B.keys()); X=ints_kernel(B,n)
print('raw null count',len(X),'maxbits',max(abs(v).bit_length() for b in X for v in b),'secs',time.monotonic()-start,flush=True)
assert all(not sum(v*x[j] for j,v in r) for x in X for r in rows)
X,ns=sat(X)
print('2-sat iterations',ns,'maxbits',max(abs(v).bit_length() for b in X for v in b),'secs',time.monotonic()-start,flush=True)
assert all(not sum(v*x[j] for j,v in r) for x in X for r in rows)
T=target()
def to_bits(w):return sum(1<<j for j,y in enumerate(w) if y%2)
Tx=[[sum(x[j]*v for j,v in r) for r in T] for x in X]
Z=[to_bits(x) for x in Tx]
print('actual integral kernel target rank mod2',rank2(Z),'target nonzero vectors',sum(x!=0 for x in Z),'secs',time.monotonic()-start,flush=True)

assert len(X)==(239 if m==3 else 165)
assert ns==(2 if m==3 else 0)
assert rank2(Z)==(201 if m==3 else 161)
