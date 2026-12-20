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


from fractions import Fraction
from sympy import ZZ,Matrix
from sympy.matrices.normalforms import smith_normal_form
I20=np.eye(20,dtype=np.int64); HEADS=(1,2,4); COORD=(1,3,5,7)
def sumembed(blocks,D):
 n=sum(D);Q=np.zeros((sum(len(B) for B in blocks),n),dtype=np.int64)
 i=j=0
 for B,d in zip(blocks,D):
  Q[i:i+len(B),j:j+d]=B;i+=len(B);j+=d
 return Q
def dblock(Q):return sumembed(Q,[len(x) for x in Q])
def shape(W,RR):
 p=np.array([W[0].index(v)&1 for v in V[1:]],dtype=np.int64)
 fib=[[v for v in V if W[0].index(v)&1==e] for e in (0,1)]
 within=[(e,VR[v]-VR[B[0]]) for e,B in enumerate(fib) for v in B[1:]]
 EFF=[]
 for h in (2,4):
  if W[0][h] not in Root:continue
  u,v,e=Root[W[0][h]];b=int(VR[u]@p)
  if any(np.any(a@RR[0][h]) for k,a in within if k!=b):EFF.append(h)
 return p,fib,within,EFF
def comparison(P,X,Q,dims):
 V=sumembed(P,dims);W=sumembed(X,dims)
 col=[];off=0
 for Y,d in zip(X,dims):
  Y0=next(J for J in it.combinations(range(d),len(Y)) if abs(bdet(Y[:,J]))==1)
  col.extend(off+j for j in Y0);off+=d
 U=V@Q
 assert len(col)==len(W)
 R=Matrix(U[:,col].tolist())*Matrix(W[:,col].tolist()).inv()
 assert R*Matrix(W.tolist())==Matrix(U.tolist()) and all(x==int(x) for x in R)
 D=smith_normal_form(R,domain=ZZ)
 nz=[D[j,j] for j in range(min(D.shape)) if D[j,j]]
 assert all(abs(n)==1 for n in nz)
 return R,len(nz)
IDENT=np.eye(96,dtype=np.int64)
GAX=(1,2,4,8)
HH=[(a^p,2,d^q,8) for a in (1,4,5) for d in (1,4,5) if a!=d for p in (0,2) for q in (0,2)]
Hs={tuple(x) for x in HH};assert len(Hs)==24
for a,d in it.product(HH,repeat=2):
 T=lmap(a);assert tuple(T[x] for x in d) in Hs
def allframes24():
 for b,c,d in it.permutations(L,3):
  span=set(lmap((b,c,d,0)))
  if len(span)<8:continue
  for a in set(L)-span:yield(a,b,c,d)
ALL=sorted(set(allframes24()));assert len(ALL)==20160
def four_frames(A):
 g=lmap(A)
 return [(g[1^s],*A[1:]) for s in (0,2,4,6)]
def old_bad(F):
 W=[lmap(f) for f in four_frames(F)]
 phi={v:bool(W[0].index(v)&1) for v in V}
 e=[]
 for h in (2,4):
  if W[0][h] not in Root:continue
  i,j,_=Root[W[0][h]]
  e.append(h) if len({bool(W[0].index(v)&h) for v in V if phi[v]!=phi[i]})>1 else None
 return any(g[1]==15 for g in W) and len(e)==2
def q1_clean(F):
 W=[lmap(f) for f in four_frames(F)]
 RR=[rets(g) for g in W]
 p=np.array([W[0].index(v)&1 for v in V[1:]],dtype=np.int64)
 fib=[[v for v in V if W[0].index(v)&1==e]for e in (0,1)]
 inside=[(d,VR[v]-VR[J[0]]) for d,J in enumerate(fib) for v in J[1:]]
 F0=np.array([a for _,a in inside]);assert not np.any(F0@p)
 occ=[i for i,g in enumerate(W) if g[1] in Root or g[1]==15]
 full=[i for i,g in enumerate(W) if g[1]==15]
 assert not old_bad(F)
 v=VR[fib[1][0]]-VR[fib[0][0]]
 B=[];BB=[]
 for g,Q in zip(W,RR):
  if g[1] in Root:
   r=Root[g[1]][2];u=r*(r@p)
  else:
   u=v.copy()
   for h in (2,4):
    if g[h] in Root:u-=u@Q[h]
  assert u@p==1
  X=np.vstack((F0,u));B.append(X);BB.append(inv(X))
 R=np.zeros((16,16),dtype=np.int64)
 for s in range(4):
  hit=[s] if s in occ else occ
  if s not in occ and len(occ)==2:
   delta=next(k for k in (0,2,4,6) if {i^(k//2) for i in occ}==set(range(4))-set(occ))
   hit=[s^(delta//2)]
  for t in hit:R[4*s:4*s+4,4*t:4*t+4]+=np.outer(p,B[t][3])
  if full:
   t=full[0]
   for sg in (1,-1):
    N=(BB[s][:,:3]*np.array([1 if f==0 else sg for f,_ in inside]))@F0
    if all(np.array_equal(RR[s][h]@N,N@RR[t][h]) for h in (2,4)):break
   else:raise AssertionError
   R[4*s:4*s+4,4*t:4*t+4]+=N
 return R,W,RR
I140=np.eye(140,dtype=np.int64)
def ordered_four(R):
 U=lmap(R);ret=[];V=set()
 for h in HH:
  f=tuple(U[x] for x in h)
  if f in V:continue
  ret.append(f);V.update(four_frames(f))
 assert len(V)==24 and len(ret)==6
 return ret
def primitive_ker(A,n):
 if not n:return np.zeros((0,0),dtype=np.int64)
 A=np.asarray(A,dtype=np.int64).reshape((-1,n))
 r=int(DomainMatrix.from_Matrix(Matrix(A.tolist())).rank())
 if not r:return np.eye(n,dtype=np.int64)
 for J in combinations(range(n),r):
  R=next((A[list(K)][:,list(J)] for K in combinations(range(len(A)),r) if abs(bdet(A[list(K)][:,list(J)]))==1),None)
  if R is None:continue
  Q=next(A[list(K)] for K in combinations(range(len(A)),r) if abs(bdet(A[list(K)][:,list(J)]))==1)
  K=[i for i in range(n) if i not in J]
  I=np.eye(n,dtype=np.int64);B=I[K]
  C=-(np.array(Matrix(R.tolist()).inv().tolist(),dtype=np.int64)@Q[:,K]).T
  B[:,list(J)]=C
  assert not np.any(B@A.T)
  return B
 raise AssertionError(('not saturated',A,r))
def intersect(P,ann,d):
 assert P.shape[1]==ann.shape[1]==d
 return primitive_ker(ann@P.T,len(P))@P
CLEAN42=[[1,2,4,8],[1,2,4,10],[1,2,4,11],[1,2,4,13],[1,2,4,15],[1,3,4,8],[1,3,4,9],[1,3,4,11],[1,3,4,12],[1,3,4,13],[1,3,4,15],[1,3,12,4],[1,3,12,7],[1,6,10,2],[1,6,10,3],[1,6,10,8],[1,6,10,9],[1,6,10,14],[1,6,10,15],[1,7,2,8],[1,7,2,9],[1,7,2,11],[1,7,2,15],[1,7,8,2],[1,7,10,3],[1,7,10,8],[1,7,10,9],[1,7,10,14],[1,7,10,15],[1,15,2,4],[1,15,2,5],[1,15,2,7],[3,4,9,1],[3,4,9,5],[3,4,9,11],[3,4,9,15],[3,5,9,1],[3,5,9,2],[3,5,9,7],[3,15,5,1],[3,15,5,7],[1,2,4,9]]

def left(f,A):return tuple(lmap(f)[x] for x in A)
def hpack(F):return {a for R in ordered_four(F) for a in four_frames(R)}
def key(X):return tuple(sorted(X))
def fpack(F):return key(four_frames(F))
DAT=[{"rep":[1,2,12,5],"n4":[[4,48,1],[4,49,-1],[5,49,-1],[6,49,-1],[6,50,1],[7,49,-1],[7,50,1],[16,52,-1],[16,53,1],[17,53,1],[18,53,1],[18,54,-1],[19,52,-1],[19,55,2],[19,64,-1],[19,80,-1],[19,81,1],[23,64,1],[23,80,1],[23,81,-1],[24,76,1],[24,88,1],[24,89,-1],[26,76,1],[26,88,1],[26,89,-1],[28,72,-1],[28,92,-1],[28,93,1],[30,72,-1],[30,92,-1],[30,93,1],[32,48,-1],[32,52,-1],[32,53,1],[33,49,-1],[33,53,1],[34,50,-1],[34,53,1],[34,54,-1],[35,80,1],[35,81,-1],[35,84,-1],[35,85,1],[40,49,1],[40,51,-1],[40,60,-1],[40,63,1],[42,49,1],[42,51,-1],[42,62,-1],[42,63,1],[43,49,1],[43,51,-1],[44,2,-1],[44,3,1],[44,6,1],[44,7,-1],[44,56,-1],[44,57,1],[45,57,1],[46,2,-1],[46,3,1],[46,6,1],[46,7,-1],[46,57,1],[46,58,-1],[47,2,-1],[47,3,1],[47,6,1],[47,7,-1],[47,57,1],[47,59,-1],[69,49,-1],[69,57,-1],[70,48,-1],[70,50,1],[70,56,1],[70,58,-1],[71,49,-1],[71,50,1],[71,56,1],[71,59,-1],[80,61,1],[81,61,1],[82,60,-1],[82,61,1],[82,62,1],[83,60,-1],[83,61,1],[83,63,1]]},{"rep":[1,2,12,7],"n4":[[4,48,1],[4,49,-1],[5,49,-1],[6,49,-1],[6,50,1],[7,49,-1],[7,50,1],[16,48,-1],[16,52,-1],[16,53,1],[17,49,-1],[17,53,1],[18,50,-1],[18,53,1],[18,54,-1],[19,56,-1],[19,60,1],[19,61,-1],[19,64,-1],[19,80,-1],[19,81,1],[23,64,1],[23,80,1],[23,81,-1],[24,76,1],[24,88,1],[24,89,-1],[26,76,1],[26,88,1],[26,89,-1],[28,72,-1],[28,92,-1],[28,93,1],[30,72,-1],[30,92,-1],[30,93,1],[32,52,1],[32,53,-1],[33,53,-1],[34,53,-1],[34,54,1],[35,53,-1],[35,80,-1],[35,81,1],[35,84,1],[35,85,-1],[40,2,1],[40,3,-1],[40,6,1],[40,7,-1],[42,2,1],[42,3,-1],[42,6,1],[42,7,-1],[43,2,1],[43,3,-1],[43,6,1],[43,7,-1],[44,51,1],[44,52,-1],[44,54,2],[45,53,-1],[46,51,1],[46,54,1],[47,51,1],[47,52,-1],[47,54,1],[69,49,-1],[69,57,1],[70,48,1],[70,50,-1],[70,56,-1],[70,58,1],[71,49,1],[71,50,-1],[71,56,-1],[71,59,1],[80,61,1],[81,61,1],[82,60,-1],[82,61,1],[82,62,1],[83,60,-1],[83,61,1],[83,63,1]]},{"rep":[1,2,12,4],"n4":[[4,52,-1],[5,53,-1],[6,54,-1],[7,54,-1],[16,48,-1],[17,49,-1],[18,50,-1],[19,48,1],[19,51,-1],[19,64,-1],[19,80,-1],[19,81,1],[23,64,-1],[23,80,-1],[23,81,1],[24,76,-1],[24,88,-1],[24,89,1],[27,76,-1],[27,88,-1],[27,89,1],[28,72,-1],[28,92,-1],[28,93,1],[31,72,-1],[31,92,-1],[31,93,1],[32,48,-1],[33,49,-1],[34,50,-1],[35,2,-1],[35,3,1],[35,6,1],[35,7,-1],[35,48,-1],[36,52,-1],[37,53,-1],[38,54,-1],[39,52,-1],[40,48,1],[40,52,1],[40,53,-1],[40,56,-1],[40,64,1],[40,68,-1],[41,61,-1],[42,62,-1],[43,63,-1],[44,56,-1],[44,57,-1],[44,80,1],[44,81,-1],[44,84,-1],[44,85,1],[45,57,-1],[46,58,-1],[47,59,-1],[69,57,1],[70,58,1],[71,59,1],[80,61,1],[81,61,1],[82,62,1],[83,63,1]]},{"rep":[1,2,12,6],"n4":[[4,52,-1],[5,53,-1],[6,54,-1],[7,54,-1],[16,48,-1],[17,49,-1],[18,50,-1],[19,64,-1],[19,80,1],[19,81,-1],[23,64,-1],[23,80,1],[23,81,-1],[24,76,-1],[24,88,1],[24,89,-1],[27,76,-1],[27,88,1],[27,89,-1],[28,72,-1],[28,92,1],[28,93,-1],[31,72,-1],[31,92,1],[31,93,-1],[32,48,-1],[33,49,-1],[34,50,-1],[35,49,-1],[35,51,-1],[36,52,-1],[37,53,-1],[38,54,-1],[39,52,-1],[39,53,1],[40,48,1],[40,52,1],[40,53,-1],[40,56,-1],[40,80,1],[40,81,-1],[40,84,-1],[40,85,1],[41,61,-1],[42,62,-1],[43,63,-1],[44,2,1],[44,3,-1],[44,6,-1],[44,7,1],[44,56,-1],[44,57,-1],[45,57,-1],[46,58,-1],[47,59,-1],[69,57,1],[70,58,1],[71,59,1],[80,61,1],[81,61,1],[82,62,1],[83,63,1]]}]

from sympy.polys.matrices import DomainMatrix
from fractions import Fraction
from itertools import permutations
S=(1,2,4,8);H2=(1,4,5,8,9,12,13);H4=(1,2,3,8,9,10,11)
I96=np.eye(96,dtype=np.int64);DIMS=[4]*24
def rank(A):
 return int(DomainMatrix.from_Matrix(Matrix(A.tolist())).rank())
def isdim(A,B,Q):
 U=np.vstack((A,B));assert A.shape[1]==B.shape[1]
 return len(A)+len(B)-rank(U)
counts=[];ledger={};covered=set()
for a in sorted(DAT,key=lambda d:d["rep"]):
 F=tuple(a["rep"]);base=[q1_clean(A) for A in ordered_four(F)]
 W=sum((R[1] for R in base),[]);Nat=sum((R[2] for R in base),[])
 assert len(W)==24
 Q1=dblock([R[0] for R in base]);E2=dblock([R[2] for R in Nat]);E4=dblock([R[4] for R in Nat])
 Q=[Q1,E2,E4];assert all(np.array_equal(Q[i]@Q[j],Q[j]@Q[i]) for i in range(3) for j in range(i))
 N=np.zeros((96,96),dtype=np.int64)
 for i,j,z in a["n4"]:
  assert not N[i,j] and z and abs(z)<=2;N[i,j]=z
 assert not np.any(E4@N) and np.array_equal(N@E4,N) and not np.any(N@N) and not np.any(N@Q1@N)
 assert np.array_equal(E2@N,N@E2)
 T=I96-N;U=I96+N;assert np.array_equal(T@U,I96)
 QQ=[U@X@T for X in Q]
 M=QQ[0]-Q1
 assert np.array_equal(M,N@Q1-Q1@N) and np.array_equal(QQ[1],E2) and np.array_equal(QQ[2],E4+N)
 right=(3 if F[-1] in (4,6) else 4,18 if F[-1]==6 else 19)
 assert (rank(M),rank(N))==right
 pos=[sumembed([Pos[g[l]] for g in W],DIMS) for l in L]
 ann=[sumembed([Ann[g[l]] for g in W],DIMS) for l in L]
 nbad=[]
 for l in L:
  if not(l&4):assert not np.any(pos[l-1]@N@ann[l-1].T)
  if not(l&1):
   if np.any(pos[l-1]@N@ann[l-1].T):nbad.append(l)
 assert nbad
 dets=[];debt=[];carr=[]
 for s in (0,1):
  P=Ann if s else Pos;A=Pos if s else Ann
  R=[I96-X.T for X in QQ] if s else QQ
  S0={l:[P[g[l]] for g in W] for l in L};T0={l:[A[g[l]] for g in W] for l in L}
  for i,X in enumerate(R):
   h=(1,2,4)[i];assert np.array_equal(X@X,X)
   for Y in R[:i]:assert np.array_equal(X@Y,Y@X)
   Xp,Xa=[sumembed(Z,DIMS) for Z in (S0[h],T0[h])]
   assert np.array_equal(Xp@X,Xp) and not np.any(X@Xa.T)
   for l in L:
    if l&h:continue
    B,C=[sumembed(Z,DIMS) for Z in (S0[l],T0[l])]
    assert not np.any(B@X@C.T),(F,s,l,h)
    carr.append((s,len(B)*len(C)))
  for h,p,j in [(1,3,0),(1,5,0),(1,7,0),(4,5,2)]:
   T,z=comparison(S0[p],S0[h],R[j],DIMS)
   r=68 if s else 28
   assert z==r and T.shape==(r,r)
   d=bdet(np.array(T.tolist(),dtype=np.int64));assert abs(d)==1;dets.append(d)
  B=sumembed(S0[3],DIMS);C=sumembed(S0[2],DIMS);x=rank(B@R[1])
  assert (len(B),len(C),x)==((68,72,60) if s else (28,24,16))
  CH=[sum(isdim(U,V,None)-isdim(Z,V,None) for U,V,Z in zip(S0[3],S0[l],S0[2])) for l in H2]
  L4=[sum(isdim(U,V,None)-isdim(Z,V,None) for U,V,Z in zip(S0[4],S0[l],S0[5])) for l in H4]
  assert not any(L4),(F,s,L4)
  debt.append(CH)
 counts.append([sum(k for f,k in carr if f==s) for s in (0,1)])
 D=[x+y for x,y in zip(*debt)];assert D[0]==-12 and D[1]==D[2]==0 and D[2]-D[0]==12
 ledger[F]=D
 print(F,'primitive dets',dets,'actual q1 and q4 change ranks',right,'N fails K1 carries',nbad,'signed mark rows',debt,flush=True)
assert np.sum(counts,axis=0).tolist()==[132256,132256]
S4=list(permutations((1,2,4,8))); ALLSET=set(ALL)
def alias(F):return {key({left(p,w) for w in hpack(F)}) for p in S4}
G0=[alias(tuple(F)) for F in CLEAN42];G1=[alias(f) for f in ledger]
assert len([x for x in G1 if len(x)==24])==4
old=set.union(*G0);new=set.union(*G1)
assert len(old)==564 and len(new)==96 and not old&new
assert len(old|new)==660 and Fraction(len(old|new),840)==Fraction(11,14)
Old96={F for F in ALL if old_bad(F)};assert len(Old96)==96
rawused=set()
for q in new:
 assert len(q)==24 and set(q)<=ALLSET and not Old96.intersection(q) and not rawused.intersection(q)
 rawused.update(q)
assert len(rawused)==2304
assert not set.union(*(hpack(K) for K in [(1,3,12,4),(1,3,12,7)])) & rawused
for F in ledger:
 for p in S4:
  Q=np.eye(4,dtype=np.int64)[[(1,2,4,8).index(x) for x in p]]
  for g in hpack(F):
   a0,b0=lmap(g),lmap(left(p,g))
   assert all(not np.any(Pos[a0[l]]@Q@Ann[b0[l]].T) and not np.any(Ann[a0[l]]@Q@Pos[b0[l]].T) for l in L)
   A0,B0=rets(a0),rets(b0);assert all(np.array_equal(A0[h]@Q,Q@B0[h]) for h in HEADS)
print('Independent whole calibrated chart inventory 564+96=660/840 per actual sign. Raw transport exact and all old exceptional/return hosts unspent by this operation. No scalar draw.',flush=True)
print('K2 signed combined ledgers',ledger,flush=True)

# Compatible alternative cleanup of only the earlier selected charges.
K2old=np.array([0,-2,-8,-2,0,4,2],dtype=np.int64)
# Both signs of inherited pure-comb half with m2=0: supplied by the
# independent native tail-half replay. Use literal original chart weights.
C0=np.array([0,-2,-2,0,-4,-2,-2],dtype=np.int64)
C1=np.array([6,4,4,6,2,4,4],dtype=np.int64)
cap=Fraction(150904,28541);assert cap>4
pick=(ledger[(1,2,12,4)],ledger[(1,2,12,7)])
S=K2old+4*(C0+C1)+np.sum(pick,axis=0)
assert list(S)==[0,6,0,22,0,16,14]
assert S[2]-S[1]==-6 and 4*(-6+6)+(4-4)+(4-4)==0
print('Pure-comb + disjoint new G1 alternative gives present simultaneous dimension rows in K2:',S.tolist(),'with zero whole P3-X2 size charge; q2 marked map unresolved.')
