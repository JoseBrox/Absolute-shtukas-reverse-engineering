from itertools import product,combinations
import numpy as np
from collections import Counter
L=range(1,16); I4=np.eye(4,dtype=np.int64)
V=(0,1,2,4,8); VEC=dict(zip(V,np.vstack((np.zeros((1,4),dtype=np.int64),I4))))
ROOT={a^b:(a,b,VEC[b]-VEC[a]) for a,b in combinations(V,2)}
def bt(l,y):return (l&y).bit_count()%2
def exact_inverse(A):
 # Candidate integer inverse is independently certified by both exact products.
 B=np.rint(np.linalg.inv(A)).astype(np.int64);I=np.eye(len(A),dtype=np.int64)
 assert np.array_equal(A@B,I) and np.array_equal(B@A,I)
 return B
def compound(M,k):
 W=np.array(list(combinations(range(len(M)),k)))
 X=M[W[:,None,:,None],W[None,:,None,:]]
 if k==2:return X[:,:,0,0]*X[:,:,1,1]-X[:,:,0,1]*X[:,:,1,0]
 return (X[:,:,0,0]*(X[:,:,1,1]*X[:,:,2,2]-X[:,:,1,2]*X[:,:,2,1])
         -X[:,:,0,1]*(X[:,:,1,0]*X[:,:,2,2]-X[:,:,1,2]*X[:,:,2,0])
         +X[:,:,0,2]*(X[:,:,1,0]*X[:,:,2,1]-X[:,:,1,1]*X[:,:,2,0]))
def actual_area(l):
 if l not in ROOT:
  T=np.eye(6,dtype=np.int64)
  return (T,T[:0]) if l in (13,14,15) else (T[:0],T)
 r=ROOT[l][2];j=np.flatnonzero(r)[0]
 B=np.vstack([r,I4[[x for x in range(4) if x!=j]]])
 P=compound(B,2);N=compound(exact_inverse(B).T,2)
 assert np.array_equal(P@N.T,np.eye(6,dtype=np.int64))
 return P[:3],N[3:]
from functools import lru_cache
from itertools import permutations
SHEARS=(0,2,4,6);HS=(1,2,4);PS=(3,5);P=3
def rr(A,d):
 A=np.asarray(A,dtype=np.int64).reshape((-1,d)).copy()%3 if d else np.empty((0,0),dtype=np.int64)
 J=[];r=0
 for j in range(d):
  active=np.flatnonzero(A[r:,j])
  if not len(active):continue
  t=r+active[0];A[[r,t]]=A[[t,r]];A[r]*=A[r,j];A[r]%=3
  C=np.flatnonzero(A[:,j]);C=C[C!=r]
  if len(C):A[C]=(A[C]-A[C,j:j+1]*A[r:r+1])%3
  J.append(j);r+=1
  if r==len(A):break
 return A[:r],J
def null(A,d):
 if not d:return np.zeros((0,0),dtype=np.int64)
 R,J=rr(A,d);free=sorted(set(range(d))-set(J))
 X=np.eye(d,dtype=np.int64)[free]
 if free:X[:,J]=-R[:,free].T%3
 assert not np.any(np.asarray(A).reshape((-1,d))@X.T%3)
 return X
def eye(d):return np.eye(d,dtype=np.int64)
def inv(M):
 d=len(M);R,J=rr(np.hstack((M,eye(d))),2*d)
 assert J==list(range(d)) and np.array_equal(R[:,:d],eye(d))
 return R[:,d:]
def mapf(M):
 z=[0]*16
 for j,v in enumerate(M):
  for i in range(1<<j):z[i^(1<<j)]=z[i]^v
 return tuple(z)
I6=eye(6)
G1={}
for l in L:
 if l not in ROOT:G1[l]=(I4,I4[:0]) if l==15 else (I4[:0],I4);continue
 a=ROOT[l][2];j=np.flatnonzero(a)[0]
 G1[l]=(a[None,:],np.array([I4[i]-a[i]*a[j]*I4[j] for i in range(4) if j!=i]))
G2={l:actual_area(l) for l in L}
def diag(B):
 out=np.zeros((sum(len(A) for A in B),sum(A.shape[1] for A in B)),dtype=np.int64)
 i=j=0
 for A in B:
  n,d=A.shape;out[i:i+n,j:j+d]=A;i+=n;j+=d
 return out
def local_rets(g,full):
 p=np.array([g.index(v) for v in V[1:]],dtype=np.int64)
 R={}
 for h in HS:
  x=g[h]
  if x not in ROOT:R[h]=I4*(x in full);continue
  y=(p&h)!=0
  r=ROOT[x][2];d=y@r
  assert abs(d)==1
  R[h]=np.outer(y,r)*d
 return R
def screen(S,T):
 a,b=S['n'],T['m']
 if not a or not b:return np.empty((0,a,b),dtype=np.int64)
 W=[]
 for l in L:
  if l&1:continue
  X,Y=S['carries'][l],T['tests'][l]
  if len(X) and len(Y):W.extend((X[:,None,:,None]*Y[None,:,None,:]).reshape((-1,a*b)))
 # The FULL companion equation on all strict variables, no separately
 # imposed word slice or discarded physical mark constraint.
 for h in (2,4):
  A=S['N'+str(h)];B=T['X'+str(h)]
  row=np.kron(A,eye(b))-np.kron(eye(a),B.T)
  W.extend(row)
 H=null(W,a*b).reshape((-1,a,b))
 return H

from fractions import Fraction
# The raw graph marks are reused from the independently generated area/edge bases.
def charts_all():
 for b,c,d in permutations(L,3):
  span=set(mapf((b,c,d,0)))
  if len(span)<8:continue
  for a in set(L)-span:yield (a,b,c,d)
ALL=sorted(set(charts_all()));assert len(ALL)==20160
def graph_reps(grade):
 fs={15} if grade==1 else {13,14,15}
 G=[]
 for a in permutations(V):
  g=mapf(tuple(v^a[0] for v in a[1:]))
  if {g[l] for l in fs}==fs:G.append(g)
 unseen=set(ALL);out=[]
 while unseen:
  A=min(unseen);Z={tuple(g[x] for x in A) for g in G}
  assert len(Z)==len(G) and Z<=unseen
  unseen-=Z;out.append(A)
 assert len(G)==(24 if grade==1 else 12)
 return out,len(G)
I8=eye(8)
H4=(1,2,4,8)
WP3=tuple(combinations(range(8),3))
def cq(x):return np.array([1]+[-bt(x&7,y) for y in range(1,8)],dtype=np.int64)
def native_comb(l,k):
 a=k&7
 R=np.zeros((8,8),dtype=np.int64)
 if l>=8:
  z=cq(l)
  if not a or k&8:R[0]=z
  if a:R[a]=(1 if k&8 else -1)*z
 else:
  norm=-1 if k&8 else 1
  if k&8:R[0]=sum((I8[y] for y in range(1,8) if bt(l,y)),np.zeros(8,dtype=np.int64))
  for y in range(1,8):R[y]=I8[y] if bt(l,y) else -norm*I8[y^a]
 return R
COMBR={(l,k):native_comb(l,k) for l,k in product(L,repeat=2) if bt(l,k)}
def normal(A):return sum(h for h,a in zip(H4,A) if a&8)
# Select physical frames by an independent lexicographic scan of full raw GL.
ANCHORS={}
for a in ALL:ANCHORS.setdefault(normal(a),a)
assert len(ANCHORS)==15 and all(sum(normal(a)==n for a in ALL)==1344 for n in L)
def proj_raw(f,h):
 return COMBR[f[H4.index(h)],next(k for k in L if tuple(bt(k,x) for x in f)==tuple(int(bool(h&a)) for a in H4))]
def nt0(alpha):
 e=alpha[8]&7
 ys={y:next(z for z in range(1,8) if all(bt(y,b)==bt(z,alpha[b]) for b in (1,2,4))) for y in range(1,8)}
 B=np.vstack([cq(e)]+[(-1 if bt(e,ys[y]) else 1)*I8[ys[y]] for y in range(1,8)])
 assert all(np.array_equal(cq(x)@B,cq(alpha[x])) for x in range(8,16))
 return B
for A in ALL:
 B=ANCHORS[normal(A)];bg=mapf(B);ag=mapf(A)
 al=tuple(ag[bg.index(a)] for a in range(16))
 J=nt0(al)
 # In all 20160 chart changes the native operators conjugate literally.
 for h in HS:assert np.array_equal(proj_raw(B,h)@J,J@proj_raw(A,h))
print('All 20160 original character chart pullbacks normalize with literal natural operator conjugation.',flush=True)
def wordcuts(l,kind):
 if l<8:
  J=I8;O=[y for y in range(8) if bt(l,y)]
 else:
  J=I8.copy();J[0]=cq(l);O=[0]
 Z=exact_inverse(J).T
 if kind=='comb':G=J;A=Z;Y=O
 if kind=='or':
  G=np.kron(J,J);A=np.kron(Z,Z)
  Y=[8*a+b for a,b in product(range(8),repeat=2) if a in O or b in O]
 if kind=='quota':
  G=compound(J,3);A=compound(Z,3)
  Y=[i for i,J0 in enumerate(WP3) if sum(u in O for u in J0)>=(2 if l<8 else 1)]
 assert np.array_equal(G@A.T,eye(len(G)))
 return G[Y],A[sorted(set(range(len(G)))-set(Y))]
CUTS={kind:{l:wordcuts(l,kind) for l in L} for kind in ('comb','or','quota')}
def derived(R,x,kind):
 if kind=='comb':return R
 if kind=='or':return eye(64)-np.kron(I8-R,I8-R)
 U=rr(I8-R,8)[0];W=rr(R,8)[0];B=np.vstack((U,W));n=len(U)
 G=compound(B,3)%3;ii=inv(G)
 sel=[sum(i>=n for i in t)>=(1 if x&8 else 2) for t in WP3]
 return ((ii*sel)@G)%3
def prep(label,raw,rrs,dual,alias):
 X={j:v[dual] for j,v in raw.items()};A={j:v[1-dual] for j,v in raw.items()};d=X[1].shape[1]
 R={j:(eye(d)-Q.T if dual else Q)%3 for j,Q in rrs.items()}
 for h in HS:
  Q=R[h]; assert not np.any((Q@Q-Q)%3)
  assert not np.any((X[h]@Q-X[h])%3) and not np.any(Q@A[h].T%3)
  for j in HS:assert not np.any((Q@R[j]-R[j]@Q)%3)
  for l in L:
   if not l&h:assert not np.any(X[l]@Q@A[l].T%3)
 head=X[1];m=len(head)
 neg=rr(eye(d)-R[1],d)[0];n=len(neg)
 U=inv(np.vstack((neg,head)))
 C=U[:,:n];D=U[:,n:]
 N2=neg@R[2]@C%3;N4=neg@R[4]@C%3
 X2=head@R[2]@D%3;X4=head@R[4]@D%3
 ints={}
 for l in [1,3,5]:
  P=X[l]
  u=null((P@A[14].T).T,len(P))@P%3
  ints[l]=u
 return dict(label=label,dual=dual,alias=alias,d=d,n=n,m=m,C=C,head=head,N2=N2,N4=N4,X2=X2,X4=X4,intersections=ints,raw=raw,
  carries={l:(X[l]@C)%3 for l in L if not l&1},tests={l:(A[l]@head.T)%3 for l in L if not l&1})
def grap(F,grade,s,alias):
 g=mapf(F); T=G1 if grade==1 else G2
 R=local_rets(g,{15} if grade==1 else {13,14,15})
 if grade==2:R={j:I6-compound(I4-X,2) for j,X in R.items()}
 return prep('G'+str(grade),{l:T[g[l]] for l in L},R,s,alias)
TARGET=grap((15,5,9,14),1,0,24)
assert TARGET['m']==4 and len(TARGET['intersections'][1])==1
assert all(len(TARGET['intersections'][h])==0 for h in (3,5))
assert mapf((15,5,9,14))[14]==2 and mapf((15,5,9,14))[3]==10 and mapf((15,5,9,14))[5]==6
def families():
 for kind in ('comb','or','quota'):
  for F in ANCHORS.values():
   g=mapf(F);marks={l:CUTS[kind][g[l]] for l in L}
   R={j:derived(proj_raw(F,j),g[j],kind) for j in HS}
   for sign in (0,1):yield prep(kind,marks,R,sign,1344)
 for grade in (1,2):
  reps,alias=graph_reps(grade)
  assert len(reps)*alias==20160
  for F in reps:
   for dual in (0,1):yield grap(F,grade,dual,alias)
 # Use precisely the ORIGINAL primal coordinate masks and their true duals.
 maskgroups={0:[set()],32764:[set(P) for P in combinations(L,2)],32760:[set((a,b,a^b)) for a,b in combinations(L,2) if a^b>b]}
 for mask,J in maskgroups.items():
  expected={0:1,32764:105,32760:35}[mask]
  assert len(J)==expected
  for M in J:
   occupied=set() if mask==0 else set(L)-M
   D=eye(1)
   marks={l:(D,D[:0]) if l in occupied else (D[:0],D) for l in L}
   for sign in (0,1):yield prep('C'+str(mask),marks,{h:D*(h in occupied) for h in HS},sign,20160//expected)
trace=Counter();sums=Counter()
for A in families():
 fam=A['label'];sg=A['dual'];A14=A['intersections'];lc='coord' if fam.startswith('C') else fam
 trace[lc,'charts']+=1
 for l in (1,3,5):sums[fam,sg,l]+=len(A14[l])*A['alias']
 I3=A14[3];I5=A14[5]
 if not len(I3) and not len(I5):continue
 trace[lc,'relevant']+=1
 N=screen(A,TARGET)
 if not len(N):continue
 trace[lc,'port']+=1
 for l in (3,5):
  U=A14[l]@A['C']%3
  for M in N:
   assert not np.any(U@M%3),(fam,l)
assert trace=={
 ('comb','charts'):30,('comb','relevant'):20,
 ('or','charts'):30,('or','relevant'):30,('quota','charts'):30,('quota','relevant'):30,
 ('G1','charts'):1680,('G1','relevant'):916,('G1','port'):24,
 ('G2','charts'):3360,('G2','relevant'):2740,('coord','charts'):282,('coord','relevant'):122}
W={'comb':(754520,8),'or':(1249280,64),'quota':(920500,56),'G1':(3995740,4),'G2':(4630080,6),
  'C0':(325551,1),'C32760':(36120,1),'C32764':(254625,1)}
assert sum(x for x,d in W.values())==12166416
V=[]
for f in W:
 for sg in (0,1):
  assert sums[f,sg,1]==sums[f,sg,3]==sums[f,sg,5]
for l in (1,3,5):
 V.append(sum((Fraction(a*sum(sums[f,sg,l] for sg in (0,1)),2*20160*d*12166416) for f,(a,d) in W.items()),Fraction()))
assert V==[Fraction(1,4)]*3
print('Physical chart inventory and all raw relevant ports:',dict(trace),flush=True)
print('Independent raw equal field ranks per template and true sign:',dict(sums),flush=True)
print('Exact common normalized original rank:',V[0],flush=True)
