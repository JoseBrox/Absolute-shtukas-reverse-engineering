from collections import Counter
import itertools as it
import numpy as np
E=np.eye(4,dtype=np.int64); I=np.eye(16,dtype=np.int64)
V=(0,1,2,4,8)
VR=dict(zip(V,np.vstack((np.zeros((1,4),dtype=np.int64),E))))
L=range(1,16);HEAD=(1,2,4);PART=(3,5,7);S=(0,2,4,6)
Root={a^b:(a,b,VR[b]-VR[a]) for a,b in it.combinations(V,2)}
Pos={l:E if l==15 else Root[l][2][None,:] if l in Root else E[:0] for l in L}
def complement(l):
 if l not in Root:return E[:0] if l==15 else E
 r=Root[l][2];i=np.flatnonzero(r)[0]
 return np.array([E[j]-r[j]*r[i]*E[i] for j in range(4) if j!=i])
Ann={l:complement(l) for l in L}
def lmap(A):
 g=[0]*16
 for j,a in enumerate(A):
  for k in range(1<<j):g[k^(1<<j)]=g[k]^a
 return tuple(g)
def litt(B):
 U=np.zeros((sum(map(len,B)),16),dtype=np.int64)
 j=0
 for s,V in enumerate(B):
  U[j:j+len(V),4*s:4*s+4]=V
  j+=len(V)
 return U
def inv(B):
 A=np.rint(np.linalg.inv(B)).astype(np.int64)
 assert np.array_equal(A@B,E) and np.array_equal(B@A,E)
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
  if l not in Root:P[h]=E*(l==15);continue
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
  J=next(J for J in it.combinations(range(4),len(B)) if abs(bdet(B[:,J]))==1)
  cols.extend(4*i+j for j in J)
 assert U.shape==T.shape
 d=bdet((U@Q)[:,cols])*bdet(T[:,cols]);assert abs(d)==1
 return d,len(T)

CARRY=[0,0];COUNT=[0,0];PROFILE=Counter();HIST=Counter();FAILS=[];SRC_ERASED=Counter();RAW=set()
for b,c,d in it.permutations(L,3):
 a=min(set(L)-set(lmap((b,c,d,0)))) if len(set(lmap((b,c,d,0))))==8 else None
 if a is None:continue
 span=set(lmap((b,c,d,0)))
 rem=set(L)-span
 # Two distinct H1 cosets modulo span(g(2),g(4)); each has a unique minimum.
 while rem:
  a=min(rem);q=(a,a^b,a^c,a^b^c);rem.difference_update(q)
  W=frame_orbit(lmap((a,b,c,d)))
  assert tuple(g[1] for g in W)==q and len(set(W))==4 and not RAW.intersection(W)
  RAW.update(W)
  RR=[rets(g) for g in W]
  occ=[s for s,g in enumerate(W) if len(Pos[g[1]])>0]
  whole=[s for s,g in enumerate(W) if g[1]==15]
  assert len(whole)<=1
  t=whole[0] if whole else None
  p=np.array([W[0].index(v)&1 for v in V[1:]],dtype=np.int64)
  for g in W:
   assert np.array_equal(p,np.array([g.index(v)&1 for v in V[1:]]))
  group=[[v for v in V if W[0].index(v)&1==e] for e in (0,1)]
  within=[(e,VR[v]-VR[G[0]]) for e,G in enumerate(group) for v in G[1:]]
  assert len(within)==3
  F=np.array([r for _,r in within]);assert not np.any(F@p)
  active=[h for h in (2,4) if W[0][h] in Root]
  EFF=[]
  for h in active:
   u,z,r=Root[W[0][h]];u0=(VR[u]@p)&1
   assert not r@p
   if any(any(v@RR[0][h]) for k,v in within if k!=u0):EFF.append(h)
  klass=('full' if whole else 'none',len(EFF))
  PROFILE[klass]+=1
  if not (whole and len(EFF)==2):continue
  if whole and len(EFF)==2:
   FAILS.append(W[0])
   # Test the exact opposite ratios for BOTH four-orbit comparisons P3 and P5.
   for hchange in (2,4):
    partner=1^hchange
    si=next(s for s,g in enumerate(W) if g[partner]==15);assert si!=t
    assert S[t]^S[si]==hchange
    equations=[]
    for h in EFF:
     u,z,r=Root[W[0][h]];k=int(VR[u]@p)
     R=[v for g,v in within if g!=k]
     v=next(v for v in R if np.any(v@RR[si][h]))
     aa=(v@RR[si][h])@r//(r@r);bb=(v@RR[t][h])@r//(r@r)
     assert abs(aa)==abs(bb)==1
     eq=[0,0];eq[k]=aa;eq[1-k]=-bb;equations.append(eq)
    assert abs(bdet(equations))==2
    SRC_ERASED[partner]+=3
  # The independent within-fiber coordinate frame uses a spanning forest,
  # with one companion-retracted crossing edge appended to each chart.
  B=[];BB=[]
  z=VR[group[1][0]]-VR[group[0][0]]
  for g,P in zip(W,RR):
   if g[1] in Root:
    r=Root[g[1]][2];u=r*(r@p)
   else:
    u=z.copy()
    for h in active:u-=u@P[h]
   assert u@p==1
   U=np.vstack((F,u))
   B.append(U);BB.append(inv(U))
  Q=np.zeros((16,16),dtype=np.int64)
  for s,P in enumerate(RR):
   if s in occ:
    v=[s]
   elif len(occ) in (0,1,3):
    v=occ
   elif len(occ)==2:
    # Pair complement by one physical translation to H, not by ordinal index.
    tr=next(S[u] for u in range(4) if {S.index(S[j]^S[u]) for j in occ}==set(range(4))-set(occ))
    v=[S.index(S[s]^tr)]
   else:raise AssertionError
   for j in v:
    Q[4*s:4*s+4,4*j:4*j+4]+=np.outer(p,B[j][3])
   if t is not None:
    U0=BB[s][:,:3];V0=B[t][:3]
    # Choose the sign twist by directly intertwining all actual companions
    # rather than assume the formula in terms of the two physical shear bits.
    for sign in (1,-1):
     T=(U0*np.array([1 if e==0 else sign for e,_ in within]))@V0
     if all(not np.any((P[h]@T-T@RR[t][h])%2) for h in (2,4)):break
    else:raise AssertionError
    Q[4*s:4*s+4,4*t:4*t+4]+=T
  QQ=[Q]
  for h in (2,4):
   M=np.zeros_like(Q)
   for i,P in enumerate(RR):M[4*i:4*i+4,4*i:4*i+4]=P[h]
   QQ.append(M)
  for i,A in enumerate(QQ):
   assert not np.any((A@A-A)%2)
   for B0 in QQ[:i]:assert not np.any((A@B0-B0@A)%2)
  for sign in (0,1):
   R=[I-A.T if sign else A for A in QQ]
   for A,h in zip(R,HEAD):
    X=marks(W,sign,h);N=marks(W,1-sign,h)
    assert not np.any((X@A-X)%2) and not np.any(A@N.T%2)
    for l in L:
     if l&h:continue
     Y=marks(W,sign,l);N=marks(W,1-sign,l)
     assert not np.any(Y@A@N.T%2)
     CARRY[sign]+=len(Y)*len(N)
   for l in PART:
    de,rank=partner_rows(W,sign,l,R[0]);HIST[sign,l,rank]+=1;COUNT[sign]+=1
assert PROFILE=={('none',0):2064,('none',1):1536,('none',2):96,('full',0):936,('full',1):384,('full',2):24}
assert COUNT==[72,72]
assert SRC_ERASED=={3:72,5:72} and len(RAW)==20160
print('Bad quartet depth contrast: exhaustive actual good in F2')
print('full whole comparison units mod2 on 24 exceptional quartets:',COUNT, 'carry pairings:',CARRY)
print('obstructed 24 isolated raw quartets: rank3 killed separately at P3 and P5; two literal sign rows det ±2')
print('rank histograms:',[(k,v) for k,v in sorted(HIST.items())])
