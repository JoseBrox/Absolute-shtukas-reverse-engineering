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
def score(Q,h,l):
 B=[fcut(m,l) for m in IDS];T=[fcut(m,h) for m in IDS]
 S=diag([D[J] for D,J in B]);H0=diag([D[J] for D,J in T])
 Xt=diag([ui(D)[:,J] for D,J in T])
 C=S@Q@Xt
 assert np.array_equal(C@H0,S@Q)
 return C

def unit_form(x):
 Y=np.asarray(x,dtype=object).copy()
 m,n=Y.shape;U=np.eye(m,dtype=object);V=np.eye(n,dtype=object);rank=0
 for k in range(min(m,n)):
  B=Y[k:,k:];i,j=np.nonzero(B)
  if not len(i):break
  ii,jj=min(zip(i,j),key=lambda p:abs(int(B[p])))
  ii+=k;jj+=k
  Y[[k,ii]]=Y[[ii,k]];U[[k,ii]]=U[[ii,k]]
  Y[:,[k,jj]]=Y[:,[jj,k]];V[:,[k,jj]]=V[:,[jj,k]]
  while abs(Y[k,k])!=1:
   z=Y[k,k]
   ii=next((i for i in range(k+1,m) if Y[i,k]%z),None)
   if ii is not None:
    a=Y[ii,k]//z;Y[ii]-=a*Y[k];U[ii]-=a*U[k];Y[[k,ii]]=Y[[ii,k]];U[[k,ii]]=U[[ii,k]];continue
   jj=next((j for j in range(k+1,n) if Y[k,j]%z),None)
   if jj is not None:
    a=Y[k,jj]//z;Y[:,jj]-=a*Y[:,k];V[:,jj]-=a*V[:,k];Y[:,[k,jj]]=Y[:,[jj,k]];V[:,[k,jj]]=V[:,[jj,k]];continue
   cou=np.array([v//z for v in Y[:,k]],dtype=object);cou[k]=0
   Y-=cou[:,None]*Y[k:k+1];U-=cou[:,None]*U[k:k+1]
   ii=next((i for i in range(k+1,m) if any(v%z for v in Y[i,k+1:])),None)
   assert ii is not None,('Nonunit invariant',k,z)
   Y[k]+=Y[ii];U[k]+=U[ii]
  if Y[k,k]==-1:Y[k]*=-1;U[k]*=-1
  op=Y[:,k].copy();op[k]=0;Y-=op[:,None]*Y[k:k+1];U-=op[:,None]*U[k:k+1]
  op=Y[k,:].copy();op[k]=0;Y-=Y[:,k:k+1]*op[None,:];V-=V[:,k:k+1]*op[None,:]
  rank+=1
 J=np.zeros((m,n),dtype=object)
 for k in range(rank):J[k,k]=1
 assert np.array_equal(U@x.astype(object)@V,Y) and np.array_equal(Y,J)
 return rank,U,V

OR_SPARSE=[[[1,1],[3,1],[7,1],[9,1],[11,1],[14,1],[18,1],[25,1],[27,1],[30,1],[33,1],[34,1],[37,1],[45,1],[77,1],[79,1],[85,1],[87,1],[117,1],[171,1],[175,1],[181,1],[190,1],[191,1],[193,1],[194,1],[195,1],[198,1],[209,-1],[210,1],[213,1],[218,-1],[219,1],[221,1],[223,1],[227,1],[230,1],[231,1],[234,1],[235,1],[237,-1],[251,1],[255,1],[259,-1],[261,1],[263,-1],[271,1],[273,1],[274,1],[275,1],[278,1],[289,1],[290,-1],[293,-1],[297,1],[298,1],[299,-1],[303,-1],[307,-1],[310,-1],[314,-1],[315,-1],[317,1],[330,1],[335,1],[339,1],[343,1],[345,1],[347,1],[350,1],[355,2],[358,-1],[369,-1],[370,1],[371,1],[373,1],[374,1],[377,1],[378,-1],[381,1],[385,1],[387,1],[390,1],[391,2],[393,1],[394,1],[395,1],[397,-1],[399,2],[410,1],[411,-1],[415,1],[425,1],[427,1],[430,2],[431,-1],[435,2],[438,-1],[449,1],[451,-1],[453,-1],[454,-1],[458,1],[465,-1],[467,-1],[471,-3],[473,-1],[474,-1],[475,-1],[477,1],[479,-2],[488,1],[490,1],[491,1],[492,-1],[494,1],[496,1],[500,1],[502,1],[505,1],[508,3],[509,1],[511,1],[512,-1],[516,1],[518,-1],[530,1],[531,1],[534,1],[535,1],[539,1],[542,1],[543,1],[547,1],[549,1],[551,1],[555,2],[568,1],[570,1],[571,1],[572,-1],[574,1],[576,1],[580,1],[582,1],[585,1],[588,2],[589,1],[591,1],[592,-1],[596,1],[598,-1],[610,-1],[611,-1],[614,-1],[615,-1],[619,-1],[622,-1],[623,-1],[627,-1],[631,-1],[635,-2],[650,-1],[651,-1],[654,-1],[655,-1],[659,-1],[662,-1],[663,-1],[667,-1],[669,-1],[671,-1],[675,-2],[689,1],[693,-1],[694,-2],[695,-1],[697,1],[698,1],[699,1],[701,1],[703,1],[705,-1],[710,4],[711,-1],[713,-1],[714,-1],[715,-1],[717,1],[719,-1],[730,-1],[731,-1],[734,-1],[735,-1],[739,-1],[742,-1],[743,-1],[747,-1],[749,-1],[750,1],[751,-1],[755,-2],[769,-1],[773,1],[774,2],[775,1],[777,-1],[778,-1],[779,-1],[781,-1],[783,-1],[785,1],[790,-4],[793,1],[794,1],[795,1],[797,-1],[799,1],[808,1],[810,1],[811,1],[812,-1],[814,1],[816,1],[820,1],[822,1],[825,1],[828,4],[829,1],[831,1],[832,-1],[836,1],[838,-1],[850,1],[851,1],[854,1],[855,1],[859,1],[862,1],[863,1],[867,1],[869,1],[870,-1],[871,1],[875,2],[888,1],[890,1],[891,1],[892,-1],[894,1],[896,1],[900,1],[902,1],[905,1],[908,3],[909,1],[911,1],[912,-1],[916,1],[918,-1],[930,-1],[931,-1],[934,-1],[935,-1],[939,-1],[942,-1],[943,-1],[947,-1],[950,1],[951,-1],[955,-2],[970,1],[971,1],[974,1],[975,1],[979,1],[982,1],[983,1],[987,1],[991,1],[995,2],[1009,-1],[1013,1],[1014,2],[1015,1],[1017,-1],[1018,-1],[1019,-1],[1021,-1],[1023,-1],[1025,1],[1030,-4],[1031,2],[1033,1],[1034,1],[1035,1],[1037,-1],[1039,1],[1050,1],[1051,1],[1054,1],[1055,1],[1059,1],[1062,1],[1063,1],[1067,1],[1070,-1],[1071,1],[1075,2],[1089,1],[1093,-1],[1094,-2],[1095,-1],[1097,1],[1098,1],[1099,1],[1101,1],[1103,1],[1105,-1],[1110,4],[1111,-1],[1113,-1],[1114,-1],[1115,-1],[1117,1],[1119,-1],[1158,-1],[1199,1],[1238,-1],[1279,-1],[1318,1],[1359,-1],[1398,1],[1439,1],[1441,-1],[1445,-1],[1447,1],[1449,-1],[1451,-1],[1453,-1],[1455,-2],[1486,-1],[1495,1],[1502,-1],[1511,-1],[1518,1],[1527,-1],[1534,1],[1543,1]],[[15,-1],[16,1],[17,-1],[18,-1],[20,-2],[21,1],[22,1],[27,-1],[28,1],[29,-1],[30,-1],[32,-1],[33,1],[34,1],[39,-1],[40,1],[41,-1],[42,-1],[44,-3],[45,1],[46,1],[51,-1],[52,1],[53,-1],[54,-1],[56,-2],[57,1],[58,1],[71,1],[83,1],[95,-1],[107,-1],[109,-2],[111,-1],[112,-1],[115,4],[116,3],[118,-2],[119,1],[120,-2],[121,-3],[123,-2],[124,-2],[125,-1],[126,-3],[127,1],[130,-3],[131,-1],[132,-3],[134,-3],[137,1],[138,-5],[139,-2],[140,-4],[141,-2],[142,3],[143,3],[145,-1],[147,-1],[148,-1],[151,2],[152,3],[154,-1],[155,1],[156,-2],[157,-3],[159,-2],[160,-2],[161,-1],[162,-3],[163,1],[166,-3],[167,-1],[168,-3],[170,-3],[171,-1],[173,1],[174,-5],[175,-2],[176,-4],[177,-2],[178,1],[179,3],[181,-1],[183,-1],[187,2],[188,1],[190,-1],[191,1],[192,-2],[193,-3],[195,-2],[196,-2],[197,-1],[198,-3],[199,1],[202,-3],[203,-1],[204,-3],[206,-3],[207,2],[209,1],[210,-5],[211,-2],[212,-4],[213,-2],[214,1],[215,1],[219,-1],[224,1],[227,1],[228,-2],[229,-3],[231,-2],[232,-2],[233,-1],[234,-3],[235,1],[238,-3],[239,-1],[240,-3],[242,-3],[243,1],[245,1],[246,-5],[247,-2],[248,-4],[249,-2],[250,-1],[251,1],[259,1],[286,1],[287,1],[295,1],[322,1],[323,1],[331,1],[332,1],[358,1],[367,1],[368,1],[394,1],[407,1],[408,-1],[409,-1],[410,-1],[412,-2],[413,1],[414,1],[415,1],[416,3],[418,2],[422,1],[423,1],[425,1],[427,-1],[429,1],[430,-1],[443,1],[444,-1],[445,-1],[446,-1],[448,-2],[451,1],[452,3],[454,2],[458,1],[459,1],[461,1],[462,-1],[463,-1],[465,1],[466,-1],[479,1],[480,-1],[481,-1],[482,-1],[484,-2],[485,1],[486,1],[487,1],[488,3],[490,2],[491,-1],[494,1],[495,1],[497,1],[499,-1],[501,1],[502,-1],[515,1],[516,-1],[517,-1],[518,-1],[520,-2],[523,1],[524,3],[526,2],[527,-1],[530,1],[531,1],[533,1],[534,-1],[535,-1],[537,1],[538,-1],[551,-1],[552,1],[553,1],[556,1],[557,-1],[559,-1],[560,-3],[562,-1],[563,1],[569,-1],[570,1],[571,1],[572,1],[574,1],[587,-1],[588,1],[589,1],[592,1],[594,1],[595,-1],[596,-2],[599,1],[605,-1],[606,1],[608,1],[610,1],[623,-1],[624,1],[625,1],[628,1],[629,-1],[631,-1],[632,-3],[634,-1],[635,1],[639,-1],[641,-1],[642,1],[643,1],[644,1],[646,1],[659,-1],[660,1],[661,1],[664,1],[666,1],[667,-1],[668,-2],[671,1],[675,-1],[677,-1],[678,1],[680,1],[682,1],[695,1],[696,-1],[697,1],[698,3],[699,-1],[700,-3],[703,1],[706,-1],[707,-2],[710,-1],[711,1],[714,1],[715,4],[716,-1],[717,-3],[718,-1],[731,1],[732,-1],[733,1],[734,3],[735,-1],[736,-3],[739,1],[742,-1],[743,-1],[746,-1],[747,1],[750,1],[751,4],[752,-1],[753,-3],[754,-1],[767,1],[768,-1],[770,3],[771,-1],[772,-3],[773,-1],[774,-1],[775,1],[778,-1],[779,-2],[782,-1],[783,1],[786,1],[787,4],[788,-1],[789,-3],[790,-1],[803,1],[804,-1],[806,3],[807,-1],[808,-3],[809,-1],[810,-1],[811,1],[814,-1],[815,-1],[818,-1],[819,1],[822,1],[823,4],[824,-1],[825,-3],[826,-1],[839,-1],[840,1],[841,1],[842,-1],[843,3],[844,2],[845,-1],[846,-1],[847,-1],[848,-2],[849,1],[851,1],[852,1],[854,1],[855,-1],[858,-4],[859,-6],[860,1],[861,-1],[862,1],[875,-1],[876,1],[877,1],[878,-1],[879,3],[880,2],[881,-1],[882,-1],[883,-1],[884,-2],[885,1],[887,1],[888,1],[889,1],[890,1],[891,-1],[894,-4],[895,-6],[896,1],[897,-1],[898,1],[911,-1],[912,1],[913,1],[914,-1],[915,3],[916,2],[917,-1],[918,-1],[919,-1],[920,-2],[921,1],[923,1],[924,1],[926,1],[927,-1],[930,-5],[931,-6],[932,1],[933,-1],[934,1],[947,-1],[948,1],[949,1],[950,-1],[951,3],[952,2],[953,-1],[954,-1],[955,-1],[956,-2],[957,1],[959,1],[960,1],[961,1],[962,1],[963,-1],[966,-5],[967,-6],[968,1],[969,-1],[970,1],[983,-1],[984,1],[986,-2],[987,1],[988,2],[991,-1],[992,-1],[995,1],[996,1],[998,1],[999,-2],[1003,-3],[1004,1],[1005,1],[1006,1],[1019,-1],[1020,1],[1022,-2],[1023,1],[1024,2],[1027,-1],[1028,-1],[1031,1],[1032,1],[1034,1],[1035,-1],[1039,-3],[1040,1],[1041,1],[1042,1],[1055,-1],[1056,1],[1057,1],[1058,-1],[1059,1],[1060,2],[1061,1],[1062,1],[1063,-1],[1066,1],[1067,1],[1068,1],[1070,1],[1071,-2],[1074,1],[1075,-1],[1076,1],[1077,1],[1078,1],[1091,-1],[1092,1],[1093,1],[1094,-1],[1095,1],[1096,2],[1097,1],[1098,1],[1099,-1],[1102,1],[1103,1],[1104,1],[1106,1],[1107,-1],[1110,1],[1111,-1],[1112,1],[1113,1],[1114,1],[1127,-1],[1128,1],[1129,-1],[1130,-1],[1131,1],[1132,2],[1133,-1],[1134,-1],[1135,-1],[1137,-1],[1139,1],[1140,1],[1142,1],[1143,-1],[1145,2],[1146,-4],[1147,-4],[1148,1],[1149,3],[1150,1],[1163,-1],[1164,1],[1165,-1],[1166,-1],[1167,1],[1168,2],[1169,-1],[1170,-1],[1171,-1],[1173,-1],[1175,1],[1176,1],[1178,1],[1179,-1],[1181,2],[1182,-3],[1183,-4],[1184,1],[1185,3],[1186,1],[1199,-1],[1200,1],[1201,-1],[1202,-1],[1203,1],[1204,2],[1205,-1],[1206,-1],[1207,-1],[1209,-1],[1211,1],[1212,1],[1213,-1],[1214,1],[1215,-1],[1217,2],[1218,-4],[1219,-4],[1220,1],[1221,3],[1222,1],[1235,-1],[1236,1],[1237,-1],[1238,-1],[1239,1],[1240,2],[1241,-1],[1242,-1],[1243,-1],[1245,-1],[1247,1],[1248,1],[1249,-1],[1250,1],[1251,-1],[1253,2],[1254,-3],[1255,-4],[1256,1],[1257,3],[1258,1],[1271,1],[1272,-1],[1274,1],[1275,-2],[1276,-2],[1277,1],[1278,1],[1279,1],[1280,1],[1283,-1],[1284,-1],[1286,-1],[1287,1],[1289,-1],[1290,4],[1291,5],[1292,-1],[1293,-1],[1294,-1],[1307,1],[1308,-1],[1310,1],[1311,-2],[1312,-2],[1313,1],[1314,1],[1315,1],[1316,1],[1319,-1],[1320,-1],[1322,-1],[1323,1],[1325,-1],[1326,4],[1327,6],[1328,-1],[1329,-1],[1330,-1],[1343,1],[1344,-1],[1346,1],[1347,-2],[1348,-2],[1349,1],[1350,1],[1351,1],[1352,1],[1355,-1],[1356,-1],[1358,-1],[1359,1],[1361,-1],[1362,4],[1363,4],[1364,-1],[1365,-1],[1366,-1],[1379,1],[1380,-1],[1382,1],[1383,-2],[1384,-2],[1385,1],[1386,1],[1387,1],[1388,1],[1391,-1],[1392,-1],[1394,-1],[1395,1],[1397,-1],[1398,4],[1399,5],[1400,-1],[1401,-1],[1402,-1],[1439,1],[1475,1],[1511,-1],[1547,-1]],[[11,-1],[71,1],[95,-1],[119,1],[143,-1],[152,-1],[155,1],[176,-1],[179,1],[215,-1],[239,1],[248,-1],[251,1],[272,-1],[275,1],[311,1],[335,-1]]]
G_DATA=[{"frame":[5,3,10,13],"M":[[[0,0,0,0],[0,-1,0,2],[0,-1,0,1],[0,0,-1,0]],[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],[[0,1,0,-1],[0,-1,0,2],[0,0,0,0],[1,0,0,0]]],"WW":[[1,0,-1,0],[-1,0,1,1],[0,1,0,-1],[1,-1,0,0]],"UU":[[1,1,0,1],[1,1,1,1],[1,1,1,0],[1,0,1,0]],"chain":1,"in":[[17,1],[19,-1],[20,1],[22,-1],[76,1],[81,-1],[84,-1],[110,1],[121,1],[122,1]],"out":[[23,1],[41,1],[53,-1],[59,-1],[115,1]]},{"frame":[10,3,5,13],"M":[[[0,0,0,0],[0,-1,1,0],[0,0,0,1],[0,0,-1,0]],[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],[[0,1,0,1],[0,-1,0,0],[0,0,0,0],[-1,0,0,0]]],"WW":[[0,1,0,-1],[-1,0,1,1],[1,0,-1,0],[1,-1,0,0]],"UU":[[1,1,1,0],[1,1,1,1],[1,1,0,1],[1,0,1,0]],"chain":1,"in":[[17,1],[19,-1],[30,1],[31,-1],[77,1],[79,-1],[85,1],[87,-1],[113,1],[119,-1],[139,1],[146,1],[147,-2]],"out":[[23,1],[28,1],[30,1],[37,-1],[39,-1],[41,-1],[46,-1],[47,1],[49,1],[50,-1],[51,1],[57,1],[71,-1],[72,2],[73,-1],[74,1],[75,-1],[76,-1],[77,-1],[84,1],[86,1],[87,1],[88,1],[89,1],[91,1],[92,-1],[93,1],[96,-2],[98,-1],[100,1],[115,-1],[116,1],[124,1],[132,1],[140,-1],[144,-1],[146,-1]]},{"frame":[5,13,10,3],"M":[[[0,0,0,0],[0,-1,0,2],[0,-1,0,1],[0,0,-1,0]],[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],[[0,1,0,-1],[0,-1,0,2],[0,0,0,0],[1,0,0,0]]],"WW":[[1,0,-1,0],[-1,0,1,1],[0,1,0,-1],[1,-1,0,0]],"UU":[[1,1,0,1],[1,1,1,1],[1,1,1,0],[1,0,1,0]],"chain":1,"in":[[7,1],[19,1],[110,-1],[111,1],[120,1],[122,-1],[132,1],[146,1]],"out":[[18,1],[19,-1],[26,-1],[27,1],[29,1],[31,1],[44,2],[47,-1],[51,1],[72,-2],[74,-2],[76,-2],[78,-2],[88,1],[90,-1],[92,1],[94,-1],[98,1],[100,-1],[102,2],[112,-1],[116,-1],[124,1],[126,1],[128,-1],[130,1],[132,-1],[134,1],[136,1],[140,1],[142,-1],[144,1],[146,-1]]},{"frame":[5,13,10,3],"M":[[[0,0,0,0],[0,-1,0,2],[0,-1,0,1],[0,0,-1,0]],[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],[[0,1,0,-1],[0,-1,0,2],[0,0,0,0],[1,0,0,0]]],"WW":[[1,0,-1,0],[-1,0,1,1],[0,1,0,-1],[1,-1,0,0]],"UU":[[1,1,0,1],[1,1,1,1],[1,1,1,0],[1,0,1,0]],"chain":1,"in":[[25,1],[136,-1],[141,-1]],"out":[[13,1],[15,-1],[18,1],[19,-1],[25,1],[26,-1],[29,1],[31,1],[44,2],[47,-1],[51,1],[72,-2],[74,-2],[76,-2],[78,-2],[88,1],[90,-1],[92,1],[94,-1],[98,1],[100,-1],[102,2],[112,1],[114,2],[116,-1],[124,1],[126,1],[130,2],[132,-1],[134,1],[136,-1],[138,-1],[140,1],[142,-1],[144,1],[146,-1]]},{"frame":[5,13,10,3],"M":[[[0,0,0,0],[0,-1,0,2],[0,-1,0,1],[0,0,-1,0]],[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],[[0,1,0,-1],[0,-1,0,2],[0,0,0,0],[1,0,0,0]]],"WW":[[1,0,-1,0],[-1,0,1,1],[0,1,0,-1],[1,-1,0,0]],"UU":[[1,1,0,1],[1,1,1,1],[1,1,1,0],[1,0,1,0]],"chain":1,"in":[[1,1],[5,1],[104,-1],[109,-1],[110,1],[115,-1],[118,-1],[119,1]],"out":[[18,1],[19,-1],[26,-1],[27,1],[29,1],[44,1],[51,1],[72,-2],[74,-2],[76,-2],[78,-2],[90,-1],[94,-1],[98,1],[102,2],[112,-1],[116,-1],[124,1],[126,1],[128,-1],[130,1],[132,-1],[134,1],[136,1],[140,1],[142,-1],[146,-1]]}]

# Row-vector action. The data arrays above are the author's sparse witness inputs; marked spaces, normalized variable bases, and all checks below are independently rebuilt.
F=(-Fs[0]+Fs[1]+Fs[2]+Fs[3])
assert Z(F%2);F//=2
FL=transport(3,2,1,2,'o')
assert np.array_equal(F@M6,M7@F)
dd=[]
for (a,b),vals in zip(((7,3),(6,2),(7,2)),OR_SPARSE):
 x,y=mixed_port(a,b);z=np.zeros(len(x),dtype=np.int64)
 for j,c in vals:z[j]=c
 dd.append(((x.T*z)@y,len(x),len(vals)))
assert [d[1:] for d in dd]==[(1544,349),(1548,638),(900,17)]
A4,B4,Z4=[x[0] for x in dd]
T4=Z4+F@B4-A4@FL
def install(Q,a,b,X):
 i,j=IDS.index(a),IDS.index(b)
 Q[OFF[i]:OFF[i+1],OFF[j]:OFF[j+1]]=X
def setids(s):
 global IDS,DS,OFF
 IDS=s;DS=tuple(64 if isinstance(m,int) else 4 for m in s);OFF=np.cumsum([0]+list(DS))
OR=(7,6,3,2);setids(OR)
O1=diag([oper(m,1,'o') for m in OR]);install(O1,7,6,F);install(O1,3,2,FL)
O4=diag([M7,M6,oper(3,4,'o'),oper(2,4,'o')]);install(O4,7,3,A4);install(O4,6,2,B4);install(O4,7,2,T4)
assert np.array_equal(O1@O4,O4@O1)
assert physical_check(O1,1)[:2]==(37248,10368) and physical_check(O4,4)[:2]==(46624,11392)
C=score(O4,4,5)
assert C.shape==(126,126)
h=unit_form(score(O1,1,3))[0];j=unit_form(score(O1,1,5))[0];r,Lc,Rc=unit_form(C)
assert (h,j,r)==(126,126,117)
# Extract high/low via actual per-chart mark sizes, not scalar-order guesses.
starts=np.cumsum([0]+[len(fcut(m,5)[1]) for m in OR]);ends=np.cumsum([0]+[len(fcut(m,4)[1]) for m in OR]);
for pair,k in [((0,2),54),((1,3),63)]:
 ii=[t for z in pair for t in range(starts[z],starts[z+1])];jj=[t for z in pair for t in range(ends[z],ends[z+1])]
 assert len(ii)==len(jj)==63 and unit_form(C[np.ix_(ii,jj)])[0]==k
print('OR256 whole exact Smith, lower/upper: q1P3/P5 126/126, q4P5 117+9 zero, high/low 54/63',flush=True)
fs=[tuple(c['frame']) for c in G_DATA]
g_default=g
ofcut=fcut
owc=wc
def fcut(slot,l):
 global g
 if isinstance(slot,int):return ofcut(slot,l)
 d=int(slot[1]);g=tuple(loc(fs[d],j) for j in range(16));return gframecut(l,int(slot[0]=='d'))
def wc(slot):
 global g
 if isinstance(slot,int):return owc(slot)
 d=int(slot[1]);g=tuple(loc(fs[d],j) for j in range(16));return graph_words(slot[0]=='d')
setids(OR+tuple(a+str(i) for i in range(len(G_DATA)) for a in ('p','d')))
assert Counter(fs)=={(5,3,10,13):1,(10,3,5,13):1,(5,13,10,3):3}
assert [len(x['in']) for x in G_DATA]==[10,13,8,3,8]
assert [len(x['out']) for x in G_DATA]==[5,37,33,36,27]
D1=[];D4=[]
for k,c in enumerate(G_DATA):
 g=tuple(loc(fs[k],j) for j in range(16))
 W=np.array(c['WW']);U=np.array(c['UU'])
 assert np.array_equal(W@U.T,I4) and np.array_equal(U.T@W,I4)
 for head,A0,out in [(1,c['M'][0],D1),(4,c['M'][2],D4)]:
  D=diag([gp(head,0),gp(head,1)])
  N=U.T@np.array(A0)@U
  D[:4,4:]=N
  out.append(D)
Q1=diag([O1]+D1);Qbase=diag([O4]+D4);Q4=Qbase.copy()
raw_ports=[]
for k,c in enumerate(G_DATA):
 pi,du='p'+str(k),'d'+str(k)
 (V1,V2),wi=concat(pi,3,pi,2,c['in'])
 (W1,W2),wo=concat(7,du,6,du,c['out'])
 assert wi==(88,60) and wo==(62,89)
 install(Q4,pi,3,V1);install(Q4,pi,2,V2-V1@FL)
 install(Q4,7,du,W1+F@W2);install(Q4,6,du,W2)
 raw_ports.append((V1,V2-V1@FL,W1+F@W2,W2))
assert np.array_equal(Q1@Q4,Q4@Q1) and np.array_equal(Q1@Qbase,Qbase@Q1)
assert Z(Q1[:256,256:]) and Z(Q1[256:,:256]) and np.array_equal(Q4[:256,:256],O4)
R1=physical_check(Q1,1);R4=physical_check(Q4,4)
assert (R1[:2],R4[:2])==((37388,10468),(49679,12772)),(R1,R4)
A1,A5,CB,CF=[score(Q,h,l) for Q,h,l in ((Q1,1,3),(Q1,1,5),(Qbase,4,5),(Q4,4,5))]
assert all(M.shape==(146,146) for M in (A1,A5,CB,CF))
assert [unit_form(M)[0] for M in (A1,A5,CB,CF)]==[146,146,137,146]
assert all(sum(len(fcut(m,l)[1]) for m in IDS)==a for l,a in ((2,80),(3,146),(5,146)))
assert np.array_equal(CF[:126,:126],C)
print('296 directed literal carry and head check counts:',R1,R4,flush=True)
print('296 full integral unit Smith: q1/P3 and P5 146, q4/P5 137->146, q2/P3 rectangular 146->80.',flush=True)
assert Q1.shape==Qbase.shape==Q4.shape==(296,296)
print('Direct determinants in independently reconstructed primitive bases:',[dt(B) for B in (A1,A5,CB,CF)],flush=True)
assert all(abs(dt(B))==1 for B in (A1,A5,CF)) and not dt(CB)
B=CF[126:,:126];A=CF[:126,126:];D=CF[126:,126:]
assert np.array_equal(D,CB[126:,126:]) and abs(dt(D))==1
DD=ui(D)
# Exact ranks of both directions on the six accessible debt coordinates.
assert unit_form(B@Rc[:,117:])[0]==9 and unit_form(Lc[117:]@A)[0]==9
assert unit_form(C-A@DD@B)[0]==126
print('primitive installed incoming=cokernel rank9 and outgoing=kernel rank9, Schur OR rank126.',flush=True)
# Original decorated lookup via all vertex permutations and true four charts.
Gp=list(vertices[1:]);stab=[tuple(s) for s in __import__('itertools').permutations(Gp)]
def canon(F):return min(tuple(loc(P,x) for x in F) for P in stab)
def orbit4(F):return [(F[0]^loc(F,s),*F[1:]) for s in (0,2,4,6)]
def old_bad(F):
 u=tuple(loc(F,j) for j in range(16));phi={v:bool(u.index(v)&1) for v in vertices}
 eff=[]
 for h in (2,4):
  if u[h] not in Groot:continue
  p,q,_=Groot[u[h]];assert phi[p]==phi[q]
  if len({bool(u.index(v)&h) for v in vertices if phi[v]!=phi[p]})==2:eff.append(h)
 return any(a[0]==15 for a in orbit4(F)),eff,[a[0] for a in orbit4(F)]
for i,f in enumerate(fs[:3]):
 bad,eff,Ca=old_bad(f)
 print('graph chart exact class and old split, full slot/effective axis/four head1 values:',f,canon(f),bad,eff,Ca,flush=True)
 assert bad and eff==[[2,4],[4],[4]][i]
assert len(set(map(canon,fs)))==3 and all(len({tuple(loc(P,x) for x in f) for P in stab})==24 for f in fs)
wg=Fraction(3995740,12166416);wo=Fraction(1249280,12166416)
G=wg/(2*4*840);O=wo/(2*64*15);assert G==Fraction(28541,583987968) and O==Fraction(122,2281203) and G/O==Fraction(28541,31232)
H24=[(a^p,2,d^q,8) for a in (1,4,5) for d in (1,4,5) if a!=d for p in (0,2) for q in (0,2)]
def hcanon(F):return min(canon(tuple(loc(F,x) for x in S)) for S in H24)
assert canon(fs[0])==canon((3,5,12,11)) and canon(fs[1])==(3,5,12,14)
assert all(hcanon(F)==(3,5,9,11) for F in fs[:2]) and hcanon(fs[2])==(1,7,8,10)
assert canon(fs[2])==(3,7,12,9) and loc(fs[2],2)==13
assert G/(3*O)==Fraction(28541,93696) and G/(6*O)==Fraction(28541,187392)
print('Original signed chart usage 1/1/3; first already reserved, second old good q1-only, third unclassified clean H24: alternative one/both sign ceiling',G/(3*O),G/(6*O),flush=True)

# Direct true simultaneous annihilator counterpart, not independent reselection of graph signs.
fcut_original=fcut
def fcut(slot,l):
 W,ids=fcut_original(slot,l)
 return ui(W).T,sorted(set(range(len(W)))-set(ids))
# Replace raw redundant generators by the independently reconstructed full primitive ones.
def amark(slot,l):
 W,ids=fcut(slot,l);return W[ids]
def aann(slot,l):
 W,ids=fcut(slot,l);return ui(W).T[sorted(set(range(len(W)))-set(ids))]
I296=np.eye(296,dtype=np.int64)
Qt1,Qt4=I296-Q1.T,I296-Q4.T
assert np.array_equal(Qt1@Qt4,Qt4@Qt1)
RD=(physical_check(Qt1,1),physical_check(Qt4,4))
U1,U2,U4=[score(Q,h,l) for Q,h,l in ((Qt1,1,3),(Qt1,1,5),(Qt4,4,5))]
assert all(M.shape==(150,150) and unit_form(M)[0]==150 for M in (U1,U2,U4))
assert all(sum(len(fcut(m,l)[1]) for m in IDS)==a for l,a in ((2,216),(3,150),(5,150)))
print('Exact entire annihilator counterpart: all three units 150, literal K carry counts',RD,'q2/P3 150->216.',flush=True)
