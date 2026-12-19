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


CARRY=[0,0];COUNT=[0,0];PROFILE=Counter();HIST=Counter();BAD=Counter();RAW=set()
def BLOCK(s):
 A=np.zeros((24,24),dtype=np.int64)
 for j,M in enumerate(s):A[6*j:6*j+6,6*j:6*j+6]=M
 return A
def scalar_support(mask,s,group):
 v=[u for u in group if u in mask]
 if s in v:return [s]
 if len(v)!=2:return v
 other=[u for u in group if u not in mask]
 if not other:return v
 if len(group)==4:
  delta=next(k for k in S if {S.index(S[u]^k) for u in v}==set(other))
  return [S.index(S[s]^delta)]
 raise AssertionError
for b,c,d in it.permutations(L,3):
 span=set(lmap((b,c,d,0)))
 if len(span)!=8:continue
 rem=set(L)-span
 while rem:
  a=min(rem);q=(a,a^b,a^c,a^b^c);rem.difference_update(q)
  W=frame_orbit(lmap((a,b,c,d)))
  assert tuple(g[1] for g in W)==q and len(set(W))==4 and not RAW.intersection(W)
  RAW.update(W)
  RR=[rets(g) for g in W]
  occ=[s for s,g in enumerate(W) if len(Pos[g[1]])>0]
  whole=[s for s,g in enumerate(W) if g[1] in FULL]
  p=np.array([W[0].index(v)&1 for v in V[1:]],dtype=np.int64)
  for g in W:assert np.array_equal(p,np.array([g.index(v)&1 for v in V[1:]]))
  group=[[v for v in V if (W[0].index(v)&1)==e] for e in (0,1)]
  within=[(e,VR[v]-VR[G[0]]) for e,G in enumerate(group) for v in G[1:]]
  assert len(within)==3
  F=np.array([r for _,r in within]);assert not np.any(F@p)
  active=[h for h in (2,4) if W[0][h] in Root]
  EFF=[]
  for h in active:
   u,z,r=Root[W[0][h]];u0=(VR[u]@p)&1
   assert not r@p
   if any(any(v@RR[0][h]) for k,v in within if k!=u0):EFF.append(h)
  # This is solely an admission criterion for this sectorwise parity-preserving ansatz.
  blocks=((0,3),(1,2)) if len(EFF)==2 else ((0,1,2,3),)
  if len(EFF)==2:
   delta=tuple(sum(j in mask for j in (0,3))!=sum(j in mask for j in (1,2)) for mask in (occ,whole))
   if any(delta):BAD[delta]+=1;continue
  PROFILE[len(whole),len(EFF)]+=1
  B=[];BB=[];Z=[];ZZ=[]
  zz=VR[group[1][0]]-VR[group[0][0]]
  R6=[{h:E6-sqw(E-M[h]) for h in HEAD} for M in RR]
  for i,(g,P) in enumerate(zip(W,RR)):
   if g[1] in Root:
    r=Root[g[1]][2];u=r*(r@p)
   else:
    u=zz.copy()
    for h in active:u-=u@P[h]
   assert u@p==1
   U=np.vstack((F,u))
   B.append(U);BB.append(inv(U))
   W0=np.array([wedge(u,r) for r in F]+[wedge(F[j],F[k]) for j,k in PP],dtype=np.int64)
   Z.append(W0);ZZ.append(inv(W0))
   # Verify both literal sectors of every actual K1 active root mark: two
   # generated from the within-fiber λ² term and one from the u∧line term.
   for l in L:
    if l&1 or g[l] not in Root:continue
    V0=Pos[g[l]]@ZZ[i]
    p1,p2=V0[:,:3],V0[:,3:]
    assert not any(bdet(p1[np.ix_(J,K)]) for J in PP for K in PP)
    assert np.any(p1) and any(abs(bdet(V0[:,K]))==1 for K in it.combinations(range(6),3))
    assert bdet(p2)==0 and any(bdet(p2[np.ix_(J,K)]) for J in PP for K in PP)
  Q=np.zeros((24,24),dtype=np.int64)
  for s,P in enumerate(RR):
   block=next(g for g in blocks if s in g)
   us=scalar_support(occ,s,block);vs=scalar_support(whole,s,block)
   for t in sorted(set(us)|set(vs)):
    for sign in (1,-1):
     eta=np.array([1 if e==0 else sign for e,_ in within],dtype=np.int64)
     X=(BB[s][:,:3]*eta)@F
     if all(np.array_equal(P[h]@X,X@RR[t][h]) for h in (2,4)):break
    else:raise AssertionError
    D=np.diag([*(eta if t in us else np.zeros(3,dtype=np.int64)),*(np.array([eta[j]*eta[k] for j,k in PP]) if t in vs else np.zeros(3,dtype=np.int64))])
    Q[6*s:6*s+6,6*t:6*t+6]=ZZ[s]@D@Z[t]
  QQ=[Q]
  for h in (2,4):QQ.append(BLOCK([R[h] for R in R6]))
  for i,A in enumerate(QQ):
   assert np.array_equal(A@A,A)
   for B0 in QQ[:i]:assert np.array_equal(A@B0,B0@A)
  for sign in (0,1):
   R=[I-A.T if sign else A for A in QQ]
   for A,h in zip(R,HEAD):
    X=marks(W,sign,h);N=marks(W,1-sign,h)
    assert np.array_equal(X@A,X) and not np.any(A@N.T)
    for l in L:
     if l&h:continue
     Y=marks(W,sign,l);N=marks(W,1-sign,l)
     assert not np.any(Y@A@N.T)
     CARRY[sign]+=len(Y)*len(N)
   for l in PART:
    de,rank=partner_rows(W,sign,l,R[0]);HIST[sign,l,rank]+=1;COUNT[sign]+=1
assert PROFILE=={(0,0):828,(0,1):948,(2,0):540,(2,1):180,(1,0):1584,(1,1):792,(3,0):48}
assert CARRY==[11461824,11461824] and COUNT==[14760,14760]
assert BAD=={(True,False):48,(False,True):72} and len(RAW)==20160
print('5040 literal disjoint regular chart quartets:',dict(PROFILE))
print('primitive whole comparison units:',COUNT, 'carry pairings:',CARRY)
print('Excluded by sufficient parity test only:',dict(BAD))
print('rank histograms:',[(k,v) for k,v in sorted(HIST.items())])
