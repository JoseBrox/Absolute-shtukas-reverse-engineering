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

from itertools import permutations
from fractions import Fraction
I8=np.eye(8,dtype=np.int64)
FRAME=(3,5,12,11);g0=lmap(FRAME)
Pa=rets(g0)
W=np.array([[1,-1,0,0],[1,0,-1,0],[0,0,1,-1],[-1,1,0,1]],dtype=np.int64)
U=np.array([[1,0,1,1],[1,1,0,0],[1,1,1,0],[1,1,1,1]],dtype=np.int64)
assert np.array_equal(W@U.T,E) and np.array_equal(U.T@W,E)
for i,h in enumerate((1,2,4)):assert np.array_equal(np.outer(U[i],W[i]),Pa[h])
C1=np.array([[0,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,-1,1]],dtype=np.int64)
C4=np.array([[0,1,0,-1],[-1,0,0,0],[0,0,0,0],[0,0,0,1]],dtype=np.int64)
N1=U.T@C1@U;N4=U.T@C4@U
assert N1.tolist()==[[0,0,1,1],[0,0,1,1],[-1,-1,0,1],[0,0,0,1]]
assert N4.tolist()==[[0,1,-1,-1],[0,1,0,0],[1,1,0,0],[1,1,0,0]]
D1=np.delete(np.delete(C1,0,axis=0),0,axis=1);D4=C4[np.ix_((0,1,3),(0,1,3))]
assert bdet(D1)==bdet(D4)==1
# Natural-coordinate rank control for the two invariant summands; the
# same ranks for arbitrary same-chart q2 follow from its fixed images/carry.
Rpr=(W@Pa[2]@U.T)[1:,1:]
Rdu=(U@(E-Pa[2].T)@W.T)[1:,1:]
assert Matrix(Rpr.tolist()).rank()==1 and Matrix(Rdu.tolist()).rank()==2
def pair(p,N=None):
 S=dblock([p,E-p.T])
 if N is not None:S[:4,4:]=N
 return S
Q1A=pair(Pa[1],N1);Q4A=pair(Pa[4],N4)
def marks(g,l,sg):
 X=(Pos[g[l]],Ann[g[l]])
 return [X[sg],X[1-sg]]
def cmp(g,Q,h,l,sg):
 p=marks(g,l,sg);x=marks(g,h,sg)
 return comparison(p,x,Q,[4,4])
def headmark_and_carries(g,heads,sg):
 marks_checked=[]
 for (h,Q) in heads:
  assert np.array_equal(Q@Q,Q)
  X=sumembed(marks(g,h,sg),[4,4]);A=sumembed(marks(g,h,1-sg),[4,4])
  assert np.array_equal(X@Q,X) and not np.any(Q@A.T)
  k=0
  for l in L:
   if l&h:continue
   Z=sumembed(marks(g,l,sg),[4,4]);T=sumembed(marks(g,l,1-sg),[4,4])
   assert not np.any(Z@Q@T.T)
   k+=len(Z)*len(T)
  marks_checked.append(k)
 return marks_checked
print('Literal canonical chart',FRAME)
for sg in (0,1):
 q1,q2,q4=[I8-M.T if sg else M for M in (Q1A,pair(Pa[2]),Q4A)]
 assert np.array_equal(q1@q4,q4@q1) and np.any(q1@q2-q2@q1)
 cc=headmark_and_carries(g0,[(1,q1),(2,q2),(4,q4)],sg)
 assert cc==[112,112,112]
 out=[]
 for Q,h,l in ((q1,1,3),(q1,1,5),(q4,4,5),(q2,2,3)):
  A,r=cmp(g0,Q,h,l,sg);assert A.shape==(4,4) and r==4
  t=int(A.det());assert abs(t)==1
  out.append((h,l,t))
 print('whole literal determinant controls sign',sg,out)
 # Exact independent snapshot of the q2 eigenrank mismatch with multiple signs.
 x1=Pos[g0[1]][0];x2=Pos[g0[2]][0]
 assert any(abs(v@x2)==1 for v in Ann[g0[1]]) and not np.array_equal(x1,x2)
 assert not np.any(Pa[1]@Pa[2]) and not np.any(Pa[2]@Pa[1])
 assert len(Pos[g0[5]])==4 and not len(Ann[g0[5]])
def allframes():
 for b,c,d in permutations(L,3):
  span=set(lmap((b,c,d,0)))
  if len(span)<8:continue
  for a in set(L)-span:yield(a,b,c,d)
def labels(fn):
 return lmap(tuple(fn[v] for v in (1,2,4,8)))
def chart_type(g):
 return (g[1],g[4],tuple(g.index(u)&1 for u in V),tuple(g.index(u)&4 for u in V))
G=[{0:0,**dict(zip((1,2,4,8),p))} for p in permutations((1,2,4,8))]
GROUP=[labels(fun) for fun in G]
transport={}
for fun,L0 in zip(G,GROUP):
 g=tuple(L0[u] for u in g0);k=chart_type(g)
 J=np.array([VR[fun[u]] for u in (1,2,4,8)],dtype=np.int64);JJ=dblock([J,J])
 assert k not in transport
 transport[k]= (J,JJ)
assert len(transport)==24
def canon(F):return min(tuple(g[u] for u in F) for g in GROUP)
ALL=set(allframes());assert len(ALL)==20160 and len({canon(f) for f in ALL})==840
menu=Counter();classes=Counter();rawCounts=[]
for A in sorted(ALL):
 g=lmap(A)
 if g[5]!=15 or g[1] not in Root or g[4] not in Root:continue
 if set(Root[g[1]][:2])&set(Root[g[4]][:2]):continue
 if any(sum(bool(g.index(v)&h) for v in V) not in (2,3) for h in (1,4)):continue
 assert chart_type(g) in transport
 J,JJ=transport[chart_type(g)]
 q1,q4=[JJ.T@M@JJ for M in (Q1A,Q4A)]
 E0=rets(g);q2=pair(E0[2])
 assert np.array_equal(q1[:4,:4],E0[1]) and np.array_equal(q4[:4,:4],E0[4])
 flags=[]
 for sg in (0,1):
  R1,R2,R4=[I8-M.T if sg else M for M in (q1,q2,q4)]
  assert np.array_equal(R1@R4,R4@R1)
  checked=headmark_and_carries(g,[(1,R1),(2,R2),(4,R4)],sg);assert checked==[112,112,112]
  for Q,h in ((R1,1),(R4,4)):
   M,r=cmp(g,Q,h,5,sg);assert M.shape==(4,4) and r==4 and abs(int(M.det()))==1
  a,s=cmp(g,R1,1,3,sg);b,t=cmp(g,R2,2,3,sg)
  assert a.shape==(4,4) and b.shape==(4,4)
  f=(s==4,t==4);flags.append(f)
 assert flags[0]==flags[1]
 # The third menu option preserves the literal q2/P3 unit trivially on
 # both full dual cuts, but lacks the active q1/P3 unit.
 assert flags[0]==(g[3] in Root, (g[2] in Root)==(g[3] in Root))
 key=(g[2] in Root,g[3] in Root,flags[0]);menu[key]+=1;classes[key]+=int(canon(A)==A)
assert set(menu.values())=={48} and set(classes.values())=={2}
assert sum(menu.values())==144 and sum(classes.values())==6
print('actual signed 6-class menu (head2 active, P3 active, pair q1/P3 and q2/P3 units):',dict(menu))
print('exact actual decorated class counts:',dict(classes))
WG=Fraction(3995740,12166416);WO=Fraction(1249280,12166416)
Gshare=WG/(2*4*840);Oshare=WO/(2*64*15)
assert (Gshare,Oshare,Gshare/Oshare)==(Fraction(28541,583987968),Fraction(122,2281203),Fraction(28541,31232))
counts=[2*Gshare/(3*Oshare),2*Gshare/(6*Oshare),4*Gshare/(3*Oshare),4*Gshare/(6*Oshare)]
assert counts==[Fraction(28541,46848),Fraction(28541,93696),Fraction(28541,23424),Fraction(28541,46848)]
print('weights G/O, conditional channel-capacity ratios (2-menu one/both signs and 4-menu one/both signs)',Gshare/Oshare,counts)
