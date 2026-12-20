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
CLEAN42=[[1,2,4,8],[1,2,4,10],[1,2,4,11],[1,2,4,13],[1,2,4,15],[1,3,4,8],[1,3,4,9],[1,3,4,11],[1,3,4,12],[1,3,4,13],[1,3,4,15],[1,3,12,4],[1,3,12,7],[1,6,10,2],[1,6,10,3],[1,6,10,8],[1,6,10,9],[1,6,10,14],[1,6,10,15],[1,7,2,8],[1,7,2,9],[1,7,2,11],[1,7,2,15],[1,7,8,2],[1,7,10,3],[1,7,10,8],[1,7,10,9],[1,7,10,14],[1,7,10,15],[1,15,2,4],[1,15,2,5],[1,15,2,7],[3,4,9,1],[3,4,9,5],[3,4,9,11],[3,4,9,15],[3,5,9,1],[3,5,9,2],[3,5,9,7],[3,15,5,1],[3,15,5,7],[1,2,4,9]]

def left(f,A):return tuple(lmap(f)[x] for x in A)
def hpack(F):return {a for R in ordered_four(F) for a in four_frames(R)}
def key(X):return tuple(sorted(X))
def fpack(F):return key(four_frames(F))
from sympy.polys.matrices import DomainMatrix
def rk(A):return int(DomainMatrix.from_Matrix(Matrix(A.tolist())).rank())
AFX=[[168,77,1],[168,76,-1],[172,91,1],[172,88,-1]]
BFX=[[96,168,1],[97,168,1],[98,168,1],[99,168,1],[4,172,1],[5,172,1],[6,172,1],[7,172,1],[99,78,1],[99,77,-1],[98,78,1],[98,76,-1],[6,90,1],[6,88,-1],[5,91,-1],[5,90,1]]
MODES=[[-1,[[239,118,1],[238,118,1]]],[1,[[227,30,1]]],[-1,[[159,26,1],[158,26,1],[157,26,1],[156,26,1]]],[-1,[[211,207,1]]],[-1,[[214,22,1]]],[1,[[213,114,1]]],[-1,[[72,203,1],[71,203,-1],[70,203,-1],[64,203,-1],[63,203,1],[62,203,1]]],[-1,[[226,122,1]]],[-1,[[210,194,1]]],[-1,[[208,189,1]]],[-1,[[212,185,1]]],[-1,[[153,173,1]]],[1,[[139,169,1],[138,169,1],[137,169,1],[136,169,1]]],[-1,[[209,22,1]]],[-1,[[214,198,1]]],[-1,[[233,33,1],[232,32,1]]],[-1,[[42,76,1]]],[-1,[[235,125,1],[234,124,1]]],[-1,[[134,80,1]]],[-1,[[237,32,1],[236,33,1]]],[-1,[[18,84,1]]],[-1,[[163,118,1],[162,118,1],[161,118,1],[160,118,1]]],[-1,[[239,124,1],[238,125,1]]],[-1,[[110,88,1]]]]

from collections import Counter
SEED=(3,5,9,14); F0=list(sorted(hpack(SEED))); fs=[];ctx=set()
for a in F0:
 if a in ctx:continue
 F=four_frames(a);assert not ctx.intersection(F);ctx.update(F);fs.append(a)
assert fs==[(3,5,9,14),(3,5,10,14),(3,5,12,14),(3,5,15,14),(9,5,3,14),(9,5,6,14)]
cfg=[];ops=[[],[],[]]
for a in fs:
 X=[lmap(f) for f in four_frames(a)];D=[rets(g) for g in X]
 G=[4]*4
 Vec=[tuple([Pos[g[l]] for l in L]) for g in X]
 AnnVec=[tuple([Ann[g[l]] for l in L]) for g in X]
 if old_bad(a):
  B=augmented(X,D,packet(X,D))
  for Mask in MASKS:
   Vec.append(tuple(np.ones((int(l in Mask),1),dtype=np.int64) for l in L))
   AnnVec.append(tuple(np.ones((int(l not in Mask),1),dtype=np.int64) for l in L))
  G.extend([1]*28)
 else:
  r,W,RR=q1_clean(a)
  assert X==W
  B=(r,dblock([u[2] for u in D]),dblock([u[4] for u in D]))
 for j,Q in enumerate(B):ops[j].append(Q)
 cfg.extend((d,v,w,None if d==4 else Mask) for d,v,w,Mask in zip(G,Vec,AnnVec,[None]*4+MASKS))
assert sum(d for d,*_ in cfg)==152
# Discovered coordinate ordering is part of the sparse certificate; verify the
# native physical shell independently using actual bit incidence and orbit maxima.
def mask(L):return sum(1<<(l-1) for l in L)
def lm(bits):return frozenset(l for l in L if bits>>(l-1)&1)
def transform(m,F):
 q=lmap(F)
 return mask({q[u] for u in lm(m)})
solo=Counter(map(mask,MASKS));shell={}
for m,w in solo.items():
 for K in HH:
  q=transform(m,K);shell[q]=max(w,shell.get(q,0))
assert len(shell)==66 and sum(shell.values())==72
reserved=Counter({m:2*(d-solo[m]) for m,d in shell.items() if d>solo[m]})
handled=set()
for m,n in reserved.items():
 if m in handled:continue
 Rs=sorted({transform(m,(1^t,2,4,8)) for t in (0,2,4,6)})
 assert not handled.intersection(Rs) and all(reserved[x]==n for x in Rs)
 handled.update(Rs)
 Vv=[lm(u) for u in Rs]; yes=[int(1 in u) for u in Vv]
 pos=[i for i,t in enumerate(yes) if t];neg=[i for i,t in enumerate(yes) if not t]
 R1=np.zeros((len(Rs),len(Rs)),dtype=np.int64)
 for j,b in enumerate(yes):
  use=[j] if b else pos if len(pos) in (1,3) else [pos[neg.index(j)]] if len(pos)==2 else []
  R1[j,use]=1
 U=[R1,*[np.diag([int(h in m) for m in Vv]) for h in (2,4)]]
 Vp=[tuple(np.ones((int(l in k),1),dtype=np.int64) for l in L) for k in Vv]
 Vq=[tuple(np.ones((int(l not in k),1),dtype=np.int64) for l in L) for k in Vv]
 for leg in range(n):
  cfg.extend((1,v,w,m) for v,w,m in zip(Vp,Vq,Vv))
  for j,X in enumerate(U):ops[j].append(X)
assert len(handled)==len(reserved) and sum(reserved.values())==88
DIMS=[v[0] for v in cfg];OFF=np.cumsum([0]+DIMS);n=int(OFF[-1]);assert n==240
where={OFF[i]:r for i,(d,p,a,r) in enumerate(cfg) if d==1}
assert where[168]==where[172]==frozenset((4,9))
sc=Counter(q for q in where.values());assert sc[frozenset((4,9))]>=2
assert sc==Counter({lm(x):2*y for x,y in shell.items()})
rho=Fraction(3995740,12166416)/161280;lam=24*rho
pairs=Fraction(254625,12166416)/210
alpha=Fraction(58200,28541)
assert pairs/lam==alpha and all((sc[v]+sc[frozenset(L)-v])*12*rho<=pairs for v in sc)
base=list(map(dblock,ops));I240=np.eye(n,dtype=np.int64)
assert all(base[h][168,168]==base[h][172,172]==(1 if h==2 else 0) for h in range(3))
Q1,Q2,Q4=base
def mat(A,v=1):
 X=np.zeros((n,n),dtype=np.int64)
 for i,j,z in A:X[i,j]+=v*z
 return X
A=mat(AFX);B=mat(BFX[:8]);C=mat(BFX[8:])
def comm(A,B):return A@B-B@A
assert not np.any(comm(Q1,B)+comm(A,Q4)) and not np.any(comm(Q1,C)+comm(A,B)) and not np.any(comm(A,C))
assert np.any(comm(A,B)) and np.any(comm(Q1,C))
assert all(not np.any(Q4@T) and np.array_equal(T@Q4,T) for T in (B,C))
assert all(not np.any(U@T) for U in (B,C) for T in (B,C))
assert not np.any(comm(Q2,A)) and not np.any(comm(Q2,B)) and not np.any(comm(Q2,C))
def checkmat(Q,s):
 RA=[I240-R.T for R in Q] if s else Q
 MS={l:([r[2 if s else 1][l-1] for r in cfg],[r[1 if s else 2][l-1] for r in cfg]) for l in L}
 carr=0;dets=[]
 for i,h in enumerate(HEADS):
  R=RA[i];assert np.array_equal(R@R,R)
  for S in RA[:i]:assert np.array_equal(R@S,S@R)
  P,X=[sumembed(v,DIMS) for v in MS[h]]
  assert np.array_equal(P@R,P) and not np.any(R@X.T)
  for l in L:
   if not l&h:
    a,b=[sumembed(v,DIMS) for v in MS[l]];assert not np.any(a@R@b.T),(s,h,l)
    carr+=len(a)*len(b)
  if h==1:
   for p in (3,5,7):
    C0,r=comparison(MS[p][0],MS[h][0],R,DIMS)
    assert r==C0.shape[0]==C0.shape[1]==(128 if s else 112)
    d=bdet(np.asarray(C0.tolist(),dtype=np.int64));assert abs(d)==1;dets.append(d)
 assert carr==278656
 return carr,dets
E1=Q1+A;E4=Q4+B+C
for R in (A,):
 assert np.array_equal(R@Q1,R) and not np.any(Q1@R)
Q41=E4.copy()
for s in (0,1):print('Two-jet actual whole signed checks',s,checkmat([E1,Q2,Q41],s),flush=True)
Pm=sumembed([r[1][4] for r in cfg],DIMS);Tm=sumembed([r[1][3] for r in cfg],DIMS);Ta=sumembed([r[2][3] for r in cfg],DIMS)
T0=Q4@Ta.T;T1=E4@Ta.T;assert not np.any(T0) and not np.any(T1)
assert rk(Pm@Q4)==rk(Pm@E4)==86
e=np.eye(n,dtype=np.int64)
F1=e[78]+e[79];F2=e[89]+e[90];F=np.vstack((F1,F2)).T
F0=Pm@Q4@F;Fv=Pm@E4@F
assert not np.any(F0) and rk(Fv)==2
receivers=[(j,[int(x) for x in np.flatnonzero(r)],list(map(int,z))) for j,(r,z) in enumerate(zip(Pm,Fv)) if np.any(z)]
assert receivers==[(2,[5],[0,1]),(3,[6],[0,1]),(38,[98],[1,0]),(39,[99],[1,0])]
print('Nonzero actual quadratic cancellation; literal first stage rank remains 86; genuine two target directions:',receivers,flush=True)
matm=[mat(m,w) for w,m in MODES]
assert len(matm)==24
for k,M in enumerate(matm):
 assert np.array_equal(M@Q4,M) and not np.any(Q4@M),(k,'strict own')
 assert not np.any(comm(E1,M)) and not np.any(comm(Q2,M)),k
 for l in L:
  if not l&4:
   U=sumembed([r[1][l-1] for r in cfg],DIMS);V0=sumembed([r[2][l-1] for r in cfg],DIMS)
   assert not np.any(U@M@V0.T),(k,l)
for k,M in enumerate(matm,1):
 E4+=M
 if k<=13 or k in (15,17,19,21,24):
  y=rk(Pm@E4);e=86+k if k<=13 else {15:100,17:101,19:102,21:103,24:104}[k]
  assert y==e,(k,y,e)
  assert prim_diag(Pm@E4)==[1]*e
  print('Grouped exact primitive q4 progression',k,rk(Pm@E4),flush=True)
Q2MODES=[[-1,[[75,21,1],[73,21,1],[71,21,1],[69,21,1],[66,21,1],[64,21,1],[65,21,1],[62,21,1],[60,21,1],[61,21,1]]],[1,[[117,113,1],[116,113,1]]],[1,[[109,187,1],[109,186,-1],[109,185,-1],[109,184,-1],[102,212,1],[101,212,1],[100,212,1],[103,187,-1],[101,187,-1],[103,186,1],[101,186,1],[103,185,1],[102,185,1],[100,185,1],[101,185,2],[103,184,1],[101,184,1]]],[-1,[[235,200,1],[234,200,1],[163,200,-1],[162,200,-1],[161,200,-1],[160,200,-1],[127,200,-1],[126,200,-1],[125,200,-1],[124,200,-1],[118,200,1],[116,200,1],[98,200,-1],[96,200,-1],[97,200,-1]]],[-1,[[119,204,1],[116,204,1]]],[-1,[[237,190,1],[236,190,1],[233,190,1],[232,190,1],[35,190,-1],[34,190,-1],[33,190,-1],[32,190,-1]]],[1,[[239,193,1],[238,193,1],[235,193,1],[234,193,1],[127,193,-1],[126,193,-1],[125,193,-1],[124,193,-1]]],[-1,[[17,199,1],[17,198,1],[17,197,1],[17,196,-1],[11,214,-1],[10,214,-1],[8,214,-1],[11,209,1],[10,209,1],[8,209,1],[11,199,-1],[9,199,-1],[11,198,-2],[10,198,-1],[9,198,-1],[8,198,-1],[11,197,-1],[9,197,-1],[11,196,1],[9,196,1]]]]
Q2r=Q2.copy()
for j,(w,M) in enumerate(Q2MODES,1):
 N=mat(M,w)
 assert not np.any(Q2@N) and np.array_equal(N@Q2,N) and not np.any(N@N)
 assert not np.any(comm(N,E1)) and not np.any(comm(N,E4))
 for l in L:
  if not l&2:
   U=sumembed([r[1][l-1] for r in cfg],DIMS);V0=sumembed([r[2][l-1] for r in cfg],DIMS)
   assert not np.any(U@N@V0.T),(j,l)
 Q2r+=N
Exp=[E1.copy(),Q2.copy(),E4.copy()]
Final=[E1,Q2r,E4]
assert np.array_equal(Exp[0],Final[0]) and np.array_equal(Exp[2],Final[2])
assert np.any(Final[1]-Exp[1])
print('Same actual q1 and q4 raw matrices entrywise; only integral q2 strict correction',rk(Q2r-Q2),flush=True)
for s in (0,1):
 P=1+s
 R=[I240-X.T for X in Final] if s else Final
 R0=[I240-X.T for X in base] if s else base
 assert np.array_equal(R[0],Exp[0] if not s else I240-Exp[0].T) and np.array_equal(R[2],Exp[2] if not s else I240-Exp[2].T)
 O={l:sumembed([v[P][l-1] for v in cfg],DIMS) for l in L}
 S2,T2,S4,T4=(O[3],O[2],O[5],O[4])
 a2,b2,r2,u2=len(S2),len(T2),rk(S2@R[1]),prim_diag(S2@R[1])
 a4,b4,r4,u4=len(S4),len(T4),rk(S4@R[2]),prim_diag(S4@R[2])
 assert (a2,b2,r2,a4,b4,r4)==((128,168,128,128,128,120) if s else (112,72,72,112,112,104))
 assert u2==[1]*r2 and u4==[1]*r4 and prim_diag(S4@R0[2])==[1]*(102 if s else 86)
 assert prim_diag(S2@R0[1])==[1]*(120 if s else 64)
 print('Final exact native verification',s,checkmat(Final,s), (a2,b2,r2), (a4,b4,r4),flush=True)
S4=list(permutations((1,2,4,8)));shellG=hpack(SEED)
G={key({left(g,F) for F in shellG}) for g in S4};assert len(G)==12
raw=set()
for H0 in G:
 assert not raw.intersection(H0) and len(H0)==24
 raw.update(H0)
 assert sum(old_bad(g) for g in H0)==8
assert len(raw)==288 and {f for f in ALL if old_bad(f)}<=raw
for p in S4:
 P=np.eye(4,dtype=np.int64)[[(1,2,4,8).index(x) for x in p]]
 for F in shellG:
  a,b=lmap(F),lmap(left(p,F))
  for l in L:
   assert not np.any(Pos[a[l]]@P@Ann[b[l]].T)
   assert not np.any(Ann[a[l]]@P@Pos[b[l]].T)
print('Independent exact twelve signed contaminated H orbits / 288 original raw graph charts in each sign; duplicate scalar indices',168,172,'pooled occupied mask weight ≤2lambda, original exact capacity',alpha,flush=True)

# Independent omitted-mode-safe exact Hom audit for the released Q2 companion.
# Everything here is over Q; no claim that the resulting homogeneous basis is
# saturated over Z or at a prime. That is not needed for this rank upper bound.
from collections import defaultdict
from functools import reduce
from math import gcd,lcm
from fractions import Fraction
def plus(M,j,x):
 if not x:return
 y=M.get(j,0)+x
 if y:M[j]=y
 elif j in M:del M[j]
def bi(v):
 return {i:int(x) for i,x in enumerate(v) if x}
def pr(v):
 g=reduce(gcd,v.values())
 if v[max(v)]<0:g=-g
 return {j:a//g for j,a in v.items()}
def addrow(P,u):
 v={j:int(a) for j,a in u.items() if a}
 while v:
  j=max(v)
  if j not in P:
   P[j]=pr(v);return True
  b=P[j];d=gcd(v[j],b[j]);m=b[j]//d;k=v[j]//d
  z={i:(m*a) for i,a in v.items()}
  for i,a in b.items():plus(z,i,-k*a)
  v=z
  if len(v)>1 and m!=1:v=pr(v)
 return False
def kernel(P,n):
 forms=[];free=[];ne=[]
 for j in range(n):
  if j not in P:
   forms.append({len(free):Fraction(1)});ne.append({j:Fraction(1)});free.append(j);continue
  t={};v=P[j]
  for k,c in v.items():
   if k==j:continue
   f=Fraction(-c,v[j])
   for g,a in forms[k].items():plus(t,g,a*f)
  for g,a in t.items():ne[g][j]=a
  forms.append(t)
 exact=[]
 for t in ne:
  a=reduce(lcm,(x.denominator for x in t.values()),1)
  exact.append({k:int(a*x) for k,x in t.items()})
 return exact
def local(A,B):
 # Choose source head annihilator and target head marked basis independently.
 d,src,sa,_=A;e,tgt,ta,_=B
 strict=[np.outer(a,b) for a in sa[3] for b in tgt[3]]
 k=len(strict)
 if not k:return []
 rows={}
 for l in L:
  if l&4:continue
  for u in src[l-1]:
   for w in ta[l-1]:
    addrow(rows,bi([u@N@w for N in strict]))
 return [(sum(c*strict[j] for j,c in v.items())) for v in kernel(rows,k)]
def kind(v):
 d,z,w,_=v
 return (d,tuple(M.tobytes() for M in z),tuple(M.tobytes() for M in w))
ng=[[bi(w) for w in Q.T] for Q in (Final[0],Final[1])]
nr=[[bi(w) for w in Q] for Q in (Final[0],Final[1])]
modes=[];linear={};seen_local={};sig=list(map(kind,cfg))
for a,C0 in enumerate(cfg):
 if not len(C0[2][3]):continue
 for b,C1 in enumerate(cfg):
  if not len(C1[1][3]):continue
  key=(sig[a],sig[b])
  if key not in seen_local:seen_local[key]=local(C0,C1)
  for R in seen_local[key]:
   m=len(modes);M={}
   for i,j in zip(*np.nonzero(R)):
    u=int(OFF[a]+i);v=int(OFF[b]+j);x=int(R[i,j]);M[u*n+v]=x
    for h,(A0,A1) in enumerate(zip(ng,nr)):
     # Separate each commuting equation by head so no cancellation between
     # q1- and improved-q2-constraints is possible.
     for c,y in A0[u].items():
      z=linear.setdefault(h*n*n+c*n+v,{})
      plus(z,m,x*y)
     for c,y in A1[v].items():
      z=linear.setdefault(h*n*n+u*n+c,{})
      plus(z,m,-x*y)
   modes.append(M)
print('Independent raw local strict Hom variables/grouped commutator rows:',len(modes),sum(bool(a) for a in linear.values()),flush=True)
eq={}
for line in linear.values():addrow(eq,line)
null=kernel(eq,len(modes))
assert len(null)+len(eq)==len(modes)
print('Independent complete improved-companion Hom rank and kernel:',len(eq),len(null),flush=True)
# Audit against the raw commutator row set, not just against its echelon pivots.
by_v=defaultdict(list)
for j,u in enumerate(null):
 for k,x in u.items():by_v[k].append((j,x))
for line in linear.values():
 z={}
 for k,x in line.items():
  for j,y in by_v[k]:plus(z,j,x*y)
 assert not z
P5=sumembed([C0[1][4] for C0 in cfg],DIMS)
TX=[];KX=[]
for d,pos,ann,_ in cfg:
 B=pos[3]
 k=next(J for J in it.combinations(range(d),len(B)) if abs(bdet(B[:,J]))==1)
 C=np.zeros((d,len(B)),dtype=np.int64)
 if B.shape[0]:C[list(k),:]=np.array(Matrix(B[:,k].tolist()).inv().tolist(),dtype=np.int64)
 assert np.array_equal(B@C,np.eye(len(B)))
 TX.append(C);KX.append(B)
T4=sumembed(TX,[len(B) for B in KX]);B4=sumembed(KX,DIMS)
AA=P5@Final[2]@T4
assert AA.shape==(112,112) and prim_diag(AA)==[1]*104
assert np.array_equal(AA@B4,P5@Final[2])
P5c=list(map(bi,P5.T));T4r=list(map(bi,T4))
small=[]
for raw in modes:
 C={}
 for k,x in raw.items():
  u,v=divmod(k,n)
  for i,a in P5c[u].items():
   for j,b in T4r[v].items():plus(C,112*i+j,x*a*b)
 small.append(C)
full=[]
for v in null:
 C={}
 for k,x in v.items():
  for q,y in small[k].items():plus(C,q,x*y)
 if C:full.append(C)
Proj={}
for C in full:addrow(Proj,C)
print('Dimension of complete actual projected fourth-head space:',len(Proj),flush=True)
print('Nonzero actual projected fourth-head basis images (not an invariant):',len(full),flush=True)
def unit_normal(A):
 B=np.array(A,dtype=object).copy()
 s,t=B.shape;U=np.eye(s,dtype=object);V=np.eye(t,dtype=object);r=0
 for k in range(min(s,t)):
  inds=np.argwhere(B[k:,k:]!=0)
  if not len(inds):break
  i,j=min(((k+int(a),k+int(b)) for a,b in inds),key=lambda q:abs(B[q]))
  B[[k,i]]=B[[i,k]];U[[k,i]]=U[[i,k]]
  B[:,[k,j]]=B[:,[j,k]];V[:,[k,j]]=V[:,[j,k]]
  while abs(B[k,k])!=1:
   m=B[k,k]
   i=next((x for x in range(k+1,s) if B[x,k]%m),None)
   if i is not None:
    c=B[i,k]//m;B[i]-=c*B[k];U[i]-=c*U[k];B[[i,k]]=B[[k,i]];U[[i,k]]=U[[k,i]];continue
   j=next((x for x in range(k+1,t) if B[k,x]%m),None)
   if j is not None:
    c=B[k,j]//m;B[:,j]-=c*B[:,k];V[:,j]-=c*V[:,k];B[:,[j,k]]=B[:,[k,j]];V[:,[j,k]]=V[:,[k,j]];continue
   c=B[:,k].copy();c[k]=0;c=np.array([v//m for v in c],dtype=object)
   B-=c[:,None]*B[k:k+1,:];U-=c[:,None]*U[k:k+1,:]
   i=next((x for x in range(k+1,s) if any(v%m for v in B[x,k+1:])),None)
   assert i is not None
   B[k]+=B[i];U[k]+=U[i]
  if B[k,k]==-1:B[k]*=-1;U[k]*=-1
  c=B[:,k].copy();c[k]=0;B-=c[:,None]*B[k:k+1,:];U-=c[:,None]*U[k:k+1,:]
  c=B[k,:].copy();c[k]=0;B-=B[:,k:k+1]*c[None,:];V-=V[:,k:k+1]*c[None,:]
  r+=1
 J=np.zeros((s,t),dtype=object)
 for k in range(r):J[k,k]=1
 assert np.array_equal(B,J) and np.array_equal(U@A.astype(object)@V,J)
 return r,U,V
r,Us,Vs=unit_normal(AA);assert r==104
GA=Vs[:,:104]@Us[:104,:]
assert np.array_equal(AA@GA@AA,AA)
rowsW={}
for w in Us[104:]:addrow(rowsW,bi(w))
assert len(rowsW)==8
GArows=[bi(x) for x in GA]
ARows=[bi(x) for x in AA]
def dom_out(u,map_rows):
 z={}
 for i,x in u.items():
  for j,y in map_rows[i].items():plus(z,j,x*y)
 return z
framed=[]
for C in full:
 F=[{} for _ in range(112)]
 for k,a in C.items():
  i,j=divmod(k,112)
  F[i][j]=a
 framed.append(F)
trace=[]
while True:
 Y={}
 for w in rowsW.values():
  for C in framed:addrow(Y,dom_out(w,C))
 retract=[dom_out(y,GArows) for y in Y.values()]
 assert all(dom_out(u,ARows)==v for u,v in zip(retract,Y.values()))
 trace.append((len(rowsW),len(Y)))
 print('Complete exact W/C image ranks',trace[-1],flush=True)
 old=len(rowsW)
 for u in retract:addrow(rowsW,u)
 assert len(rowsW)>=old
 if len(rowsW)==old:break
z={}
for w in rowsW.values():addrow(z,dom_out(w,ARows))
assert trace==[(8,37),(45,37)] and len(z)==37
assert all(not addrow(z.copy(),v) for v in Y.values())
assert 112-len(rowsW)+len(z)==104
print('Sharp fixed improved-q2 / first-head gauge only: q4 ranks at most 104 primal, 120 true dual; attained in checked primitive raw witness.',flush=True)
