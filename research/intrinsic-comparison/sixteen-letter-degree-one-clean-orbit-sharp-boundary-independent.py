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
@__import__('functools').lru_cache(None)
def fish(F):
 W=lmap(F);R=rets(W)
 def r(l):
  A=Pos[W[l]]
  if R[2].trace()==4:
   assert np.array_equal(A@R[2],A)
   d=len(A)
  else:
   d=int(np.any(A@R[2]))
  return np.array([d,len(A)-d],dtype=np.int64)
 return r(5)-r(4)
owner={};packet_data={};nb=Counter();bad4=[]
for F in ALL:
 if F in owner:continue
 T=lmap(F);W=[tuple(T[l] for l in h) for h in HH]
 assert len(set(W))==24 and not set(W)&owner.keys()
 owner.update(dict.fromkeys(W,F))
 four=[];seen=set()
 for a in W:
  if a in seen:continue
  p=four_frames(a)
  assert len(set(p))==4 and set(p)<=set(W)
  seen.update(p);four.append(a)
 assert len(seen)==24 and len(four)==6
 b=[F0 for F0 in four if old_bad(F0)]
 nb[len(b)]+=1;bad4.extend(b)
 packet_data[F]=(four,len(b))
 assert not np.any(sum((fish(w) for w in W),np.zeros(2,dtype=np.int64)))
assert nb=={0:828,2:12} and len(owner)==20160 and len(packet_data)==840 and len(bad4)==24
for a in bad4:
 assert np.array_equal(sum((fish(w) for w in four_frames(a)),np.zeros(2,dtype=np.int64)),np.array([1,2]))
SY=[lmap(p) for p in it.permutations((1,2,4,8))]
assert all(T[15]==15 for T in SY)
unseen=set(packet_data);aliases={}
while unseen:
 F=min(unseen)
 Z={owner[tuple(T[x] for x in F)] for T in SY}
 assert Z<=unseen and all(packet_data[x][1]==packet_data[F][1] for x in Z)
 unseen-=Z;aliases[F]=Z
assert len(aliases)==55 and sum(packet_data[F][1]==0 for F in aliases)==54
def unitdet(M):
 A=np.asarray(M,dtype=np.int64).copy();det=1
 assert A.shape[0]==A.shape[1]
 for k in range(len(A)):
  P=np.argwhere(np.abs(A[k:,k:])==1)
  if not len(P):return bdet(M)
  u,v=k+int(P[0,0]),k+int(P[0,1])
  if u!=k:A[[u,k]]=A[[k,u]];det=-det
  if v!=k:A[:,[v,k]]=A[:,[k,v]];det=-det
  p=int(A[k,k]);det*=p
  if k+1<len(A):A[k+1:,k:]-=(p*A[k+1:,k:k+1])*A[k:k+1,k:]
  assert np.max(np.abs(A),initial=0)<2**25
 return det
def cleancoords(mats):
 off=0;cols=[];invblocks=[]
 for A in mats:
  ix=next(I for I in it.combinations(range(4),len(A)) if abs(bdet(A[:,I]))==1)
  cols.extend(off+j for j in ix);off+=4
  if len(A):
   B=A[:,ix];U=np.rint(np.linalg.inv(B)).astype(np.int64)
   assert np.array_equal(U@B,np.eye(len(A))) and np.array_equal(B@U,np.eye(len(A)))
   invblocks.append(U)
 return cols,dblock(invblocks)

NEG=[{"rep":[1,2,12,4],"n":28,"raw":24,"sourceMax":16,"targetMax":24,"U":76,"c":[[16,-1],[54,-1],[73,-1],[20,1]]},{"rep":[1,2,12,5],"n":28,"raw":24,"sourceMax":26,"targetMax":28,"U":97,"c":[[47,-1],[88,1],[96,1],[84,-1],[14,-1],[9,1],[26,-1],[83,1],[89,1],[1,1],[6,1],[93,1]]},{"rep":[1,2,12,6],"n":28,"raw":24,"sourceMax":16,"targetMax":24,"U":76,"c":[[16,1],[54,1],[48,1],[20,1]]},{"rep":[1,2,12,7],"n":28,"raw":24,"sourceMax":26,"targetMax":28,"U":97,"c":[[17,1],[62,1],[93,1],[96,-1],[78,1],[23,1],[0,-1],[26,-1],[63,-1]]},{"rep":[1,3,12,5],"n":28,"raw":24,"sourceMax":24,"targetMax":28,"U":102,"c":[[93,1],[98,1],[60,-1],[27,-1],[100,1],[42,-1],[6,-1],[55,1],[29,1]]},{"rep":[1,6,8,2],"n":28,"raw":12,"sourceMax":26,"targetMax":28,"U":92,"c":[[28,1],[82,1],[0,1],[49,-1],[43,-1],[55,1],[9,1]]},{"rep":[1,6,8,3],"n":28,"raw":24,"sourceMax":27,"targetMax":28,"U":101,"c":[[79,1],[86,1],[0,1],[27,-1],[49,-1],[100,-1],[56,-1],[8,-1],[26,1]]},{"rep":[1,6,8,11],"n":28,"raw":12,"sourceMax":20,"targetMax":28,"U":88,"c":[[60,-1],[22,-1],[29,-1],[78,1],[84,-1]]}]
NEW=[{"rep":[1,2,4,9],"n4":[[50,6,1],[54,17,-1],[54,18,1],[56,68,-1],[59,68,-1],[60,80,-1],[60,81,1],[63,80,-1],[63,81,1]],"raw":24,"c":[[1,1],[45,1],[12,1],[34,-1]]}]

from fractions import Fraction
from functools import reduce,lru_cache
from math import gcd,lcm
def exact_kernel(A,n):
 P={}
 for a in A:
  w={j:int(u) for j,u in enumerate(a) if u}
  while w:
   j=min(w)
   if j not in P:
    ds=reduce(gcd,w.values())*(1 if w[j]>0 else -1)
    P[j]={i:u//ds for i,u in w.items()}
    break
   B=P[j];d=gcd(w[j],B[j]);x=w[j]//d;y=B[j]//d
   w={i:y*w.get(i,0)-x*B.get(i,0) for i in w.keys()|B.keys()}
   w={i:v for i,v in w.items() if v}
   if w:
    ds=reduce(gcd,w.values())
    if ds>1:w={i:u//ds for i,u in w.items()}
 out=[];F=sorted(P.items(),reverse=True)
 for i in range(n):
  if i in P:continue
  v=[Fraction(0)]*n;v[i]=Fraction(1)
  for j,W in F:
   v[j]=-sum((a*v[k] for k,a in W.items() if k!=j),Fraction(0))/W[j]
  d=reduce(lcm,(x.denominator for x in v))
  z=[int(x*d) for x in v]
  assert max(map(abs,z),default=0)<2**25
  out.append(z)
 return len(P),np.array(out,dtype=np.int64).reshape((len(out),n))
@lru_cache(None)
def modes_raw(g,t):
 A=rets(g);B=rets(t);E=np.eye(4,dtype=np.int64)
 rows=[np.kron(A[4],E),np.kron(E,(E-B[4]).T),np.kron(A[2],E)-np.kron(E,B[2].T)]
 for l in L:
  if l&4:continue
  U,V=Pos[g[l]],Ann[t[l]]
  X=(U[:,None,:,None]*V[None,:,None,:]).reshape((-1,16))
  rows.append(X)
 B=np.vstack(rows)
 r,N=exact_kernel(B,16)
 assert not np.any(B@N.T) and r+len(N)==16
 return N.reshape((-1,4,4))
def box(f):
 Q,W,R=q1_clean(f)
 P5=sumembed([Pos[g[5]] for g in W],[4]*4)
 X4=sumembed([Pos[g[4]] for g in W],[4]*4)
 co=cleancoords([Pos[g[4]] for g in W]);Y=Q.shape[1]
 B=np.zeros((Y,len(X4)),dtype=np.int64);B[co[0]]=co[1]
 return Q,W,R,P5,X4,B
def pair(A,B):
 Q,W,_,P5,_,_=A;R,Z,_,_,X4,TT=B
 U=[]
 for i,g in enumerate(W):
  for j,t in enumerate(Z):
   for v in modes_raw(g,t):
    E0=np.zeros((16,16),dtype=np.int64);E0[4*i:4*i+4,4*j:4*j+4]=v
    U.append(E0)
 if not U:return []
 R0=np.array([(Q@v-v@R).ravel() for v in U],dtype=np.int64).T
 _,M=exact_kernel(R0,len(U))
 assert not np.any(R0@M.T)
 out=[]
 for c in M:
  f=sum((a*x for a,x in zip(c,U)),np.zeros_like(U[0]))
  t=P5@f@TT
  assert np.array_equal(t@X4,P5@f)
  if np.any(t):out.append((f,t))
 return out
def compare_full(M,W,RR):
 # Return actual full P5 -> X4, not a projected subchart block.
 P=diag_slots([Pos[g[5]] for g in W]);Y=diag_slots([Pos[g[4]] for g in W])
 col,U=cleancoords([Pos[g[4]] for g in W]);N=P@M;C=N[:,col]@U
 assert np.array_equal(C@Y,N)
 return C
def diag_slots(x):return sumembed(x,[4]*len(x))
def primitive_rank(X):
 A=np.asarray(X,dtype=np.int64).copy();m,n=A.shape;k=0
 for i in range(min(m,n)):
  B=np.argwhere(np.abs(A[i:,i:])==1)
  if not len(B):
   assert not np.any(A[i:,i:]);break
  j,t=(i+int(j) for j in B[0]);A[[i,j]]=A[[j,i]];A[:,[i,t]]=A[:,[t,i]]
  p=A[i,i];A[i+1:,i:]-=p*A[i+1:,i:i+1]*A[i:i+1,i:];k+=1
 return k
def verify_whole(F,Q1,Q2,Q4,W,q4rank):
 out=[0,0];dets=0
 for sg in (0,1):
  R=[IDENT-Q.T if sg else Q for Q in (Q1,Q2,Q4)]
  P={l:[(Ann if sg else Pos)[g[l]] for g in W] for l in L}
  M={l:diag_slots(U) for l,U in P.items()}
  A={l:diag_slots([(Pos if sg else Ann)[g[l]] for g in W]) for l in L}
  for j,(h,Q) in enumerate(zip((1,2,4),R)):
   assert np.array_equal(Q@Q,Q)
   for J in R[:j]:assert np.array_equal(Q@J,J@Q)
   assert not np.any(Q@A[h].T) and np.array_equal(M[h]@Q,M[h])
   for l in L:
    if l&h:continue
    assert not np.any(M[l]@Q@A[l].T);out[sg]+=len(M[l])*len(A[l])
   for l in (3,5,7) if j==0 else [5] if j==2 else []:
    Y=cleancoords(P[h]);B=M[l]@Q;C=B[:,Y[0]]@Y[1]
    assert np.array_equal(C@M[h],B) and C.shape==(len(M[h]),len(M[h]))
    if h==4 and q4rank is not None:
     assert primitive_rank(C)==q4rank+(40 if sg else 0)
    else:
     assert abs(unitdet(C))==1;dets+=1
 return out,dets
stats=[0,0];detct=0
for raw in NEG:
 f=tuple(raw['rep']);As,n=packet_data[f]
 assert not n and len(aliases[f])==raw['raw']
 D=[box(g) for g in As]
 W=[g for q,w,r,p,x,tt in D for g in w]
 RR=[v for q,w,r,p,x,tt in D for v in r]
 Q1=dblock([u[0] for u in D]);Q2=dblock([T[2] for T in RR]);E4=dblock([T[4] for T in RR])
 B0=compare_full(E4,W,RR)
 S=np.cumsum([0]+[len(u[3]) for u in D]);T=np.cumsum([0]+[len(u[4]) for u in D])
 assert S[-1]==T[-1]==28
 modes=[];MMs=[]
 for i,A in enumerate(D):
  for j,B in enumerate(D):
   for N,M in pair(A,B):
    X=np.zeros_like(B0);X[S[i]:S[i+1],T[j]:T[j+1]]=M
    Q=np.zeros_like(Q1);Q[16*i:16*(i+1),16*j:16*(j+1)]=N
    modes.append(X);MMs.append(Q)
 assert len(modes)==raw['U']
 sr,ker=exact_kernel(np.vstack([X.T for X in [B0]+modes]),28)
 tr,_=exact_kernel(np.vstack([B0]+modes),28)
 assert (sr,tr)==(raw['sourceMax'],raw['targetMax'])
 assert len(ker)==28-sr and all(not np.any(ker@X) for X in [B0]+modes)
 Q4=E4+sum((c*MMs[j] for j,c in raw['c']),np.zeros_like(E4))
 assert primitive_rank(compare_full(Q4,W,RR))==sr
 b,dt=verify_whole(f,Q1,Q2,Q4,W,sr)
 stats=[a+c for a,c in zip(stats,b)];detct+=dt
 print('frozen real q1',f,'rank bound and primitive full witness',sr,'target span',tr,'common kernel',len(ker),'raw aliases',raw['raw'],flush=True)
for P in NEW:
 f=tuple(P['rep']);As,nbad=packet_data[f];assert not nbad and len(aliases[f])==24
 DATA_POS=set([tuple(x['rep']) for x in [{"rep":[1,2,4,8]},{"rep":[1,2,4,10]},{"rep":[1,2,4,11]},{"rep":[1,2,4,13]},{"rep":[1,2,4,15]},{"rep":[1,3,4,8]},{"rep":[1,3,4,9]},{"rep":[1,3,4,11]},{"rep":[1,3,4,12]},{"rep":[1,3,4,13]},{"rep":[1,3,4,15]},{"rep":[1,3,12,4]},{"rep":[1,3,12,7]},{"rep":[1,6,10,2]},{"rep":[1,6,10,3]},{"rep":[1,6,10,8]},{"rep":[1,6,10,9]},{"rep":[1,6,10,14]},{"rep":[1,6,10,15]},{"rep":[1,7,2,8]},{"rep":[1,7,2,9]},{"rep":[1,7,2,11]},{"rep":[1,7,2,15]},{"rep":[1,7,8,2]},{"rep":[1,7,10,3]},{"rep":[1,7,10,8]},{"rep":[1,7,10,9]},{"rep":[1,7,10,14]},{"rep":[1,7,10,15]},{"rep":[1,15,2,4]},{"rep":[1,15,2,5]},{"rep":[1,15,2,7]},{"rep":[3,4,9,1]},{"rep":[3,4,9,5]},{"rep":[3,4,9,11]},{"rep":[3,4,9,15]},{"rep":[3,5,9,1]},{"rep":[3,5,9,2]},{"rep":[3,5,9,7]},{"rep":[3,15,5,1]},{"rep":[3,15,5,7]}]])
 assert not DATA_POS.intersection(aliases[f])
 forged=[q1_clean(A) for A in As]
 W=[g for Q,v,R in forged for g in v];RR=[u for Q,v,R in forged for u in R]
 Q1=dblock([Q for Q,v,R in forged]);Q2=dblock([u[2] for u in RR]);Q4=dblock([u[4] for u in RR])
 for i,j,x in P['n4']:Q4[i,j]+=x
 b,dt=verify_whole(f,Q1,Q2,Q4,W,None);assert dt==8
 stats=[a+c for a,c in zip(stats,b)];detct+=dt
 print('disjoint real clean positive representative',f,'24 raw aliases, all eight exact whole units including q4 rank20 and dual76',flush=True)
assert stats==[296896,296896] and detct==56
