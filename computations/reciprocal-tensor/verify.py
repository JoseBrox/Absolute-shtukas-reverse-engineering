from fractions import Fraction as Q
from itertools import product, permutations
labels=range(1,16); hs=range(1,8)
dot=lambda x,y:(x&y).bit_count()%2
I=[tuple(+ (i==j) for j in range(8)) for i in range(8)]
zero=(0,)*8
comb={x:[I[y] for y in hs if dot(x,y)] if x<8 else [tuple([1]+[-dot(x^8,y) for y in hs])] for x in labels}
def unique_eq(M,b):
 A=[list(map(Q,v))+[Q(t)] for v,t in zip(M,b)]
 j=0
 for i in range(8):
  l=next((k for k in range(j,len(A)) if A[k][i]),None)
  if l is None:return None
  A[l],A[j]=A[j],A[l];u=A[j][i];A[j]=[w/u for w in A[j]]
  for k in range(len(A)):
   if k==j:continue
   u=A[k][i]
   if u:A[k]=[w-u*t for w,t in zip(A[k],A[j])]
  j+=1
 if any(row[-1] for row in A[8:]):return None
 return tuple(row[-1] for row in A[:8])
E={}
for x,k in product(labels,repeat=2):
 if not dot(x,k):continue
 M=[]
 if x>=8:
  C=[w for l in labels if not dot(l,k) for w in comb[l]]
  row=unique_eq(comb[x]+C,[1]+[0]*len(C))
  assert row is not None
  E[x,k]=[[a*z for z in comb[x][0]] for a in row]
 else:
  xs=[y for y in hs if dot(x,y)]
  for y in xs:
   high=comb[x]
   low_miss=[I[z] for z in hs if not dot(x,z) and any(not dot(k,l) and dot(l,z) and not dot(l,y) for l in hs)]
   outer=[comb[l][0] for l in labels if l>=8 and not dot(k,l)]
   row=unique_eq(high+low_miss+outer,[v[y] for v in high]+[0]*(len(low_miss)+len(outer)))
   assert row is not None
   M.append((y,row))
  E[x,k]=[[next((a[i] for j,a in M if j==z),0) for z in range(8)] for i in range(8)]
 assert all(Q(v).denominator==1 for row in E[x,k] for v in row)
 E[x,k]=[tuple(map(int,row)) for row in E[x,k]]
def apply(M,v):return tuple(sum(a*b for a,b in zip(v,col)) for col in zip(*M))
def member(x,v):
 if x<8:return v[0]==0 and all(not v[y] or dot(x,y) for y in hs)
 return v==tuple(v[0]*a for a in comb[x][0])
checked=0
for (x,k),e in E.items():
 assert all(member(x,w) for w in e) and all(apply(e,w)==w for w in comb[x])
 assert all(member(l,apply(e,w)) for l in labels if not dot(l,k) for w in comb[l])
 for (y,l),f in E.items():
  if dot(k,y) or dot(l,x):continue
  assert [apply(e,v) for v in f]==[apply(f,v) for v in e]
  checked+=1
print('independent exact comb natural retractions',len(E),'ordered compatible e pairs',checked)

from itertools import product
import json,subprocess,sys
# Usage: python verify.py /path/to/equations.js /path/to/unit-arrows.json
with open(sys.argv[2]) as source:CERT=json.load(source)
def unitrows(R, order):
 V=[list(v) for v in R];j=0;P=[]
 for b in order:
  i=next((k for k in range(j,len(V)) if abs(V[k][b])==1),None)
  if i is None:
   assert not any(v[b] for v in V[j:]),('nonunit base pivot',b)
   continue
  V[j],V[i]=V[i],V[j]
  if V[j][b]==-1:V[j]=[-x for x in V[j]]
  for k,v in enumerate(V):
   if k==j:continue
   c=v[b]
   if c:V[k]=[x-c*y for x,y in zip(v,V[j])]
  P.append(b);j+=1
 return V[:j],P
def ntunit(A): # exact inverse, vectors in A are columns
 T=list(map(list,zip(*A)))
 R,P=unitrows([v+list(I[j]) for j,v in enumerate(T)],range(8))
 assert P==list(range(8))
 return [v[8:] for v in R]
def tau(a,b,i):return a^(b if a&i else 0)
def pullm(m):
 pos=(m&-m); A=[]; power=1
 for x in [1,2,4,8]:
  if x==pos:A.append(8)
  else:
   A.append(power+(8 if x&m else 0));power*=2
 def g(l):
  z=0
  for i,t in enumerate(A):
   if l>>i&1:z^=t
  return z
 return g
def tensor(a,b):return tuple(x*y for x in a for y in b)
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def extract(g):
 es=[E[g(h),next(k for k in labels if all(dot(k,g(l))==bool(l&h) for l in labels))] for h in [1,2]]
 A=[];words=[]
 for w in range(4):
  U=[]
  for a in I:
   for j,e in enumerate(es):
    b=apply(e,a)
    a=b if w>>j&1 else minus(a,b)
   U.append(a)
  V,P=unitrows(U,range(8));A.extend(V);words.extend([w]*len(P))
 Q0=ntunit(A)
 for i,a in enumerate(A):
  for j,e0 in enumerate(es):
   assert apply(e0,a)==(tuple(a) if words[i]>>j&1 else zero)
 def coord(v):return tuple(sum(a*b for a,b in zip(w,v)) for w in Q0)
 cols={l:[tensor(coord(v),e) for v,e in product(comb[g(l)],I)]+[tensor(e,coord(v)) for v,e in product(comb[g(l)],I)] for l in labels}
 def an(l):
  W=([I[i] for i in range(8) if not i or not dot(i,l)] if l<8 else
     [tuple((a==i)+(a==0)*dot(i,l^8) for a in range(8)) for i in hs])
  return [tuple(sum(a*b for a,b in zip(v,w)) for v in A) for w in W]
 annih={l:[tensor(v,w) for v,w in product(an(g(l)),repeat=2)] for l in labels}
 return A,[w|z for w,z in product(words,repeat=2)],cols,annih
G={m:pullm(m) for m in labels}
for m in [3,7,11,15]:
 for h in [1,2]:
  S=G[m]
  G[m-h]=lambda l,S=S,h=h:S(tau(l,3^h,h))
data={m:extract(G[m]) for m in labels}
AR={}
mc=0
for W in CERT:
 m,h=W['m'],W['h'];k=m-h
 R=json.loads(subprocess.check_output(['node',sys.argv[1],str(m),str(h)]))
 A,S,P,C=data[m];B,T,Qmarks,K=data[k]
 assert A==R['sourceBase'] and B==R['targetBase'] and S==R['sourceSigns'] and T==R['targetSigns']
 unknowns=[(a,b) for a in range(64) for b in range(64) if S[a]!=T[b] and S[a]&T[b]==S[a]]
 assert unknowns==[tuple(v) for v in R['unknowns']]
 v=dict(W['sparse'])
 assert all(0<=j<len(unknowns) for j in v)
 assert all(sum(a*v.get(j,0) for j,a in r['R'])==0 for r in R['rows'])
 # Recompute actual carried marks from tensor product and test each commutator.
 M=[(unknowns[j][0],unknowns[j][1],a) for j,a in v.items()]
 for i in [1,2]:
  for l in labels:
   if l&i:continue
   for c in P[l]:
    w=[0]*64
    for a,b,v in M:
     if (S[a]^T[b])&i:w[b]+=c[a]*v
    if not any(w):continue
    for u in K[l]:
     assert not sum(a*b for a,b in zip(u,w)), (m,h,i,l)
     mc+=1
 # Independently evaluate each local quotient determinant in integral adapted bases.
 sh=[j for j in range(64) if S[j]&h];th=[j for j in range(64) if T[j]&h]
 Ps,piv=unitrows(P[3],sh+[j for j in range(64) if j not in sh])
 Ph=[v for v in Ps if not any(v[j] for j in sh)]
 X0,piv0=unitrows([[v[j] if j in th else 0 for j in range(64)] for v in Qmarks[3]],th)
 assert len(Ph)==33 and len(piv0)==15
 Lt=[j for j in th if j not in piv0]
 Ms=[]
 for u in Ph:
  w=[0]*64
  for a,b,v in M:
   if (S[a]^T[b])&h:w[b]+=u[a]*v
  for j,z in zip(piv0,X0):
   if w[j]:w=[a-w[j]*b for a,b in zip(w,z)]
  Ms.append([w[j] for j in Lt])
 AR[m,k]=(M,Ms,W['det'])
def sdet(rows,n):
 rows=[{j:Q(v) for j,v in A.items() if v} for A in rows]
 ans=Q(1)
 for j in range(n):
  i=next((k for k in range(j,n) if abs(rows[k].get(j,0))==1),None)
  if i is None:i=next((k for k in range(j,n) if rows[k].get(j,0)),None)
  if i is None:return 0
  if i!=j:rows[j],rows[i]=rows[i],rows[j];ans=-ans
  u=rows[j];c=u[j];ans*=c
  for v in rows[j+1:]:
   if j not in v:continue
   r=v.pop(j)/c
   for k,x in u.items():
    if k==j:continue
    y=v.get(k,0)-r*x
    if y:v[k]=y
    elif k in v:del v[k]
 assert ans.denominator==1
 return int(ans)
local=[sdet([dict(enumerate(v)) for v in X],33) for _,X,_ in AR.values()]
assert local==[d for _,_,d in AR.values()],local
result=[]
for h in [1,2]:
 keys=[(m,j) for m in labels for j,v in enumerate(data[m][1]) if v&h]
 positions={p:j for j,p in enumerate(keys)}
 R=[];native=0
 for m in labels:
  A,S,P,C=data[m]
  Ps,piv=unitrows(P[3],range(64));native+=len(unitrows([[a if S[j]&h else 0 for j,a in enumerate(v)] for v in Ps],range(64))[1])
  for v in Ps:
   p={(m,j):x for j,x in enumerate(v) if S[j]&h and x}
   for (s,k),(M,_,_) in AR.items():
    if s!=m:continue
    T=data[k][1]
    for a,b,c in M:
     if (S[a]^T[b])&h and v[a]: p[k,b]=p.get((k,b),0)+v[a]*c
   R.append({positions[p0]:x for p0,x in p.items() if x})
 assert len(R)==len(keys)==456 and native==324
 result.append(sdet(R,456))
assert all(abs(d)==1 for d in result),result
print(json.dumps({'local_det':local,'full_det':result,'rank':456,'natural_rank':324,'actual_mark_annihilator_checks':mc}))
