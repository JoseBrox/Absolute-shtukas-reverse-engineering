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
for k in (0,2):
 U=sum(((-1 if i==k else 1)*V for i,V in enumerate(Fs)))
 assert not np.any(U%2)
 F=U//2
 strict(7,6,1,F);carry('o',7,6,1,F,True)
 A=hi(F); assert np.array_equal(A@A,A)
 assert [dt(physical(F,l)) for l in (3,5)]==[-1,-1]
 old=F@q6-q7@F
 errs=sum(int(np.count_nonzero(cut_raw(7,l,'o')@old@ann_raw(6,l,'o').T)) for l in L if not l&4)
 print('raw old:' , np.count_nonzero(old),errs,flush=True)
 assert np.count_nonzero(old)==81 and errs==192
 Z=F@M6-M7@F
 strict(7,6,4,Z)
 assert carry('o',7,6,4,Z,True)==9376
 Q4=diag([M7,M6]);Q4[:64,64:]=Z
 assert not np.any(Z)
 print('raw corrected cross entry count',np.count_nonzero(Z),flush=True)
 assert np.array_equal(Q4@Q4,Q4)
 assert np.array_equal(A@Q4,Q4@A)
 for i,Q in ((1,A),(4,Q4)):
  Head=diag([cut(q,i,'o') for q in (7,6)])
  Ha=diag([annih(q,i,'o') for q in (7,6)])
  assert np.array_equal(Head@Q,Head) and not np.any(Q@Ha.T)
  for l in L:
   if not l&i:assert not np.any(diag([cut(q,l,'o') for q in (7,6)])@Q@diag([annih(q,l,'o') for q in (7,6)]).T)
 print('Integral half gauge minus tail',(2,4,10,12)[k],': q1 full determinants -1,-1; native q4 9376 cross-mark pairs and raw commutator passed.',flush=True)
