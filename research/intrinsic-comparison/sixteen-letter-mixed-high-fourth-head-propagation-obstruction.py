from itertools import product
from functools import lru_cache
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
I=np.eye(8,dtype=np.int64)
H=(1,2,4,8)
L=range(1,16)
def dot(a,b):return (a&b).bit_count()%2
def q(a):return I[0]-sum((I[y] for y in range(1,8) if dot(a,y)),np.zeros(8,dtype=np.int64))
FRAME={2:(1,8,2,4),3:(8,12,1,2),6:(1,8,12,2),7:(8,10,12,1)}
def loc(a,l):
 r=0
 for h,v in zip(H,a):
  if l&h:r^=v
 return r
def bitframe(m,h):
 a=FRAME[m];return next(k for k in L if all(dot(k,loc(a,l))==bool(h&l) for l in L))
def baseP(m,h):
 k=bitframe(m,h);x=loc(FRAME[m],h);a=k&7
 R=np.zeros((8,8),dtype=np.int64)
 if x>=8:
  if a==0 or k&8:R[0]=q(x&7)
  if a:R[a]=q(x&7)*(1 if k&8 else -1)
 else:
  norm=-1 if k&8 else 1
  if k&8:R[0]=sum((I[y] for y in range(1,8) if dot(y,x)),np.zeros(8,dtype=np.int64))
  for y in range(1,8):R[y]=I[y] if dot(y,x) else -norm*I[y^a]
 return R
def Z(X):return not np.any(X)
def dt(A):return int(Matrix(A.tolist()).det(method='domain-ge'))
def ui(A):
 out=np.rint(np.linalg.inv(A)).astype(np.int64)
 assert np.array_equal(A@out,np.eye(len(A))) and np.array_equal(out@A,np.eye(len(A)))
 return out
def greedy2(rows):
 P={};out=[]
 for r in rows:
  p=sum((int(x)&1)<<i for i,x in enumerate(r))
  while p:
   k=p.bit_length()-1
   if k in P:p^=P[k]
   else:P[k]=p;out.append(r);break
 return np.array(out,dtype=np.int64).reshape((-1,rows.shape[1]))
@lru_cache(None)
def cut_frame(m,l,kind):
 x=loc(FRAME[m],l)
 if x>=8:
  J=np.vstack([q(x&7),I[1:]]); C=[0]
 else:
  J=I;C=[y for y in range(8) if dot(x,y)]
 if kind=='p':return J,C
 return np.kron(J,J),[8*i+j for i in range(8) for j in range(8) if i in C or j in C]
@lru_cache(None)
def cut(m,l,kind):
 U,P=cut_frame(m,l,kind);return U[P]
@lru_cache(None)
def annih(m,l,kind):
 U,P=cut_frame(m,l,kind);return ui(U).T[sorted(set(range(len(U)))-set(P))]
@lru_cache(None)
def ann_raw(m,l,kind):
 x=loc(FRAME[m],l)
 if x<8:N=I[[y for y in range(8) if not dot(x,y)]]
 else:N=np.array([I[y]+dot(x&7,y)*I[0] for y in range(1,8)])
 return N if kind=='p' else np.kron(N,N)
def cut_raw(m,l,kind):
 U=cut(m,l,'p')
 if kind=='p':return U
 return np.array([v for a in U for e in I for v in (np.kron(a,e),np.kron(e,a))])
@lru_cache(None)
def oper(m,h,kind):
 X=baseP(m,h)
 return X if kind=='p' else np.eye(64,dtype=np.int64)-np.kron(I-X,I-X)
@lru_cache(None)
def words(m,kind):
 S={w:[] for w in range(16)}
 if kind=='p':
  for w in S:
   M=I
   for h in H:
    P=oper(m,h,'p');M=M@(P if w&h else I-P)
   S[w]=greedy2(M)
 else:
  A,_=words(m,'p')
  for w,z in product(range(16),repeat=2):
   for a,b in product(A[w],A[z]):S[w|z].append(np.kron(a,b))
 for w in S:S[w]=np.array(S[w],dtype=np.int64).reshape((-1,8 if kind=='p' else 64))
 F=ui(np.vstack(list(S.values()))).T
 B={};i=0
 for w in S:B[w]=F[i:i+len(S[w])];i+=len(S[w])
 return S,B
def rank_port(src,tgt,coeff):
 _,A=words(7,src);B,_=words(3,tgt)
 fj=[]
 for w in (0,1,2,3):
  fj.extend(np.outer(u,v) for u,v in product(np.vstack((A[w],A[w|8])),np.vstack((B[w|4],B[w|12]))))
 M=sum((c*fj[k] for k,c in coeff),np.zeros_like(fj[0]))
 return M,len(fj)
def transport(m,n,h,j,kind):
 S=tuple((a^loc(FRAME[m],j)) if u==h else a for u,a in zip(H,FRAME[m]))
 perm=[loc(FRAME[n],next(k for k in range(16) if loc(S,k)==x)) for x in range(16)]
 a=perm[8]&7
 G=np.vstack([q(a)]+[(-1 if dot(a,y) else 1)*I[y] for x in range(1,8)
    for y in [next(y for y in range(1,8) if all(dot(z,x)==dot(perm[z],y) for z in range(8)))]])
 if kind=='o':G=np.kron(G,G)
 IG=np.eye(len(G),dtype=np.int64)
 return (IG-oper(m,h,kind))@G@oper(n,h,kind)


from math import gcd
from functools import reduce
from itertools import product
from collections import Counter
def bdet3(M):return int(M[0]@np.cross(M[1],M[2]))
def diag(blocks):
 a=np.zeros((sum(len(B) for B in blocks),sum(B.shape[1] for B in blocks)),dtype=np.int64)
 r=c=0
 for B in blocks:
  s,t=B.shape;a[r:r+s,c:c+t]=B;r+=s;c+=t
 return a
def nspace(V,A):
 R=Matrix((V@A.T).T[:,::-1].tolist())
 K=np.array([np.array(v,dtype=np.int64).ravel()[::-1] for v in R.nullspace()][::-1])
 for v,x in zip(R.nullspace()[::-1],K):assert all(a==int(a) for a in v)
 return K@V
DK=[(7,'p'),(7,'o'),(3,'p'),(3,'o')]
SRC=diag([cut(m,5,k) for m,k in DK])
TX=diag([ui(cut_frame(m,4,k)[0])[:,cut_frame(m,4,k)[1]] for m,k in DK])
Q4=diag([oper(m,4,k) for m,k in DK]);offs=np.cumsum([0,8,64,8,64])
def realized(A,B,C,D):
 G=Q4.copy()
 for u,v,M in ((0,2,A),(0,3,B),(1,2,C),(1,3,D)):G[offs[u]:offs[u+1],offs[v]:offs[v+1]]=M
 return SRC@G@TX
K1=nspace(greedy2(cut_raw(7,5,'p')),oper(7,4,'p').T)
K2=nspace(greedy2(cut_raw(7,5,'o')),oper(7,4,'o').T)
T1=greedy2(nspace(I,greedy2(cut_raw(3,5,'p')@oper(3,4,'p')))@oper(3,4,'p').T)
T2=greedy2(nspace(np.eye(64,dtype=np.int64),greedy2(cut_raw(3,5,'o')@oper(3,4,'o')))@oper(3,4,'o').T)
assert (len(K1),len(T1),len(K2),len(T2))==(3,3,33,33)
A=np.zeros((8,8),dtype=np.int64);A[2,5]=A[4,5]=1;A[6,5]=-1
A0=K1@A@T1.T
Fph=np.array([[0,0,0,0,0,0,0,0],[0,0,0,-1,0,0,0,0],[0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1],[0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1],[0,0,0,1,0,-1,0,-1],[0,0,0,-1,0,0,0,0]])
Fpl=np.array([[0,0,0,0,0,0,0,0],[0,0,0,-1,0,0,0,0],[0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1],[0,0,0,1,0,-1,0,-1],[0,0,0,-1,0,0,0,0],[0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1]])
def port(m,n,s,t):
 _,U=words(m,s);V,_=words(n,t)
 Z=[(u,v) for w in (0,1) for u,v in product(np.vstack([U[j] for j in range(16) if j&5==w]),np.vstack([V[j] for j in range(16) if j&5==w|4]))]
 a,b=zip(*Z)
 return np.array(a),np.array(b)
def spec(V,coeff):
 U,Z=V;x=np.zeros(len(U),dtype=np.int64)
 for j,u in coeff:x[j]=u
 return (U.T*x)@Z,x
def raw_rows(a,b,s,t,port):
 U,V=port
 RR=[]
 for l in L:
  if l&4:continue
  X=cut_raw(a,l,s)@U.T;Y=ann_raw(b,l,t)@V.T
  RR.extend((X[:,None,:]*Y[None,:,:]).reshape((-1,len(U))))
 return np.array([r for r in RR if np.any(r)],dtype=np.int64)
def closure(s,t,H,LW,Fh,Fl):
 U,V=H;C,D=LW
 hi=raw_rows(7,3,s,t,H);lw=raw_rows(6,2,s,t,LW)
 rows=[np.pad(hi,((0,0),(0,len(C)))),np.pad(lw,((0,0),(len(U),0)))]
 for l in range(1,16):
  if l&4:continue
  a=cut_raw(7,l,s); b=ann_raw(2,l,t)
  u=-((a@U.T)[:,None,:]*(b@Fl.T@V.T)[None,:,:]);v=((a@Fh@C.T)[:,None,:]*(b@D.T)[None,:,:])
  r=np.concatenate((u,v),axis=2).reshape((-1,len(U)+len(C)))
  rows.append(r[np.any(r,axis=1)])
 return np.vstack(rows)
def packed(v):return sum((int(t)&1)<<i for i,t in enumerate(v))
def mod2rank(R):
 P={}
 for a in R:
  z=packed(a)
  while z:
   k=z.bit_length()-1
   if k in P:z^=P[k]
   else:P[k]=z;break
 return len(P)
def sat_odd_piv(R):
 # Independent direct saturation: each processed residual is an exactly
 # valid integer equation; divide content and choose its own odd pivot.
 piv=[]
 for a in R:
  w={i:int(v) for i,v in enumerate(a) if v}
  for k,y in piv:
   if not w or k not in w:continue
   e=w[k];f=y[k]
   w={i:f*w.get(i,0)-e*y.get(i,0) for i in w.keys()|y.keys()}
   w={i:x for i,x in w.items() if x}
   if w:
    g=reduce(gcd,w.values());w={i:v//g for i,v in w.items()}
  if w:
   g=reduce(gcd,w.values());w={i:v//g for i,v in w.items()}
   k=min(i for i,v in w.items() if v&1)
   piv.append((k,w))
 binp=[(k,sum(1<<j for j,v in el.items() if v&1)) for k,el in piv]
 chosen={k for k,_ in piv};N=[]
 for i in range(R.shape[1]):
  if i in chosen:continue
  x=1<<i
  for k,y in reversed(binp):
   if (x&y).bit_count()&1:x^=1<<k
  assert all(not ((x&y).bit_count()&1) for _,y in binp)
  N.append([(x>>i)&1 for i in range(R.shape[1])])
 return np.array(N,dtype=np.int64),len(piv)
def edgecheck(m,n,h,R):
 assert np.array_equal((np.eye(64,dtype=np.int64)-oper(m,h,'o'))@R@oper(n,h,'o'),R)
 for l in range(1,16):
  if not h&l:assert not np.any(cut(m,l,'o')@R@annih(n,l,'o').T)
def qnatural(A,h,patches):
 G=diag([oper(m,h,'o') for m in A])
 for m,n,F in patches:
  i=A.index(m);j=A.index(n);G[64*i:64*i+64,64*j:64*j+64]+=F
 assert np.array_equal(G@G,G)
 return G
V,W,U,Z0=port(7,3,'p','o'),port(6,2,'p','o'),port(7,3,'o','p'),port(6,2,'o','p')
assert tuple(len(R[0]) for R in (V,W,U,Z0))==(248,180,144,98)
X,cX=spec(V,[(13,1),(112,1),(133,-1),(192,1),(213,1)])
Y,cY=spec(U,[(1,-1),(23,-1),(31,1),(39,-1),(47,1),(50,1),(58,1),(71,1),(79,-1),(82,1),(90,1),(103,-1),(111,1)])
oldX,oldY=rank_port('p','o',[(9,1),(60,1),(73,-1),(124,1),(137,1)])[0],rank_port('o','p',[(1,-1),(11,-1),(19,1),(27,-1),(35,1),(38,1),(46,1),(59,1),(67,-1),(70,1),(78,1),(91,-1),(99,1)])[0]
assert np.array_equal(X,oldX) and np.array_equal(Y,oldY)
D=transport(7,3,4,2,'o')
assert dt(realized(A,X,Y,D))==-1
assert not np.any(raw_rows(7,3,'p','o',V)@cX) and not np.any(raw_rows(7,3,'o','p',U)@cY)
S0=A0-(K1@X@T2.T)@ui(K2@D@T2.T)@(K2@Y@T1.T)
R0=-ui(S0)
assert np.array_equal(A0@R0,np.diag([0,-1,0])) and np.array_equal(S0@R0,-np.eye(3,dtype=np.int64))
print('Independent same-basis control: full literal 68x68 determinant −1',flush=True)
Aref=[7,6,3,2]
for qt in (2,10):
 Dhi=transport(7,3,4,qt,'o');Dlo=transport(6,2,4,qt,'o')
 for m,n,f in [(7,3,Dhi),(6,2,Dlo)]:edgecheck(m,n,4,f)
 G4=qnatural(Aref,4,[(7,3,Dhi),(6,2,Dlo)])
 for m,n,f in [(7,3,Dhi),(6,2,Dlo)]:
  QE=diag([oper(m,4,'o'),oper(n,4,'o')]);QE[:64,64:]+=f
  tt=diag([ui(cut_frame(u,4,'o')[0])[:,cut_frame(u,4,'o')[1]] for u in (m,n)])
  aa=diag([cut(u,5,'o') for u in (m,n)])
  assert abs(dt(aa@QE@tt))==1
for t in (2,10):
 Fh=transport(7,6,1,t,'o');Fl=transport(3,2,1,t,'o')
 for m,n,f in [(7,6,Fh),(3,2,Fl)]:edgecheck(m,n,1,f)
 G1=qnatural(Aref,None,1,[(7,6,Fh),(3,2,Fl)])
 R=closure('p','o',V,W,Fph,Fl);S=closure('o','p',U,Z0,Fh,Fpl)
 F,N=sat_odd_piv(R);G,J=sat_odd_piv(S)
 print(t,'raw rows and binary ranks before saturation',(len(R),len(S)),(mod2rank(R),mod2rank(S)),'2-saturated ranks',(N,J),flush=True)
 assert (len(R),len(S),N,J,len(F),len(G))==(825,1206,397,240,31,2)
 if t==2:
  cr=np.concatenate([cX,np.zeros(len(W[0]),dtype=np.int64)]);cs=np.concatenate([cY,np.zeros(len(Z0[0]),dtype=np.int64)])
  assert np.count_nonzero(R@cr)==10 and np.count_nonzero(S@cs)==48
 for dtail in (2,10):
  D0=transport(7,3,4,dtail,'o');Dl=transport(6,2,4,dtail,'o')
  G4=qnatural(Aref,None,4,[(7,3,D0),(6,2,Dl)])
  assert np.array_equal(G1@G4,G4@G1)
  Di=ui(K2@D0@T2.T)
  Xb=[K1@((V[0].T*x[:len(V[0])])@V[1])@T2.T@Di%2 for x in F]
  Yb=[K2@((U[0].T*x[:len(U[0])])@U[1])@T1.T%2 for x in G]
  opts=[Yb[0],Yb[1],(Yb[0]+Yb[1])%2]
  sizes=[]
  for y in opts:
   space={0}
   for x in Xb:
    z=packed((x@y%2).ravel());space|={k^z for k in space}
   sizes.append(len(space))
   for w in space:
    A1=A0+np.array([(w>>i)&1 for i in range(9)],dtype=np.int64).reshape((3,3))
    assert bdet3(A1)%2==0
  assert sorted(sizes)==[1,2,2]
  print('gauge pair',t,dtail,'all three return Schur span sizes',sizes,'none unit',flush=True)
