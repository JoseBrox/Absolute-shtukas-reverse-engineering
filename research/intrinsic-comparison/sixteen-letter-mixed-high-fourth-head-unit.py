# Exact signed review replay. Python 3, NumPy and SymPy.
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
FRAME={2:(1,8,2,4),3:(8,12,1,2),7:(8,10,12,1)}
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
 S=tuple((a^FRAME[m][H.index(j)]) if u==h else a for u,a in zip(H,FRAME[m]))
 perm=[loc(FRAME[n],next(k for k in range(16) if loc(S,k)==x)) for x in range(16)]
 a=perm[8]&7
 G=np.vstack([q(a)]+[(-1 if dot(a,y) else 1)*I[y] for x in range(1,8)
    for y in [next(y for y in range(1,8) if all(dot(z,x)==dot(perm[z],y) for z in range(8)))]])
 if kind=='o':G=np.kron(G,G)
 IG=np.eye(len(G),dtype=np.int64)
 return (IG-oper(m,h,kind))@G@oper(n,h,kind)

A=np.zeros((8,8),dtype=np.int64)
A[2,5]=A[4,5]=1;A[6,5]=-1
D=transport(7,3,4,2,'o')
B,nB=rank_port('p','o',[(9,1),(60,1),(73,-1),(124,1),(137,1)])
C,nC=rank_port('o','p',[(1,-1),(11,-1),(19,1),(27,-1),(35,1),(38,1),(46,1),(59,1),(67,-1),(70,1),(78,1),(91,-1),(99,1)])
assert (nB,nC)==(176,100)
def checks(m,n,kind,end,h,M,common):
 d1,d2=M.shape;Io=np.eye(d1,dtype=np.int64)
 assert np.array_equal((Io-oper(m,h,kind))@M@oper(n,h,end),M)
 carries=0
 for j in L:
  if not h&j:
   T=cut(m,j,kind)@M@annih(n,j,end).T
   assert Z(T);carries+=T.size
 for j in H:
  if common&j:assert np.array_equal(oper(m,j,kind)@M,M@oper(n,j,end))
 return carries
for kind in ('p','o'):
 for m in FRAME:
  for h in H:
   E=oper(m,h,kind)
   assert np.array_equal(E@E,E) and np.array_equal(cut(m,h,kind)@E,cut(m,h,kind))
   assert Z(E@annih(m,h,kind).T)
   for l in L:
    if not l&h:assert Z(cut(m,l,kind)@E@annih(m,l,kind).T)
   for j in H:assert np.array_equal(E@oper(m,j,kind),oper(m,j,kind)@E)
print('4 actual strict maps counts', [checks(7,3,kind,end,4,M,1 if kind==end=='o' else 3) for kind,end,M in [('p','p',A),('p','o',B),('o','p',C),('o','o',D)]],flush=True)

diff=oper(7,2,'o')@D-D@oper(3,2,'o')
assert np.count_nonzero(diff)==254
Docket=[(7,'p'),(7,'o'),(3,'p'),(3,'o')]
dims=[8,64,8,64]; offs=np.cumsum([0]+dims)
def diag(blocks):
 a=np.zeros((sum(len(B) for B in blocks),sum(B.shape[1] for B in blocks)),dtype=np.int64)
 r=c=0
 for B in blocks:
  s,t=B.shape;a[r:r+s,c:c+t]=B;r+=s;c+=t
 return a
Q=diag([oper(m,4,k) for m,k in Docket])
for u,v,M in [(0,2,A),(0,3,B),(1,2,C),(1,3,D)]:Q[offs[u]:offs[u+1],offs[v]:offs[v+1]]=M
assert np.array_equal(Q@Q,Q)
Src=diag([cut(m,5,k) for m,k in Docket]); Tar=diag([cut(m,4,k) for m,k in Docket])
Tx=diag([ui(cut_frame(m,4,k)[0])[:,cut_frame(m,4,k)[1]] for m,k in Docket])
assert np.array_equal(Tar@Q,Tar) and Z(Q-Q@Tx@Tar)
G=Src@Q@Tx
assert G.shape==(68,68)
d=dt(G);print('full physical det using alternative literal primitive cut basis',d,flush=True)
assert abs(d)==1
ss=smith_normal_form(Matrix(G.tolist()),domain=ZZ)
assert all(abs(ss[j,j])==1 for j in range(68))
def nspace(V,A):
 # Build the specified raw kernel/annihilator bases independently by RREF
 # with reversed variable order, then order free slots increasingly.
 R=Matrix((V@A.T).T[:,::-1].tolist())
 K=np.array([np.array(v,dtype=np.int64).ravel()[::-1] for v in R.nullspace()][::-1])
 for v,x in zip(R.nullspace()[::-1],K):assert all(a==int(a) for a in v)
 return K@V
def exact_pb(A):return greedy2(A)
Kp=nspace(exact_pb(cut_raw(7,5,'p')),oper(7,4,'p').T)
Ko=nspace(exact_pb(cut_raw(7,5,'o')),oper(7,4,'o').T)
Fp=nspace(I,exact_pb(cut_raw(3,5,'p')@oper(3,4,'p')))
Fo=nspace(np.eye(64,dtype=np.int64),exact_pb(cut_raw(3,5,'o')@oper(3,4,'o')))
Fp=exact_pb(Fp@oper(3,4,'p').T);Fo=exact_pb(Fo@oper(3,4,'o').T)
print('Q shapes',Kp.shape,Ko.shape,Fp.shape,Fo.shape)
Aq=Kp@A@Fp.T;Bq=Kp@B@Fo.T;Cq=Ko@C@Fp.T;Dq=Ko@D@Fo.T
print('quotient dims and det Dq',Aq.shape,Dq.shape,dt(Dq),flush=True)
Zq=Aq-Bq@ui(Dq)@Cq
print('actual quotient pure and Schur:',Aq.tolist(),Zq.tolist(),flush=True)
assert abs(dt(Zq))==1
R=-ui(Zq); assert np.array_equal(Aq@R,np.diag([0,-1,0])) and np.array_equal(Zq@R,-np.eye(3,dtype=np.int64))
print('normalized A and Schur:',(Aq@R).tolist(),(Zq@R).tolist(),flush=True)
QP=np.array([[0,0,0,0,0,0,0,0],[0,0,0,-1,0,0,0,0],[0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1],[0,0,0,1,0,-1,0,-1],[0,0,0,-1,0,0,0,0],[0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1]])
QO=transport(3,2,1,2,'o')
checks(3,2,'p','p',1,QP,6);checks(3,2,'o','o',1,QO,6)
for kind,end,M,count in [('p','o',B@QO,10),('o','p',C@QP,48)]:
 out=[]
 for l in L:
  if not l&4:
   T=cut_raw(7,l,kind)@M@ann_raw(2,l,end).T
   for i,j in zip(*np.nonzero(T)):out.append((l,int(i),int(j),int(T[i,j])))
 print('naive K4 residuals:',kind,end,len(out),'first',out[0],flush=True)
 assert len(out)==count and out[0][0]==3 and out[0][3]==-1
