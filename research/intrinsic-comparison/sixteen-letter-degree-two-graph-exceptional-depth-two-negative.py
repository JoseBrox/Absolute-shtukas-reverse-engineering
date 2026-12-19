from collections import Counter
import itertools as it
import numpy as np
E=np.eye(4,dtype=np.int64); I=np.eye(24,dtype=np.int64); E6=np.eye(6,dtype=np.int64)
V=(0,1,2,4,8)
VR=dict(zip(V,np.vstack((np.zeros((1,4),dtype=np.int64),E))))
FULL={13,14,15}; WP=tuple(it.combinations(range(4),2)); PP=tuple(it.combinations(range(3),2))
L=range(1,16);HEAD=(1,2,4);PART=(3,5,7);S=(0,2,4,6)
Root={a^b:(a,b,VR[b]-VR[a]) for a,b in it.combinations(V,2)}
def wedge(a,b):
 return np.array([a[i]*b[j]-a[j]*b[i] for i,j in WP],dtype=np.int64)
def sqw(M):
 return np.array([wedge(M[i],M[j]) for i,j in WP],dtype=np.int64)
def areamarks(l):
 if l not in Root:return (E6,E6[:0]) if l in FULL else (E6[:0],E6)
 r=Root[l][2];i=np.flatnonzero(r)[0]
 out=np.array([wedge(r,E[j]) for j in range(4) if j!=i])
 covectors=np.array([E[j]-r[j]*r[i]*E[i] for j in range(4) if j!=i])
 ann=np.array([wedge(a,b) for a,b in it.combinations(covectors,2)])
 assert not np.any(out@ann.T)
 return out,ann
Cuts={l:areamarks(l) for l in L}
Pos={l:Cuts[l][0] for l in L}
Ann={l:Cuts[l][1] for l in L}
def lmap(A):
 g=[0]*16
 for j,a in enumerate(A):
  for k in range(1<<j):g[k^(1<<j)]=g[k]^a
 return tuple(g)
def litt(B):
 U=np.zeros((sum(map(len,B)),24),dtype=np.int64)
 j=0
 for s,V in enumerate(B):
  U[j:j+len(V),6*s:6*s+6]=V
  j+=len(V)
 return U
def inv(B):
 A=np.rint(np.linalg.inv(B)).astype(np.int64)
 J=np.eye(len(B),dtype=np.int64);assert np.array_equal(A@B,J) and np.array_equal(B@A,J)
 return A
def bdet(A):
 n=len(A)
 if not n:return 1
 M=[[int(a) for a in r] for r in A];sgn=pre=1
 for i in range(n-1):
  j=next((k for k in range(i,n) if M[k][i]),None)
  if j is None:return 0
  if i!=j:M[i],M[j]=M[j],M[i];sgn=-sgn
  a=M[i][i]
  for u in range(i+1,n):
   for v in range(i+1,n):
    x,y=divmod(a*M[u][v]-M[u][i]*M[i][v],pre);assert not y
    M[u][v]=x
   M[u][i]=0
  pre=a
 return sgn*M[-1][-1]
def frame_orbit(g):
 # Independent canonical orientation: all four first-axis choices
 # with fixed K1 basis are a coset of span(g(2),g(4)).
 return [tuple(g[x^(s if x&1 else 0)] for x in range(16)) for s in S]
def rets(g):
 p=np.array([g.index(v) for v in V[1:]],dtype=np.int64)
 P={}
 for h in HEAD:
  l=g[h]
  if l not in Root:P[h]=E*(l in FULL);continue
  bit=((p&h)!=0);r=Root[l][2]
  d=int(bit@r);assert abs(d)==1
  P[h]=np.outer(bit,r)*d
 return P
def cmap(g,sign,l):
 return (Ann if sign else Pos)[g[l]]
def marks(W,sign,l):
 return litt([cmap(g,sign,l) for g in W])
def partner_rows(W,sign,l,Q):
 U=marks(W,sign,l);T=marks(W,sign,1)
 cols=[]
 for i,g in enumerate(W):
  B=cmap(g,sign,1)
  J=next(J for J in it.combinations(range(6),len(B)) if abs(bdet(B[:,J]))==1)
  cols.extend(6*i+j for j in J)
 assert U.shape==T.shape
 d=bdet((U@Q)[:,cols])*bdet(T[:,cols]);assert abs(d)==1
 return d,len(T)



from math import gcd
from functools import reduce
from itertools import product
def integer_rows(M):
 P={}
 def elim(a):
  w=list(map(int,a))
  for k,v in sorted(P.items()):
   if not w[k]:continue
   x,y=w[k],v[k]
   w=[y*u-x*t for u,t in zip(w,v)]
   gg=reduce(gcd,w)
   if gg>1:w=[u//gg for u in w]
  return w
 for a in M:
  w=elim(a)
  if any(w):
   k=next(i for i,v in enumerate(w) if v);gg=reduce(gcd,w)
   P[k]=[u//gg for u in w]
 return lambda a:not any(elim(a))
def binary_rows(M):
 P={}
 for a in M:
  x=sum((int(value)&1)<<i for i,value in enumerate(a))
  while x:
   k=x.bit_length()-1
   if k in P:x^=P[k]
   else:P[k]=x;break
 return P
def even_rows_mod4(M):
 # Eliminate every odd unit. The residual even equation module is twice a binary span.
 A=np.array(M,dtype=np.int64)%4;P=[];r=0
 for j in range(A.shape[1]):
  w=np.flatnonzero(A[r:,j]&1)
  if not len(w):continue
  k=r+w[0];A[[r,k]]=A[[k,r]];A[r]=A[r]*A[r,j]%4
  if r+1<len(A):A[r+1:]=(A[r+1:]-A[r+1:,j:j+1]*A[r:r+1])%4
  P.append(j);r+=1
  if r==len(A):break
 assert not np.any(A[r:]&1)
 B=binary_rows(A[r:]//2)
 def contains(a):
  w=np.array(a,dtype=np.int64)*2%4
  for i,j in enumerate(P):w=(w-w[j]*A[i])%4
  assert not np.any(w&1)
  x=sum(int(z//2)<<i for i,z in enumerate(w))
  while x:
   k=x.bit_length()-1
   if k not in B:return False
   x^=B[k]
  return True
 return contains
BAD=Counter();RAW=set();DD=Counter();checks=0
for b,c,d in it.permutations(L,3):
 span=set(lmap((b,c,d,0)))
 if len(span)!=8:continue
 rem=set(L)-span
 while rem:
  a=min(rem);q=(a,a^b,a^c,a^b^c);rem.difference_update(q)
  W=frame_orbit(lmap((a,b,c,d)))
  assert not RAW.intersection(W);RAW.update(W)
  RR=[rets(g) for g in W]
  occ=[s for s,g in enumerate(W) if len(Pos[g[1]])>0]
  whole=[s for s,g in enumerate(W) if g[1] in FULL]
  p=np.array([W[0].index(v)&1 for v in V[1:]],dtype=np.int64)
  group=[[v for v in V if (W[0].index(v)&1)==e] for e in (0,1)]
  within=[(e,VR[v]-VR[G[0]]) for e,G in enumerate(group) for v in G[1:]]
  F=np.array([r for _,r in within])
  active=[h for h in (2,4) if W[0][h] in Root]
  EFF=[]
  for h in active:
   u,z,r=Root[W[0][h]];u0=(VR[u]@p)&1
   if any(any(v@RR[0][h]) for k,v in within if k!=u0):EFF.append(h)
  if len(EFF)!=2:continue
  delta=tuple(sum(j in mask for j in (0,3))!=sum(j in mask for j in (1,2)) for mask in (occ,whole))
  if not any(delta):raise AssertionError
  BAD[delta]+=1
  for h in (3,5):
   hit=[s for s in range(4) if len(Pos[W[s][h]])>0]
   full=[s for s in range(4) if W[s][h] in FULL]
   for on,src,tgt in zip(delta,(hit,full),(occ,whole)):
    if on:
     dc=sum(s in (0,3) for s in src)-sum(s in (0,3) for s in tgt)
     assert dc!=0 and len(src)==len(tgt)
     DD[h,abs(dc)]+=1
  zz=VR[group[1][0]]-VR[group[0][0]]
  R6=[{h:E6-sqw(E-M[h]) for h in (2,4)} for M in RR]
  Z=[];Zi=[]
  for g,P in zip(W,RR):
   if g[1] in Root:
    r=Root[g[1]][2];u=r*(r@p)
   else:
    u=zz.copy()
    for h in active:u-=u@P[h]
   T=np.array([wedge(u,r) for r in F]+[wedge(F[j],F[k]) for j,k in PP],dtype=np.int64)
   Z.append(T);Zi.append(inv(T))
  carry=[]
  for l in L:
   if not l&1:
    assert all(g[l]==W[0][l] for g in W)
    carry.extend(np.outer(u,v).ravel() for u,v in product(Pos[W[0][l]],Ann[W[0][l]]))
  for si,ti in product(range(4),repeat=2):
   if ((si in (0,3))==(ti in (0,3))):continue
   R=carry[:]
   for h in (2,4):
    Sa=R6[si][h];Sb=R6[ti][h]
    for i,j in product(range(6),repeat=2):
     x=np.zeros((6,6),dtype=np.int64);x[:,j]+=Sa[i,:];x[i,:]-=Sb[:,j]
     R.append(x.ravel())
   mQ=integer_rows(R);m4=even_rows_mod4(R)
   for i,j in product(range(6),repeat=2):
    if i<3 and j>=3:continue
    # Graded action on either layer, plus filtration preservation, without a q1 ansatz.
    ew=np.outer(Z[si][i],Zi[ti][:,j]).ravel()
    assert mQ(ew) and m4(ew)
   checks+=1
assert BAD=={(True,False):48,(False,True):72} and checks==960 and len(RAW)==20160
print('960 unrestricted cross-parity carried/intertwining Hom blocks: both diagonal layers vanish over Q, and reduce to zero for every Z/4 solution.')
print('Literal P3/P5 graded parity imbalances by absolute number of occupied charts:',DD)
