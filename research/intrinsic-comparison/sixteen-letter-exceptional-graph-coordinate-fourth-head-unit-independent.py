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
TOTAL=[0,0];NC=0;DETS=Counter();RAW=set()
for b,c,d in it.permutations(L,3):
 span=set(lmap((b,c,d,0)))
 if len(span)!=8:continue
 rem=set(L)-span
 while rem:
  a=min(rem);q=(a,a^b,a^c,a^b^c);rem.difference_update(q)
  W=frame_orbit(lmap((a,b,c,d)));assert not RAW.intersection(W);RAW.update(W)
  RR=[rets(g) for g in W];B0=packet(W,RR)
  if not B0:continue
  Q=augmented(W,RR,B0);NC+=1
  assert np.array_equal(Q[1],dblock([*[x[2] for x in RR],np.zeros((4,4),dtype=np.int64),*[A[2] for A in AUX]]))
  Ds=[4,4,4,4]+[1]*28
  for sg in (0,1):
   Rs=[I44-B.T if sg else B for B in Q]
   for j,(h,opn) in enumerate(zip(HEADS,Rs)):
    assert np.array_equal(opn@opn,opn)
    for T in Rs[:j]:assert np.array_equal(opn@T,T@opn)
    U,A=actual_marks(W,h,sg);X=sumembed(U,Ds);Ax=sumembed(A,Ds)
    assert np.array_equal(X@opn,X) and not np.any(opn@Ax.T)
    for l in L:
     if l&h:continue
     Y,Z=actual_marks(W,l,sg);Y=sumembed(Y,Ds);Z=sumembed(Z,Ds)
     assert not np.any(Y@opn@Z.T);TOTAL[sg]+=len(Y)*len(Z)
    for l in ((3,5,7) if j==0 else [3] if j==1 else [5]):
     Y,_=actual_marks(W,l,sg)
     M,r=comparison(Y,U,opn,Ds)
     if j!=1:
      assert M.shape==((24,24) if sg else (20,20)) and abs(bdet(M.tolist()))==1
      DETS[sg,h,l,int(bdet(M.tolist()))]+=1
     else:assert M.shape==((24,36) if sg else (20,8)) and r==(23 if sg else 7)
assert NC==24 and TOTAL==[214560,214560] and len(RAW)==20160 and sum(DETS.values())==192
print('24 actual G1 exceptional complemented quartets, 192 integer unit determinants, carries per sign:',TOTAL)
print('Primitive actual q4 additional/total ranks6/9; q2/P3 unchanged natural and rectangular: 20→8 rank7 and 24→36 rank23.')
WG=Fraction(3995740,12166416);WC=Fraction(254625,12166416)
GRAPH_ONE=WG/(20160*2*4);USED=24*GRAPH_ONE
MASS=WC/(2*105)
Census=Counter(mask for u in MASKS for mask in (u,frozenset(LSET-u)))
assert Counter(Census.values())=={1:24,2:16}
# Identical physical mask {a,14} is consumed once by the sparse primary and
# again by the MIRROR of the dense auxiliary; the converse holds in dense sign.
assert all(Census[m]==2 and Census[frozenset(LSET-m)]==2 for m in (frozenset((a,14)) for a in COORD))
assert all(Census[m]==2 and Census[frozenset(LSET-m)]==2 for m in (frozenset((a,2)) for a in COORD))
assert all(Census[m]==1 and Census[frozenset(LSET-m)]==1 for m in (frozenset((a,b)) for a in COORD for b in (4,6,12)))
assert MASS/USED==Fraction(58200,28541) and (MASS-2*USED)/MASS==Fraction(559,29100)
masks=set(frozenset(A) for A in it.combinations(L,2))
alls=masks|{frozenset(LSET-m) for m in masks}
assert set(Census)<=alls
Res={s:MASS-Census[s]*USED for s in alls}
assert all(x>0 for x in Res.values())
# On every original scalar shear orbit on signed pairs the leftover weights
# are uniform, so the common occupancy retractions remain available without
# re-aliasing any physical marks.
for m in alls:
 O={frozenset(l^(t if l&1 else 0) for l in m) for t in (0,2,4,6)}
 assert len({Res[x] for x in O})==1
print('40 signed literal masks charged:',dict(Counter(Census.values())),'after twice residual fraction:',(MASS-2*USED)/MASS)
