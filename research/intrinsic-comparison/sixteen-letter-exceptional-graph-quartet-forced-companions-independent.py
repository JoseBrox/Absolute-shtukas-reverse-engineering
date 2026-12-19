from itertools import product,combinations
import numpy as np
from collections import Counter
L=range(1,16); I4=np.eye(4,dtype=np.int64)
V=(0,1,2,4,8); VEC=dict(zip(V,np.vstack((np.zeros((1,4),dtype=np.int64),I4))))
ROOT={a^b:(a,b,VEC[b]-VEC[a]) for a,b in combinations(V,2)}
def bt(l,y):return (l&y).bit_count()%2
def exact_inverse(A):
 # Candidate integer inverse is independently certified by both exact products.
 B=np.rint(np.linalg.inv(A)).astype(np.int64);I=np.eye(len(A),dtype=np.int64)
 assert np.array_equal(A@B,I) and np.array_equal(B@A,I)
 return B
def compound(M,k):
 W=np.array(list(combinations(range(len(M)),k)))
 X=M[W[:,None,:,None],W[None,:,None,:]]
 if k==2:return X[:,:,0,0]*X[:,:,1,1]-X[:,:,0,1]*X[:,:,1,0]
 return (X[:,:,0,0]*(X[:,:,1,1]*X[:,:,2,2]-X[:,:,1,2]*X[:,:,2,1])
         -X[:,:,0,1]*(X[:,:,1,0]*X[:,:,2,2]-X[:,:,1,2]*X[:,:,2,0])
         +X[:,:,0,2]*(X[:,:,1,0]*X[:,:,2,1]-X[:,:,1,1]*X[:,:,2,0]))
def actual_area(l):
 if l not in ROOT:
  T=np.eye(6,dtype=np.int64)
  return (T,T[:0]) if l in (13,14,15) else (T[:0],T)
 r=ROOT[l][2];j=np.flatnonzero(r)[0]
 B=np.vstack([r,I4[[x for x in range(4) if x!=j]]])
 P=compound(B,2);N=compound(exact_inverse(B).T,2)
 assert np.array_equal(P@N.T,np.eye(6,dtype=np.int64))
 return P[:3],N[3:]
from functools import lru_cache
from itertools import permutations
SHEARS=(0,2,4,6);HS=(1,2,4);PS=(3,5);P=3
def rr(A,d):
 A=np.asarray(A,dtype=np.int64).reshape((-1,d)).copy()%3 if d else np.empty((0,0),dtype=np.int64)
 J=[];r=0
 for j in range(d):
  active=np.flatnonzero(A[r:,j])
  if not len(active):continue
  t=r+active[0];A[[r,t]]=A[[t,r]];A[r]*=A[r,j];A[r]%=3
  C=np.flatnonzero(A[:,j]);C=C[C!=r]
  if len(C):A[C]=(A[C]-A[C,j:j+1]*A[r:r+1])%3
  J.append(j);r+=1
  if r==len(A):break
 return A[:r],J
def null(A,d):
 if not d:return np.zeros((0,0),dtype=np.int64)
 R,J=rr(A,d);free=sorted(set(range(d))-set(J))
 X=np.eye(d,dtype=np.int64)[free]
 if free:X[:,J]=-R[:,free].T%3
 assert not np.any(np.asarray(A).reshape((-1,d))@X.T%3)
 return X
def eye(d):return np.eye(d,dtype=np.int64)
def inv(M):
 d=len(M);R,J=rr(np.hstack((M,eye(d))),2*d)
 assert J==list(range(d)) and np.array_equal(R[:,:d],eye(d))
 return R[:,d:]
def mapf(M):
 z=[0]*16
 for j,v in enumerate(M):
  for i in range(1<<j):z[i^(1<<j)]=z[i]^v
 return tuple(z)
def normalized(F):return (min(F[0],F[0]^F[1],F[0]^F[2],F[0]^F[1]^F[2]),*F[1:])
def orbit(F):
 g=mapf(F);return [(g[1^s],*F[1:]) for s in SHEARS]
def shape(F,grade):
 W=orbit(F); G=[mapf(f) for f in W]; fs={15} if grade==1 else {13,14,15}
 h=G[0];p={v:h.index(v)&1 for v in V}
 EFF=[]
 for u in (2,4):
  if h[u] not in ROOT:continue
  a,b,_=ROOT[h[u]]
  if len({bool(h.index(v)&u) for v in V if p[v]!=p[a]})>1:EFF.append(u)
 occ=[i for i,g in enumerate(G) if g[1] in fs|ROOT.keys()]
 full=[i for i,g in enumerate(G) if g[1] in fs]
 imbalance=lambda q: len(set(q)&{0,3})!=len(set(q)&{1,2})
 bad=len(EFF)==2 and ((bool(full)) if grade==1 else (imbalance(occ) or imbalance(full)))
 return bad,occ,full,EFF
def charts(grade):
 fs={15} if grade==1 else {13,14,15}
 G=[]
 for a in permutations(V):
  g=mapf(tuple(v^a[0] for v in a[1:]))
  if {g[l] for l in fs}==fs:G.append(g)
 unseen=set(); raw=set()
 for b,c,d in permutations(L,3):
  span=set(mapf((b,c,d,0)))
  if len(span)<8:continue
  for a in set(L)-span:
   F=(a,b,c,d);raw.add(F);unseen.add(normalized(F))
 assert len(raw)==20160 and len(unseen)==5040
 out={False:[],True:[]}
 while unseen:
  F=min(unseen)
  U={normalized(tuple(g[x] for x in F)) for g in G}
  visited=U&unseen
  assert visited==U
  k=shape(F,grade)[0]
  assert all(shape(f,grade)[0]==k for f in U)
  unseen-=U;out[k].append((F,len(U)))
 return out,len(G)
I6=eye(6)
G1={}
for l in L:
 if l not in ROOT:G1[l]=(I4,I4[:0]) if l==15 else (I4[:0],I4);continue
 a=ROOT[l][2];j=np.flatnonzero(a)[0]
 G1[l]=(a[None,:],np.array([I4[i]-a[i]*a[j]*I4[j] for i in range(4) if j!=i]))
G2={l:actual_area(l) for l in L}
def diag(B):
 out=np.zeros((sum(len(A) for A in B),sum(A.shape[1] for A in B)),dtype=np.int64)
 i=j=0
 for A in B:
  n,d=A.shape;out[i:i+n,j:j+d]=A;i+=n;j+=d
 return out
def local_rets(g,full):
 p=np.array([g.index(v) for v in V[1:]],dtype=np.int64)
 R={}
 for h in HS:
  x=g[h]
  if x not in ROOT:R[h]=I4*(x in full);continue
  y=(p&h)!=0
  r=ROOT[x][2];d=y@r
  assert abs(d)==1
  R[h]=np.outer(y,r)*d
 return R

def raw_grade(F,g,sg):
 f=mapf(F);P={1:G1,2:G2}[g];d=4 if g==1 else 6
 X={l:P[f[l]][sg] for l in L};A={l:P[f[l]][1-sg] for l in L}
 R=local_rets(f,{15} if g==1 else {13,14,15})
 if g==2:R={j:eye(d)-compound(I4-E,2) for j,E in R.items()}
 if sg:R={j:eye(d)-E.T for j,E in R.items()}
 for h in (2,4):
  E=R[h]
  assert np.array_equal(E@E,E) and np.array_equal(X[h]@E,X[h])
  assert not np.any(E@A[h].T)
  for l in L:
   if not l&h:assert not np.any(X[l]@E@A[l].T)
 return (X,A,R,d)
def full_raw(X,Y,h):
 S,_,E,d1=X;_,An,G,d2=Y
 # All ambient d1*d2 coefficients are present. Two actual image/kill
 # equations impose own strictness. The only other rows are literal K_h carries.
 W=[np.kron(E[h],eye(d2)),np.kron(eye(d1),(eye(d2)-G[h]).T)]
 for l in L:
  if l&h:continue
  rows=(S[l][:,None,:,None]*An[l][None,:,None,:]).reshape((-1,d1*d2))
  W.append(rows)
 R=np.vstack(W)
 P=rr(R,d1*d2)[1]
 assert len(P)==d1*d2,(h,d1,d2,len(P))
 return len(R),len(P)
bins=Counter();racc=Counter();raw_seen=Counter()
for grade in (1,2):
 classes,stabilizer=charts(grade)
 bad=classes[True]
 assert (len(bad),sum(n for _,n in bad),stabilizer)==((1,24,24) if grade==1 else (10,120,12))
 for F,n in bad:
  for sign in (0,1):
   Q=[raw_grade(f,grade,sign) for f in orbit(F)]
   for h in (2,4):
    for S,T in product(Q,repeat=2):
     rows,d=full_raw(S,T,h);bins[grade,sign,h]+=1;racc[grade,sign,h]+=rows
 # Stronger independent coverage check on all raw excluded quartet occurrences.
 allbad=set()
 for b,c,d in permutations(L,3):
  span=set(mapf((b,c,d,0)))
  if len(span)<8:continue
  for a in set(L)-span:
   F=normalized((a,b,c,d))
   if shape(F,grade)[0]:allbad.add(F)
 assert len(allbad)==(24 if grade==1 else 120)
 for a,b,c,d in sorted(allbad):
  swap=(a,c,b,d);F=(a,b,c,d)
  assert swap in allbad
  for sign in (0,1):
   Q=[raw_grade(f,grade,sign) for f in orbit(F)]
   QQ=[raw_grade(f,grade,sign) for f in orbit(swap)]
   pair=(0,2,1,3)
   for i,j in enumerate(pair):
    assert np.array_equal(Q[i][2][2],QQ[j][2][4])
    assert np.array_equal(Q[i][2][4],QQ[j][2][2])
   for h in (2,4):
    for S,T in product(Q,repeat=2):
     full_raw(S,T,h);raw_seen[grade,sign,h]+=1
print('Full ambient-coordinate no-change census of actual exceptional classes:',dict(bins),flush=True)
print('Independent actual raw exceptional repeats with both tested heads and both signs:',sum(raw_seen.values()),dict(raw_seen),flush=True)
assert sum(bins.values())==704 and sum(raw_seen.values())==9216
