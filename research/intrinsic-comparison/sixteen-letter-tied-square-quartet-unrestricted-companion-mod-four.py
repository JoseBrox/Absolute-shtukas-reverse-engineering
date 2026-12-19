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


IDS=(7,6,3,2)
AH,AL,AT=[vocab(a,b) for a,b in ((7,3),(6,2),(7,2))]
widths=[len(U[0]) for U in (AH,AL,AT)];assert widths==[1544,1548,900]
cuts=np.cumsum([0]+widths);dim=int(cuts[-1]);mask=(1<<dim)-1
def pack1(a):
 return int.from_bytes(np.packbits(a&1,bitorder='little').tobytes(),'little')
def pack4(a,off=0):
 a=np.asarray(a,dtype=np.int64)%4
 return (pack1(a)<<off,pack1(a>>1)<<off)
def bitadd(a,b):
 x,y=a;u,v=b
 return x^u,y^v^(x&u)
def bitneg(a):return a[0],a[1]^a[0]
def two_ranks(H):
 P={}
 for a in H:
  t=a
  while t:
   j=(t&-t).bit_length()-1
   if j not in P:P[j]=t;break
   t^=P[j]
 return P
def rawZ4(F,J):
 E=set()
 for m,n,D,off in ((7,3,AH,0),(6,2,AL,widths[0])):
  for row in constraints(m,n,D):
   E.add(pack4(row,off))
 U,V=AH;W,Z=AL;Y,T=AT
 for l in L:
  if l&4:continue
  C=cut_raw(7,l,'o');B=ann_raw(2,l,'o')
  vH=-B@J.T@V.T;vL=B@Z.T;vT=B@T.T
  uH=C@U.T;uL=C@F@W.T;uT=C@Y.T
  for i in range(len(C)):
   rows=np.concatenate([vH*uH[i],vL*uL[i],vT*uT[i]],axis=1)
   E.update(pack4(r) for r in rows if np.any(r%4))
 E.discard((0,0));return sorted(E)
def div4(E):
 piv={};halves=set()
 for e in E:
  a=e
  while a[0]:
   j=(a[0]&-a[0]).bit_length()-1
   if j not in piv:
    piv[j]=bitneg(a) if (a[1]>>j)&1 else a;break
   p=piv[j]
   a=bitadd(a,p) if (a[1]>>j)&1 else bitadd(a,bitneg(p))
  if not a[0] and a[1]:halves.add(a[1])
 # Half rows are necessary because each is exact mod4 linear combination
 # of actual integer equations with all entries even.
 odd={j:r[0] for j,r in piv.items()}
 comb=two_ranks(list(odd.values())+sorted(halves))
 return len(odd),len(comb),comb
def bitnull(P,d):
 for i in range(d):
  if i in P:continue
  x=1<<i
  for j,row in sorted(P.items(),reverse=True):
   if (x&row).bit_count()&1:x^=1<<j
  yield x
m0,m1=7,3;h=4;l=5
source0,source1=cut(m0,l,'o'),cut(m1,l,'o')
target0, target1=(ui(cut_frame(m,h,'o')[0])[:,cut_frame(m,h,'o')[1]] for m in (m0,m1))
Y0=diag([source0@M7@target0,source1@oper(m1,h,'o')@target1])%2
assert Y0.shape==(63,63) and len(source0)==48
OFF1=target0.shape[1];OFF2=len(source0)
U0,V0=source0@AH[0].T%2,AH[1]@target1%2
def high_dir(x):
 m=np.zeros((63,63),dtype=np.int64)
 J=np.array([(x>>i)&1 for i in range(widths[0])],dtype=np.int64)
 m[:OFF2,OFF1:]=(U0*J)@V0%2
 return m

def native_on(raw_sectors,m,n,terms,widths):
 off=np.cumsum([0]+widths)
 for l in L:
  if l&4:continue
  C=cut_raw(m,l,'o');D=ann_raw(n,l,'o')
  A=[];B=[]
  for block,sg,inmap,outmap in terms:
   U,V=raw_sectors[block]
   A.append((C if inmap is None else C@inmap)@U.T)
   B.append(sg*((D if outmap is None else D@outmap.T)@V.T))
  for i in range(len(C)):
   ready=[v*u[i] for u,v in zip(A,B)]
   for j in range(len(D)):
    e=(0,0)
    for X,(k,_,_,_) in zip(ready,terms):
     e2=pack4(X[j],int(off[k]))
     assert not (e[0]&e2[0] or e[1]&e2[1])
     e=(e[0]|e2[0],e[1]|e2[1])
    if e!=(0,0):yield e
def evaluate(xx,widths,co):
 n=0;out=[]
 for W,V in zip(widths,co):
  b=np.array([(xx>>(n+i))&1 for i in range(W)],dtype=np.int64)
  out.append(op(V,b)%2)
  n+=W
 return out
def one_sector(dest,F,J,K):
 # Work with genuine raw rows, not slice-by-slice carried approximations.
 # Row-action convention: raw = (I+F) normalized (I-J).
 h,l=dest
 C=[vocab(7,h),vocab(6,l),vocab(7,l),vocab(6,h)]
 W=[len(u[0]) for u in C];d=sum(W)
 Gs,Gr=C[3]
 # Exact check that the double-corner F G J vanishes for EVERY normalized basis map.
 assert not np.any(np.any(F@Gs.T!=0,axis=0)&np.any(Gr@J!=0,axis=1))
 blocks=(
  (6,h,[(3,1,None,None)]),
  (7,h,[(0,1,None,None),(3,1,F,None)]),
  (6,l,[(1,1,None,None),(3,-1,None,J)]),
  (7,l,[(2,1,None,None),(1,1,F,None),(0,-1,None,J)]),
 )
 allrows=set(R for a,b,terms in blocks for R in native_on(C,a,b,terms,W))
 r0,r4,P=div4(sorted(allrows))
 Z=list(bitnull(P,d));gp=len(two_ranks([u>>sum(W[:3]) for u in Z]))
 dims=(W,r0,r4,len(Z),gp)
 if h==7:assert dims==([494,383,356,197],1424,1424,6,0)
 else:assert dims==([1544,1548,900,680],4432,4542,130,4)
 for u in Z:
  H,B,T,G=evaluate(u,W,C)
  assert not np.any(K@(H+F@G)%2)
  assert not np.any(K@(T+F@B-H@J)%2)
 print('recipient',dest,'all-variable mod4 sector ranks',r0,r4,'necessary basis',len(Z),'effective reverse',gp,'all nine source actions zero',flush=True)
for k in (0,2):
 U=sum(((-1 if i==k else 1)*V for i,V in enumerate(Fs)))
 assert not np.any(U%2)
 F=U//2
 assert np.array_equal(F@M6,M7@F)
 for j in (2,10):
  L0=transport(3,2,1,j,'o')
  assert np.array_equal(L0@oper(2,4,'o'),oper(3,4,'o')@L0)
  rr=rawZ4(F,L0)
  a,b,C=div4(rr)
  assert (a,b)==(3756,3866)
  mats=[high_dir(x) for x in bitnull(C,dim)]
  fn=two_ranks([pack1(x) for M in [Y0]+mats for x in M.T])
  ker=np.array([[(v>>i)&1 for i in range(63)] for v in bitnull(fn,63)],dtype=np.int64)
  assert len(ker)==9 and not np.any(ker[:,48:])
  K=ker[:,:48]@source0%2
  assert len(two_ranks([pack1(x) for x in K]))==9 and not np.any(K@M7%2)
  print('gauge pair high minus tail', (2,4,10,12)[k], 'lower tail',j,'nine ordinary source vectors confined to true slot7',flush=True)
  one_sector((7,6),F,F,K);one_sector((3,2),F,L0,K)
