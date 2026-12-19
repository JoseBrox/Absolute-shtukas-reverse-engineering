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

from fractions import Fraction
from functools import reduce
from math import gcd,lcm
from itertools import product
p7=oper(7,1,'o');p6=oper(6,1,'o');q7=oper(7,4,'o');q6=oper(6,4,'o')
I64=np.eye(64,dtype=np.int64)
Fs=[transport(7,6,1,t,'o') for t in (2,4,10,12)]
def carry(kind,m,n,h,M,raw=False):
 P=cut_raw if raw else cut
 A=ann_raw if raw else annih
 counts=0
 for l in L:
  if l&h:continue
  U=P(m,l,kind);V=A(n,l,kind)
  assert not np.any(U@M@V.T),(m,n,h,l)
  counts+=len(U)*len(V)
 return counts
def strict(m,n,h,V):
 assert np.array_equal((I64-oper(m,h,'o'))@V@oper(n,h,'o'),V)
for A in Fs:strict(7,6,1,A);carry('o',7,6,1,A,True)
raw=np.column_stack([F.ravel() for F in Fs])
idx=(595,603,661,668);minor=raw[list(idx)]
assert abs(dt(minor))==2 and not np.any(raw.sum(1)%2)
assert minor.tolist()==[[-1,-1,0,0],[-1,-1,1,1],[-1,1,0,0],[0,1,0,-1]]
def binrank(A):
 p={}
 for a in A:
  x=sum((int(t)&1)<<i for i,t in enumerate(a))
  while x:
   k=x.bit_length()-1
   if k in p:x^=p[k]
   else:p[k]=x;break
 return len(p)
assert binrank(raw)==3
def hi(F):
 M=diag([p7,p6]);M[:64,64:]=F;return M
TX=diag([ui(cut_frame(m,1,'o')[0])[:,cut_frame(m,1,'o')[1]] for m in (7,6)])
def physical(F,l):
 S=diag([cut(m,l,'o') for m in (7,6)])
 X=diag([cut(m,1,'o') for m in (7,6)])
 M=hi(F);assert np.array_equal(S@M@TX@X,S@M)
 G=S@M@TX;assert G.shape==(63,63);return G
def Fnull(V,A):return nspace(V,A)
Had=np.array([[1,1,1,1],[1,-1,-1,1],[1,-1,1,-1],[1,1,-1,-1]],dtype=np.int64)
assert np.array_equal(Had@Had.T,4*np.eye(4,dtype=np.int64))
sign_gauges=[Had.T@np.array(e,dtype=np.int64) for e in product((1,-1),repeat=4)]
assert sum(int(np.count_nonzero(c)==1 and np.max(np.abs(c))==4) for c in sign_gauges)==8
assert sum(int(np.all(np.abs(c)==2) and np.prod(c)<0) for c in sign_gauges)==8
for l in (3,5):
 K=Fnull(greedy2(cut_raw(7,l,'o')),p7.T)
 T=greedy2(Fnull(I64,greedy2(cut_raw(6,l,'o')@p6))@p6.T)
 D=[K@F@T.T for F in Fs]
 assert len(K)==len(T)==33 and all(X.shape==(33,33) for X in D)
 E=ui(D[0]);Q=[D[i]@E for i in (1,2,3)];I33=np.eye(33,dtype=np.int64)
 assert all(np.array_equal(M@M,I33) for M in Q)
 assert all(np.array_equal(A@B,B@A) for A,B in product(Q,repeat=2))
 traces=[]
 for mask in range(8):
  A=I33
  for i,C in enumerate(Q):
   if mask>>i&1:A=A@C
  traces.append(int(np.trace(A)))
 assert traces==[33,-7,-7,-7,-7,-7,-7,33]
 for eps in product((1,-1),repeat=4):
  g=np.array(eps,dtype=np.int64);c=Had.T@g
  Ftot=sum(int(di)*F for di,F in zip(c,Fs))
  assert not np.any(Ftot%4)
  assert abs(dt(physical(Ftot//4,l)))==1
 print('P'+str(l),'primitive ordinary-tail full determinant',dt(physical(Fs[0],l)),'joint traces',traces,flush=True)
def vocab(a,b):
 _,Cs=words(a,'o');Ds,_=words(b,'o')
 Z=[(u,v) for w in (0,1) for u,v in product(np.vstack([Cs[j] for j in range(16) if j&5==w]),np.vstack([Ds[j] for j in range(16) if j&5==w|4]))]
 x,y=zip(*Z);return np.array(x),np.array(y)
def constraints(a,b,V):
 U,Z=V;rows=[]
 for l in L:
  if l&4:continue
  X=cut_raw(a,l,'o')@U.T;Y=ann_raw(b,l,'o')@Z.T
  R=(X[:,None,:]*Y[None,:,:]).reshape((-1,len(U)))
  rows.extend(tuple(map(int,r)) for r in R if np.any(r))
 return list(dict.fromkeys(rows))
def raw_null(R,d):
 # Fraction-free independent descending elimination in the raw integral coordinates.
 P={}
 for a in R:
  z={j:c for j,c in enumerate(a) if c}
  while z:
   j=max(z)
   if j not in P:
    g=reduce(gcd,z.values())*(1 if z[j]>0 else -1)
    P[j]={k:v//g for k,v in z.items()}
    break
   B=P[j];d0=gcd(B[j],z[j]);m=B[j]//d0;n=z[j]//d0
   z={k:m*z.get(k,0)-n*B.get(k,0) for k in z.keys()|B.keys()}
   z={k:v for k,v in z.items() if v}
   if z:
    g=reduce(gcd,z.values())
    if g>1:z={k:v//g for k,v in z.items()}
 K=[]
 for j in range(d):
  if j in P:continue
  x=[Fraction(0)]*d;x[j]=Fraction(1)
  for t,v in sorted(P.items()):
   x[t]=-sum((x[k]*a for k,a in v.items() if k!=t),Fraction(0))/v[t]
  g=reduce(lcm,(a.denominator for a in x))
  K.append([int(a*g) for a in x])
 Z=np.array(K,dtype=np.int64)
 assert not np.any(np.array(R,dtype=np.int64)@Z.T)
 return len(P),Z
A=vocab(7,7);B=vocab(6,6);C=vocab(7,6)
assert (len(A[0]),len(B[0]),len(C[0]))==(494,383,356)
n7,V7=raw_null(constraints(7,7,A),len(A[0]))
n6,V6=raw_null(constraints(6,6,B),len(B[0]))
assert (n7,n6,len(V7),len(V6))==(484,375,10,8)
def op(D,c):return (D[0].T*c)@D[1]
patches=[op(A,V7[i]) for i in (0,9)]+[op(B,V6[i]) for i in (3,7)]
for m,V in zip((7,7,6,6),patches):
 strict(m,m,4,V);carry('o',m,m,4,V,True)
 assert np.array_equal(oper(m,1,'o')@V,V@oper(m,1,'o'))
N7=-(patches[0]+patches[1]);N6=-(patches[2]+patches[3])
M7=q7+N7;M6=q6+N6
assert [int(np.count_nonzero(np.any(cut_raw(m,5,'o')@N,axis=1))) for m,N in ((7,N7),(6,N6))]==[32,10]

from fractions import Fraction
from itertools import combinations
# Independent five-vertex graph cut bases and all literal natural operators.
gframe=(3,5,12,11);vertices=(0,1,2,4,8);I4=np.eye(4,dtype=np.int64)
Gvec=dict(zip(vertices,np.vstack((np.zeros((1,4),dtype=np.int64),I4))))
Groot={a^b:(a,b,Gvec[b]-Gvec[a]) for a,b in combinations(vertices,2)}
g=tuple(loc(gframe,l) for l in range(16))
def gframecut(l,s):
 x=g[l];D=I4.copy()
 if x not in Groot:return D,list(range(4)) if (x==15)^bool(s) else []
 r=Groot[x][2];j=np.flatnonzero(r)[0]
 D=np.vstack((r,I4[[i for i in range(4) if i!=j]]))
 if s:return ui(D).T,[1,2,3]
 return D,[0]
def gp(h,s):
 x=g[h]
 if x not in Groot:E0=I4*(x==15)
 else:
  r=Groot[x][2];p=np.array([bool(g.index(v)&h) for v in vertices[1:]],dtype=np.int64);k=int(p@r)
  assert abs(k)==1
  E0=np.outer(p,r)*k
 return I4-E0.T if s else E0
WG=np.array([[1,-1,0,0],[1,0,-1,0],[0,0,1,-1],[-1,1,0,1]],dtype=np.int64)
UG=ui(WG).T
CG1=np.array([[0,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,-1,1]])
CG4=np.array([[0,1,0,-1],[-1,0,0,0],[0,0,0,0],[0,0,0,1]])
NG1=UG.T@CG1@UG;NG4=UG.T@CG4@UG
assert NG1.tolist()==[[0,0,1,1],[0,0,1,1],[-1,-1,0,1],[0,0,0,1]]
assert NG4.tolist()==[[0,1,-1,-1],[0,1,0,0],[1,1,0,0],[1,1,0,0]]
def graph_words(s):
 A={}
 for w in range(16):
  M=I4
  for h in H:
   E0=gp(h,0);M=M@(E0 if w&h else I4-E0)
  A[w]=greedy2(M)
 W=np.vstack(list(A.values()));T=ui(W).T
 B={};i=0
 for w in A:B[w]=T[i:i+len(A[w])];i+=len(A[w])
 return ({w:B[w^15] for w in range(16)},{w:A[w^15] for w in range(16)}) if s else (A,B)
IDS=('p','d',7,6,3,2);DS=(4,4,64,64,64,64)
OFF=np.cumsum([0]+list(DS))
def fcut(slot,l):
 if slot=='p':return gframecut(l,0)
 if slot=='d':return gframecut(l,1)
 return cut_frame(slot,l,'o')
def amark(slot,l):
 if isinstance(slot,int):return cut_raw(slot,l,'o')
 A,b=fcut(slot,l);return A[b]
def aann(slot,l):
 if isinstance(slot,int):return ann_raw(slot,l,'o')
 A,b=fcut(slot,l);return ui(A).T[sorted(set(range(len(A)))-set(b))]
def wc(slot):return words(slot,'o') if isinstance(slot,int) else graph_words(slot=='d')
def mixed_port(a,b):
 _,Cs=wc(a);Ds,_=wc(b)
 M=[(u,v) for w in (0,1) for u,v in product(np.vstack([Cs[j] for j in range(16) if j&5==w]),np.vstack([Ds[j] for j in range(16) if j&5==w|4]))]
 x,y=zip(*M);return np.array(x),np.array(y)
def sparse_map(a,b,coeff):
 U,V=mixed_port(a,b)
 z=np.zeros(len(U),dtype=np.int64)
 for j,u in coeff:z[j]=u
 return (U.T*z)@V,len(U)
def concat(a,b,c,d,co):
 n=len(mixed_port(a,b)[0])
 M,j=sparse_map(a,b,[(i,v) for i,v in co if i<n])
 N,k=sparse_map(c,d,[(i-n,v) for i,v in co if i>=n])
 return (M,N),(j,k)
cin=[(8,1),(9,-1),(46,1),(82,-1),(102,-2),(111,-2),(114,-2),(120,1),(135,-2),(139,-1),(147,1)]
co=[(18,1),(41,1),(51,-1),(57,-1),(71,2),(73,2),(75,2),(77,2),(97,-1),(101,-1),(123,-1),(125,-1),(133,-1),(141,1)]
(V1,V2),wi=concat('p',3,'p',2,cin)
(W1,W2),wo=concat(7,'d',6,'d',co)
assert wi==(88,60) and wo==(62,89)
F=(-Fs[0]+Fs[1]+Fs[2]+Fs[3])
assert not np.any(F%2);F//=2
FL=transport(3,2,1,2,'o')
assert np.array_equal(F@M6,M7@F)
q1=diag([gp(1,0),gp(1,1),p7,p6,oper(3,1,'o'),oper(2,1,'o')])
qbase=diag([gp(4,0),gp(4,1),M7,M6,oper(3,4,'o'),oper(2,4,'o')])
def install(Q,a,b,X):
 i,j=IDS.index(a),IDS.index(b)
 Q[OFF[i]:OFF[i+1],OFF[j]:OFF[j+1]]=X
install(q1,'p','d',NG1);install(q1,7,6,F);install(q1,3,2,FL)
install(qbase,'p','d',NG4)
q4=qbase.copy()
install(q4,'p',3,V1);install(q4,'p',2,V2-V1@FL)
install(q4,7,'d',W1+F@W2);install(q4,6,'d',W2)
assert (q1.shape,q4.shape)==((264,264),(264,264))
assert np.array_equal(qbase@qbase,qbase) and np.array_equal(qbase@q1,q1@qbase)
assert np.array_equal(q4@q1,q1@q4)
def physical_check(Q,h):
 assert np.array_equal(Q@Q,Q)
 X=diag([amark(m,h) for m in IDS]);A=diag([aann(m,h) for m in IDS])
 assert np.array_equal(X@Q,X) and not np.any(Q@A.T)
 c=im=allc=0
 for i,a in enumerate(IDS):
  for j,b in enumerate(IDS):
   Y=Q[OFF[i]:OFF[i+1],OFF[j]:OFF[j+1]]
   nz=bool(np.any(Y))
   if nz:im+=len(Y)*len(aann(b,h))
   for l in L:
    if l&h:continue
    U=amark(a,l);V=aann(b,l);assert not np.any(U@Y@V.T),(a,b,h,l)
    allc+=len(U)*len(V)
    if nz:c+=len(U)*len(V)
 return (c,im,allc)
cc1=physical_check(q1,1);cc4=physical_check(q4,4)
assert cc1[:2]==(37276,10388) and cc4[:2]==(25425,8596)
print('whole actual raw carries/head/all-pair raw carry checks:',cc1,cc4,flush=True)
def score(Q,h,l):
 B=[fcut(m,l) for m in IDS];T=[fcut(m,h) for m in IDS]
 S=diag([D[J] for D,J in B]);H0=diag([D[J] for D,J in T])
 Xt=diag([ui(D)[:,J] for D,J in T])
 C=S@Q@Xt
 assert np.array_equal(C@H0,S@Q)
 return C
def unit_form(x):
 # Integral row and column elementary operations complete in unit pivots.
 Y=np.asarray(x,dtype=object).copy()
 m,n=Y.shape;U=np.eye(m,dtype=object);V=np.eye(n,dtype=object);k=0
 for j in range(min(m,n)):
  B=Y[j:,j:];pos=np.argwhere(np.abs(B)==1)
  if not len(pos):
   assert not np.any(B),'nonzero unfactored residual'
   break
  a,b=(j+int(i) for i in pos[0])
  Y[[j,a]]=Y[[a,j]];U[[j,a]]=U[[a,j]]
  Y[:,[j,b]]=Y[:,[b,j]];V[:,[j,b]]=V[:,[b,j]]
  if Y[j,j]==-1:Y[j]*=-1;U[j]*=-1
  op=np.array(Y[:,j],dtype=object);op[j]=0
  Y-=op[:,None]*Y[j:j+1]
  U-=op[:,None]*U[j:j+1]
  op=np.array(Y[j,:],dtype=object);op[j]=0
  Y-=Y[:,j:j+1]*op[None,:]
  V-=V[:,j:j+1]*op[None,:]
  k+=1
 assert np.array_equal(U@x.astype(object)@V,Y)
 return k,U,V
Y1,Y2,C0,Y4=[score(Q,h,l) for Q,h,l in ((q1,1,3),(q1,1,5),(qbase,4,5),(q4,4,5))]
assert all(M.shape==(130,130) for M in (Y1,Y2,C0,Y4))
r=[unit_form(Z)[0] for Z in (Y1,Y2,C0,Y4)]
assert r==[130,130,97,100]
print('true whole same-carrier ranks, all nonzero Smith factors unit:',r,flush=True)
D=Y4[:4,:4];A0=Y4[:4,4:];B0=Y4[4:,:4];C=Y4[4:,4:]
assert np.array_equal(C,C0[4:,4:]) and np.array_equal(D,C0[:4,:4])
assert abs(dt(D))==1 and not np.any(B0[:,0]);DD=ui(D)
# The last 3 graph coordinates are the actual annihilator head debt, and
# the primal coordinates of D are the old r4 projection.
Sc=greedy2(np.eye(4,dtype=np.int64)-gp(4,0))
S=(I4@DD)[1:]
assert len(Sc)==3 and not np.any(S@gp(4,0))
c,U,V=unit_form(C);assert c==93
Tc=V[:,93:];K=U[93:,:]
As=S@A0
Bker=K@B0[:,1:]
Ai=As@Tc
assert unit_form(Ai)[0]==3
assert unit_form(Bker)[0]==3
assert unit_form(np.vstack((C,As)))[0]==96 and unit_form(np.hstack((C,B0[:,1:])))[0]==96
assert unit_form(C-B0@DD@A0)[0]==96
print('Schur conditions in true primal graph surplus, OR kernel and cokernel: ranks',len(S),unit_form(Ai)[0],unit_form(Bker)[0],flush=True)

# Exact raw exceptional membership and gross inventory of the USED graph frame.
Wq=[tuple(g[1^t] if j==0 else gframe[j] for j in range(4)) for t in (0,2,4,6)]
assert [x[0] for x in Wq]==[3,6,15,10]
phis={h:{v:bool(g.index(v)&h) for v in vertices} for h in (1,2,4)}
for h in (2,4):
 x,y,_=Groot[g[h]];assert phis[1][x]==phis[1][y]
 assert len({phis[h][v] for v in vertices if phis[1][v]!=phis[1][x]})==2
swap14=lambda x:((x&1)<<2)|((x&4)>>2)|(x&10)
assert tuple(map(swap14,(3^5,5,9,14)))==gframe
assert sum(len(fcut(m,2)[1]) for m in IDS)==64
wg=Fraction(3995740,12166416);wo=Fraction(1249280,12166416)
G=wg/(2*4*840);O=wo/(2*64*15);assert G/O==Fraction(28541,31232)
print('Used graph frame lies in the actual earlier all24 exceptional allocation; gross G/O only:',G/O,flush=True)
