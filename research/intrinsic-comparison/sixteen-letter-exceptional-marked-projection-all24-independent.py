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
def signs_pair(Z,q,f,sign):
 P=[];A=[]
 for z in Z:
  P.append((Ann if sign else Pos)[z[q]])
  A.append((Pos if sign else Ann)[z[q]])
 for c in COORD:
  bit=(q==c or q==14)^bool(sign)
  P.append(np.array([[1]],dtype=np.int64) if bit else np.empty((0,1),dtype=np.int64))
  A.append(np.empty((0,1),dtype=np.int64) if bit else np.array([[1]],dtype=np.int64))
 return P,A
def packet(W,RR):
 p,fib,within,eff=shape(W,RR)
 occ=[s for s,g in enumerate(W) if len(Pos[g[1]])>0]
 full=[s for s,g in enumerate(W) if g[1]==15]
 if not (len(eff)==2 and len(full)==1):return None
 t=full[0]; J=next(i for i in range(4) if i not in (t,t^1))
 F=np.array([r for _,r in within]);assert not np.any(F@p)
 B=[];BB=[]
 z=VR[fib[1][0]]-VR[fib[0][0]]
 for g,P in zip(W,RR):
  if g[1] in Root:
   r=Root[g[1]][2];u=r*(r@p)
  else:
   u=z.copy()
   for h in (2,4):u-=u@P[h]
  assert u@p==1
  U=np.vstack((F,u));B.append(U);BB.append(inv(U))
 R1=np.zeros((16,16),dtype=np.int64)
 for s in range(4):
  sel=[s] if s in occ else occ
  for r in sel:R1[4*s:4*s+4,4*r:4*r+4]+=np.outer(p,B[r][3])
  for eta in (1,-1):
   X=(BB[s][:,:3]*np.array([1 if f==0 else eta for f,_ in within]))@F
   if np.array_equal(RR[s][2]@X,X@RR[t][2]):break
  else:raise AssertionError
  R1[4*s:4*s+4,4*t:4*t+4]+=X
 E2=dblock([R[2] for R in RR]);E4=dblock([R[4] for R in RR])
 assert np.array_equal(R1@E2,E2@R1)
 def root(j):
  Z=np.zeros(16,dtype=np.int64); Z[4*j:4*j+4]=Root[W[j][4]][2];return Z
 g=root(t);iv=np.flatnonzero(g)[0];G=[]
 for s in (t,t^1,J,J):
  r=root(s);u=r@R1;z=u[iv]*g[iv]
  assert abs(z)==1 and np.array_equal(u,z*g)
  G.append(r*z)
 G=np.array(G);bad=E4@R1-R1@E4
 FF=np.zeros((16,4),dtype=np.int64);FF[:,0]=bad[:,iv]*g[iv]
 assert np.any(bad) and np.array_equal(FF@G,bad)
 D1=np.zeros((4,4),dtype=np.int64);D1[:,0]=1
 Q1=dblock([R1,D1]);Q1[:16,16:]=FF
 Q2=dblock([E2,np.zeros((4,4),dtype=np.int64)])
 Q4=dblock([E4,np.zeros((4,4),dtype=np.int64)]);Q4[16:,:16]=G
 DD=smith_normal_form(Matrix(G.tolist()),domain=ZZ);nz=[DD[i,i] for i in range(4) if DD[i,i]]
 assert len(nz)==3 and all(abs(x)==1 for x in nz)
 return Q1,Q2,Q4,FF,G

I44=np.eye(44,dtype=np.int64); I4=np.eye(4,dtype=np.int64); LSET=set(L)
def sorb(b,dense):
 Z=[frozenset(LSET-{a,b} if dense else {a,b}) for a in COORD]
 W=[i for i,m in enumerate(Z) if 1 in m]
 X=np.zeros((4,4),dtype=np.int64)
 for s in range(4):X[s, [s] if s in W else W]=1
 return Z,X,np.diag([int(2 in m) for m in Z]),np.diag([int(4 in m) for m in Z])
AUX=[sorb(b,sg) for b,sg in ((14,1),(2,1),(2,1),(4,0),(6,0),(12,0))]
MASKS=[frozenset((l,14)) for l in COORD]+[m for T in AUX for m in T[0]]
def actual_marks(W,l,sg):
 U=[(Ann if sg else Pos)[g[l]] for g in W]
 A=[(Pos if sg else Ann)[g[l]] for g in W]
 for S in MASKS:
  ok=(l in S)^bool(sg)
  U.append(np.ones((int(ok),1),dtype=np.int64))
  A.append(np.ones((int(not ok),1),dtype=np.int64))
 return U,A
def primitive_rank(X):
 D=smith_normal_form(Matrix(X.tolist()),domain=ZZ)
 a=[D[i,i] for i in range(min(D.shape)) if D[i,i]]
 assert all(abs(u)==1 for u in a)
 return len(a)
def augmented(W,RR,B):
 base1,base2,base4=B[:3]
 Q1=dblock([base1,*[x[1] for x in AUX]])
 Q2=dblock([base2,*[x[2] for x in AUX]])
 Q4=dblock([base4,*[x[3] for x in AUX]])
 pristine=Q4.copy()
 oldnatural=pristine.copy();oldnatural[:20,:20]=dblock([*[R[4] for R in RR],np.zeros((4,4),dtype=np.int64)])
 sh=next(i for i,g in enumerate(W) if g[1]==15)
 sl=next(i for i,g in enumerate(W) if g[5]==15)
 assert sl==sh^2
 def coeff(slot,l):
  r=Root[W[slot][l]][2];j=np.flatnonzero(r)[0]
  q=np.zeros(20,dtype=np.int64);q[4*slot+j]=r[j]
  return q
 A=base1@base2@coeff(sh,2)
 B=base1@coeff(sl,1)
 D=np.zeros(20,dtype=np.int64);D[18]=1
 p4={v:bool(W[sl].index(v)&4) for v in V}
 fibers=[[v for v in V if p4[v]==s]for s in (False,True)]
 small=next(H for H in fibers if len(H)==2)
 i,j,_=Root[W[sl][4]]
 P=next(v for v in small if v not in (i,j))
 assert len(set((i,j))&set(small))==1
 C=np.zeros(20,dtype=np.int64);C[4*sl:4*sl+4]=[int(v==P)-int(P==0) for v in V[1:]]
 def arrow(a,y,off):
  Q4[:20,off:off+4]+=np.outer(a,y)
 arrow(A,I4[2],20)
 arrow(B,I4[2],24)
 arrow(C,np.array([1,-1,-1,-1]),28)
 arrow(D,I4[1]-I4[0],32)
 Q4[38,32:36]+=I4[3]-I4[0]
 Q4[42,32:36]+=I4[2]-I4[0]
 assert primitive_rank(Q4-pristine)==6
 assert primitive_rank(Q4-oldnatural)==9
 return Q1,Q2,Q4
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
MUT=[{"r":[1,3,12,4],"f":[1,3,15,4],"p":[[2,7,1],[2,6,1],[2,5,1],[2,4,1],[0,7,-1],[0,6,-2],[0,5,-1],[0,4,-1],[1,6,1],[1,5,1]],"n4":[[35,2,-1],[35,3,1],[35,81,1],[36,17,1],[36,20,1],[37,16,1],[37,21,1],[38,18,1],[38,22,1],[39,17,1],[39,21,1],[39,23,1],[39,81,1],[40,81,-1],[41,81,-1],[44,85,-1],[45,85,-1],[48,21,1],[49,20,1],[50,22,1],[51,6,-1],[51,7,1],[51,20,1],[51,64,1],[52,17,1],[53,16,1],[54,18,1],[55,17,1],[55,19,-1],[55,64,1],[56,68,-1],[57,68,-1],[60,64,-1],[61,64,-1],[77,20,-1],[77,21,1],[77,28,-1],[77,29,1],[78,30,-1],[79,20,-1],[79,22,1],[79,29,1],[79,31,-1],[92,16,-1],[92,17,1],[92,24,-1],[92,25,1],[94,26,1],[95,17,1],[95,18,-1],[95,24,-1],[95,27,1]]},{"r":[1,3,12,7],"f":[1,3,15,7],"p":[[2,7,1],[2,6,1],[2,5,1],[2,4,1],[1,7,-1],[1,4,-1],[0,6,-1]],"n4":[[35,6,1],[35,7,-1],[35,81,1],[36,17,-1],[37,16,-1],[38,18,-1],[39,16,-1],[39,19,-1],[39,81,-1],[40,81,-1],[41,81,-1],[44,85,1],[45,85,1],[48,21,1],[49,20,1],[50,22,1],[51,2,-1],[51,3,1],[51,21,1],[51,64,-1],[55,23,-1],[55,64,1],[56,68,1],[57,68,1],[60,64,-1],[61,64,-1],[77,20,-1],[77,21,1],[77,28,-1],[77,29,1],[78,22,-1],[78,30,-1],[79,20,-1],[79,22,1],[79,29,1],[79,31,-1],[92,16,1],[92,17,-1],[92,24,1],[92,25,-1],[94,18,-1],[94,26,-1],[95,17,-1],[95,18,1],[95,24,1],[95,27,-1]]}]

from sympy.polys.matrices import DomainMatrix
from fractions import Fraction
from itertools import permutations, combinations
ANCH=(3,5,9,14)
W0=[lmap(f) for f in four_frames(ANCH)];RR0=list(map(rets,W0))
OLD=augmented(W0,RR0,packet(W0,RR0))
DIMS=[4]*4+[1]*28+[4]*24
assert sum(DIMS)==140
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
def prim_diag(X):
 S=smith_normal_form(Matrix(np.asarray(X).tolist()),domain=ZZ)
 return [abs(int(S[i,i])) for i in range(min(S.shape)) if S[i,i]]
for item,counters in zip(MUT,(78060,75852)):
 R=tuple(item["r"]);FR=ordered_four(R);r=FR.index(tuple(item["f"]));assert r==1
 data=[q1_clean(F) for F in FR]
 NW=sum((B[1] for B in data),[]);NR=sum((B[2] for B in data),[])
 D=[dblock([B[0] for B in data]),dblock([x[2] for x in NR]),dblock([x[4] for x in NR])]
 for i,j,z in item["n4"]:D[2][i,j]+=z
 BASE=[dblock([a,b]) for a,b in zip(OLD,D)]
 for sg in (1,0):
  CC=[I140-B.T for B in BASE] if sg else [B.copy() for B in BASE]
  Unc=CC[2].copy()
  for i,j,z in item["p"]:
   if sg:CC[2][44+16*r+i,j]+=z
   else:CC[2][j,44+16*r+i]-=z
  N=CC[2]-Unc
  def ma(l):
   P,A=actual_marks(W0,l,sg)
   P.extend((Ann if sg else Pos)[g[l]] for g in NW)
   A.extend((Pos if sg else Ann)[g[l]] for g in NW)
   return P,A
  marks={l:ma(l) for l in L};c=0;dets=[]
  for j,h in enumerate(HEADS):
   Q=CC[j];assert np.array_equal(Q@Q,Q)
   for i in range(j):assert np.array_equal(Q@CC[i],CC[i]@Q),(R,sg,h,i)
   UU,VV=[sumembed(x,DIMS) for x in marks[h]]
   assert np.array_equal(UU@Q,UU) and not np.any(Q@VV.T)
   for l in L:
    if l&h:continue
    UU,VV=[sumembed(x,DIMS) for x in marks[l]]
    assert not np.any(UU@Q@VV.T),(R,sg,h,l)
    c+=len(UU)*len(VV)
   for p in (PART if h==1 else (5,) if h==4 else ()):
    T,d=comparison(marks[p][0],marks[h][0],Q,DIMS)
    assert d==T.shape[0]==T.shape[1]==(92 if sg else 48)
    dt=bdet(np.array(T.tolist(),dtype=np.int64));assert abs(dt)==1
    dets.append(dt)
  assert c==counters
  P=marks[5][0];X=marks[4][0];A=marks[1][1]
  Ip=sumembed([intersect(p,a,d) for p,a,d in zip(P,A,DIMS)],DIMS)
  Ix=sumembed([intersect(x,a,d) for x,a,d in zip(X,A,DIMS)],DIMS)
  if sg:
   Y=Ip@(I140-CC[1]);got=Ix@(I140-CC[1])
   assert prim_diag(got[:,:44])==[1,1,1]
   rnk=lambda A:int(DomainMatrix.from_Matrix(Matrix(A.tolist())).rank())
   assert rnk(got)-rnk(Y)==1 and rnk(Y[:,44:])==rnk(got[:,44:])
   print('Enlarged dual negative whole mark source/target are still',rnk(Y),rnk(got),flush=True)
   S0=(Y@Unc)[:,:44];S1=(Y@CC[2])[:,:44]
   assert prim_diag(S0)==[1,1] and prim_diag(S1)==[1,1,1]
   assert prim_diag((Y@N)[:,:44])==[1]
   z=next(v for v in (Y@N)[:,:44] if np.any(v) and rnk(np.vstack((S0,v)))==3)
   full=np.r_[z,np.zeros(96,dtype=np.int64)]
   assert rnk(np.vstack((Y@CC[2],full)))==19 and rnk(Y@CC[2])==18
   print('Explicit target of old filled projection but no full marked lift:',[(i,int(x)) for i,x in enumerate(z) if x],flush=True)
   print('Dual actual old marked negative 2→3 primitive; independent direct incoming rank1.',flush=True)
  else:
   Qpart=CC[1]
   Y=sumembed(P[:32],DIMS[:32])@Qpart[:44,:44]
   W=sumembed(A[32:],DIMS[32:])
   Y0=Y@N[:44,44:]@W.T
   print('Actual primal + sector outgoing on P5/A1 into donor X4/A1:',prim_diag(Y0),flush=True)
   assert prim_diag(Y0)==[1]
   assert not np.any((Ip@Qpart)@N[:,44:]@W.T)
  print('four whole lattice minors/actual marks',R,sg,dets,c,flush=True)

CLEAN42=[[1,2,4,8],[1,2,4,10],[1,2,4,11],[1,2,4,13],[1,2,4,15],[1,3,4,8],[1,3,4,9],[1,3,4,11],[1,3,4,12],[1,3,4,13],[1,3,4,15],[1,3,12,4],[1,3,12,7],[1,6,10,2],[1,6,10,3],[1,6,10,8],[1,6,10,9],[1,6,10,14],[1,6,10,15],[1,7,2,8],[1,7,2,9],[1,7,2,11],[1,7,2,15],[1,7,8,2],[1,7,10,3],[1,7,10,8],[1,7,10,9],[1,7,10,14],[1,7,10,15],[1,15,2,4],[1,15,2,5],[1,15,2,7],[3,4,9,1],[3,4,9,5],[3,4,9,11],[3,4,9,15],[3,5,9,1],[3,5,9,2],[3,5,9,7],[3,15,5,1],[3,15,5,7],[1,2,4,9]]

def left(f,A):return tuple(lmap(f)[x] for x in A)
def hpack(F):return {a for R in ordered_four(F) for a in four_frames(R)}
def key(X):return tuple(sorted(X))
def fpack(F):return key(four_frames(F))
SX=list(permutations((1,2,4,8)))
oldset={fpack(F) for F in ALL if old_bad(F)}
assert {fpack(left(g,ANCH)) for g in SX}==oldset and len(oldset)==24
baseH=[hpack(tuple(x['r'])) for x in MUT]
oldused=set.union(*(set(q) for q in oldset));used=oldused.copy()
sups=[{key({left(g,F) for F in B}) for g in SX} for B in baseH]
assert not sups[0]&sups[1] and [len(s) for s in sups]==[12,12]
stabs=[[g for g in SX if {left(g,F) for F in B}==B] for B in baseH]
assert stabs==[[(1,2,4,8),(2,1,4,8)]]*2
Hclasses=lambda F:{key({left(g,x) for x in hpack(F)}) for g in SX}
preaccepted=[Hclasses(tuple(F)) for F in CLEAN42]
assert len(preaccepted)==42 and sum(len(q) for q in preaccepted)==564
assert sum(sups[0]==q for q in preaccepted)==sum(sups[1]==q for q in preaccepted)==1
for B in baseH:
 assert not any(old_bad(F) for F in B)
picks=[set(),set()]
for g in SX:
 j=int(g[0]>g[1]);D={left(g,F) for F in baseH[j]};assert not (used&D)
 picks[j].add(key(D));used|=D
 assert key(D) in sups[j]
 # Algebraic transport verified on every actual chart and all 15 marked labels.
 T=np.eye(4,dtype=np.int64)[[(1,2,4,8).index(x) for x in g]]
 for F in baseH[j]|set(four_frames(ANCH)):
  A=lmap(F); B=lmap(left(g,F));R,S=rets(A),rets(B)
  for l in L:
   assert not np.any(Pos[A[l]]@T@Ann[B[l]].T)
   assert not np.any(Ann[A[l]]@T@Pos[B[l]].T)
  assert all(np.array_equal(R[h]@T,T@S[h]) for h in HEADS)
assert picks==sups and len(oldused)==96 and len(used)==672
rho=Fraction(3995740,12166416)/161280;lam=24*rho
assert rho==Fraction(28541,14015711232) and lam==Fraction(28541,583987968)
print('All 24 exact transport assignments, 96 old and 576 clean raw original chart slots per sign disjoint. Both donor types already in earlier 564 clean H cosets; no net added coverage or extra scalar reserve. Old layer projection only.',flush=True)
