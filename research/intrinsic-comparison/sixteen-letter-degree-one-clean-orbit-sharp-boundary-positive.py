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
DATA=[{"rep":[1,2,4,8],"n4":[[50,68,-1],[54,80,-1],[54,81,1],[56,6,-1],[60,17,1],[60,18,-1]]},{"rep":[1,2,4,10],"n4":[[50,68,-1],[54,6,-1],[56,17,1],[56,18,-1],[60,80,-1],[60,81,1]]},{"rep":[1,2,4,11],"n4":[[50,6,1],[54,17,-1],[54,18,1],[56,68,1],[59,68,1],[60,80,1],[60,81,-1],[63,80,1],[63,81,-1]]},{"rep":[1,2,4,13],"n4":[[50,80,1],[50,81,-1],[51,80,1],[51,81,-1],[54,6,1],[55,6,1],[56,68,1],[59,68,1],[60,17,1],[60,18,-1],[63,17,1],[63,18,-1]]},{"rep":[1,2,4,15],"n4":[[50,6,1],[51,6,1],[54,68,-1],[55,68,-1],[56,80,-1],[56,81,1],[59,80,-1],[59,81,1],[60,17,1],[60,18,-1],[63,17,1],[63,18,-1]]},{"rep":[1,3,4,8],"n4":[[18,93,-1],[22,76,1],[24,36,-1],[24,38,1],[25,36,-1],[25,38,1],[26,36,-1],[26,38,1],[28,49,-1],[28,50,1],[29,49,-1],[29,50,1],[30,49,-1],[30,50,1]]},{"rep":[1,3,4,9],"n4":[[18,36,-1],[18,38,1],[22,49,-1],[22,50,1],[24,76,-1],[25,76,-1],[26,76,-1],[27,76,-1],[28,93,1],[29,93,1],[30,93,1],[31,93,1]]},{"rep":[1,3,4,11],"n4":[[18,76,1],[22,36,-1],[22,38,1],[24,93,1],[25,93,1],[26,93,1],[28,49,-1],[28,50,1],[29,49,-1],[29,50,1],[30,49,-1],[30,50,1]]},{"rep":[1,3,4,12],"n4":[[18,76,-1],[19,76,-1],[22,49,1],[22,50,-1],[23,49,1],[23,50,-1],[24,93,1],[25,93,1],[26,93,1],[27,93,1],[28,36,1],[28,38,-1],[29,36,1],[29,38,-1],[30,36,1],[30,38,-1],[31,36,1],[31,38,-1]]},{"rep":[1,3,4,13],"n4":[[18,49,1],[18,50,-1],[19,49,1],[19,50,-1],[22,36,-1],[22,38,1],[23,36,-1],[23,38,1],[24,93,1],[25,93,1],[26,93,1],[28,76,-1],[29,76,-1],[30,76,-1]]},{"rep":[1,3,4,15],"n4":[[18,76,-1],[19,76,-1],[22,36,-1],[22,38,1],[23,36,-1],[23,38,1],[24,93,-1],[25,93,-1],[26,93,-1],[27,93,-1],[28,49,1],[28,50,-1],[29,49,1],[29,50,-1],[30,49,1],[30,50,-1],[31,49,1],[31,50,-1]]},{"rep":[1,3,12,4],"n4":[[35,2,-1],[35,3,1],[35,81,1],[36,17,1],[36,20,1],[37,16,1],[37,21,1],[38,18,1],[38,22,1],[39,17,1],[39,21,1],[39,23,1],[39,81,1],[40,81,-1],[41,81,-1],[44,85,-1],[45,85,-1],[48,21,1],[49,20,1],[50,22,1],[51,6,-1],[51,7,1],[51,20,1],[51,64,1],[52,17,1],[53,16,1],[54,18,1],[55,17,1],[55,19,-1],[55,64,1],[56,68,-1],[57,68,-1],[60,64,-1],[61,64,-1],[77,20,-1],[77,21,1],[77,28,-1],[77,29,1],[78,30,-1],[79,20,-1],[79,22,1],[79,29,1],[79,31,-1],[92,16,-1],[92,17,1],[92,24,-1],[92,25,1],[94,26,1],[95,17,1],[95,18,-1],[95,24,-1],[95,27,1]]},{"rep":[1,3,12,7],"n4":[[35,6,1],[35,7,-1],[35,81,1],[36,17,-1],[37,16,-1],[38,18,-1],[39,16,-1],[39,19,-1],[39,81,-1],[40,81,-1],[41,81,-1],[44,85,1],[45,85,1],[48,21,1],[49,20,1],[50,22,1],[51,2,-1],[51,3,1],[51,21,1],[51,64,-1],[55,23,-1],[55,64,1],[56,68,1],[57,68,1],[60,64,-1],[61,64,-1],[77,20,-1],[77,21,1],[77,28,-1],[77,29,1],[78,22,-1],[78,30,-1],[79,20,-1],[79,22,1],[79,29,1],[79,31,-1],[92,16,1],[92,17,-1],[92,24,1],[92,25,-1],[94,18,-1],[94,26,-1],[95,17,-1],[95,18,1],[95,24,1],[95,27,-1]]},{"rep":[1,6,10,2],"n4":[[35,5,-1],[35,7,1],[39,64,-1],[40,1,-1],[40,3,1],[51,22,-1],[51,23,1],[55,68,-1],[56,18,1],[56,19,-1],[88,13,-1],[88,15,1],[91,13,-1],[91,15,1],[92,30,-1],[92,31,1],[95,30,-1],[95,31,1]]},{"rep":[1,6,10,3],"n4":[[35,18,-1],[35,19,1],[39,1,1],[39,3,-1],[40,64,-1],[41,64,-1],[42,64,-1],[43,64,-1],[51,5,-1],[51,7,1],[55,13,-1],[55,15,1],[56,68,1],[57,68,1],[58,68,1],[59,68,1],[88,22,1],[88,23,-1],[89,22,1],[89,23,-1],[90,22,1],[90,23,-1],[92,30,-1],[92,31,1],[93,30,-1],[93,31,1],[94,30,-1],[94,31,1]]},{"rep":[1,6,10,8],"n4":[[33,1,1],[33,3,-1],[34,1,1],[34,3,-1],[37,5,1],[37,7,-1],[38,5,1],[38,7,-1],[40,64,-1],[49,18,-1],[49,19,1],[50,18,-1],[50,19,1],[53,22,-1],[53,23,1],[54,22,-1],[54,23,1],[56,13,-1],[56,15,1],[88,30,-1],[88,31,1],[89,30,-1],[89,31,1],[90,30,-1],[90,31,1],[92,68,-1],[93,68,-1],[94,68,-1]]},{"rep":[1,6,10,9],"n4":[[33,1,-1],[33,3,1],[34,1,-1],[34,3,1],[37,64,-1],[38,64,-1],[40,13,-1],[40,15,1],[41,13,-1],[41,15,1],[42,13,-1],[42,15,1],[43,13,-1],[43,15,1],[49,18,1],[49,19,-1],[50,18,1],[50,19,-1],[53,68,1],[54,68,1],[56,5,1],[56,7,-1],[57,5,1],[57,7,-1],[58,5,1],[58,7,-1],[59,5,1],[59,7,-1],[88,22,-1],[88,23,1],[91,22,-1],[91,23,1],[92,30,1],[92,31,-1],[95,30,1],[95,31,-1]]},{"rep":[1,6,10,14],"n4":[[33,1,-1],[33,3,1],[34,1,-1],[34,3,1],[37,5,-1],[37,7,1],[38,5,-1],[38,7,1],[40,30,1],[40,31,-1],[49,18,-1],[49,19,1],[50,18,-1],[50,19,1],[53,22,-1],[53,23,1],[54,22,-1],[54,23,1],[56,13,1],[56,15,-1],[88,68,1],[89,68,1],[90,68,1],[92,64,-1],[93,64,-1],[94,64,-1]]},{"rep":[1,6,10,15],"n4":[[33,22,-1],[33,23,1],[34,22,-1],[34,23,1],[37,1,-1],[37,3,1],[38,1,-1],[38,3,1],[40,68,1],[41,68,1],[42,68,1],[43,68,1],[49,5,-1],[49,7,1],[50,5,-1],[50,7,1],[53,18,-1],[53,19,1],[54,18,-1],[54,19,1],[56,64,-1],[57,64,-1],[58,64,-1],[59,64,-1],[88,13,1],[88,15,-1],[91,13,1],[91,15,-1],[92,30,-1],[92,31,1],[95,30,-1],[95,31,1]]},{"rep":[1,7,2,8],"n4":[]},{"rep":[1,7,2,9],"n4":[]},{"rep":[1,7,2,11],"n4":[]},{"rep":[1,7,2,15],"n4":[]},{"rep":[1,7,8,2],"n4":[[36,20,-1],[37,21,-1],[38,22,-1],[39,20,-1],[48,16,1],[49,17,1],[50,18,1],[51,7,-1],[51,16,1],[51,64,1],[51,81,1],[51,82,-1],[55,19,-1],[55,64,1],[55,81,1],[55,82,-1],[56,68,-1],[56,85,-1],[56,86,1],[58,68,-1],[58,85,-1],[58,86,1],[60,64,-1],[60,81,-1],[60,82,1],[62,64,-1],[62,81,-1],[62,82,1],[74,16,-1],[74,18,1],[74,20,1],[74,22,-1],[74,28,-1],[74,30,1],[75,16,-1],[75,21,1],[75,22,-1],[75,28,-1],[75,31,1],[77,29,1],[78,24,-1],[78,26,1],[79,24,-1],[79,27,1],[88,16,-1],[88,17,-1],[88,18,1],[88,20,1],[88,22,-1],[88,24,-1],[88,26,1],[89,17,-1],[90,17,-1],[91,16,-1],[91,22,-1],[91,26,1],[91,27,-1],[92,25,1],[92,28,-1],[92,30,1],[93,25,1],[94,25,1],[95,25,1],[95,30,1],[95,31,-1]]},{"rep":[1,7,10,3],"n4":[[19,1,1],[19,3,-1],[24,76,-1],[25,76,-1],[28,93,1],[28,94,-1],[29,93,1],[29,94,-1],[35,85,1],[35,86,-1],[40,50,1],[40,51,-1],[41,50,1],[41,51,-1],[43,50,1],[43,51,-1],[44,64,-1],[45,64,-1],[47,64,-1]]},{"rep":[1,7,10,8],"n4":[[17,1,-1],[17,3,1],[18,1,-1],[18,3,1],[24,64,1],[25,64,1],[28,76,1],[29,76,1],[33,85,1],[33,86,-1],[34,85,1],[34,86,-1],[40,93,1],[40,94,-1],[42,93,1],[42,94,-1],[44,50,1],[44,51,-1],[46,50,1],[46,51,-1]]},{"rep":[1,7,10,9],"n4":[[17,1,-1],[17,3,1],[18,1,-1],[18,3,1],[24,64,1],[26,64,1],[27,64,1],[28,93,-1],[28,94,1],[30,93,-1],[30,94,1],[31,93,-1],[31,94,1],[33,50,-1],[33,51,1],[34,50,-1],[34,51,1],[40,76,1],[41,76,1],[43,76,1],[44,85,-1],[44,86,1],[45,85,-1],[45,86,1],[47,85,-1],[47,86,1]]},{"rep":[1,7,10,14],"n4":[[17,50,-1],[17,51,1],[18,50,-1],[18,51,1],[24,64,-1],[26,64,-1],[27,64,-1],[28,76,1],[30,76,1],[31,76,1],[33,1,1],[33,3,-1],[34,1,1],[34,3,-1],[40,85,1],[40,86,-1],[41,85,1],[41,86,-1],[43,85,1],[43,86,-1],[44,93,-1],[44,94,1],[45,93,-1],[45,94,1],[47,93,-1],[47,94,1]]},{"rep":[1,7,10,15],"n4":[[17,64,1],[18,64,1],[24,1,1],[24,3,-1],[25,1,1],[25,3,-1],[28,50,1],[28,51,-1],[29,50,1],[29,51,-1],[33,85,1],[33,86,-1],[34,85,1],[34,86,-1],[40,93,1],[40,94,-1],[42,93,1],[42,94,-1],[44,76,-1],[46,76,-1]]},{"rep":[1,15,2,4],"n4":[[17,13,-1],[19,13,-1],[21,62,1],[21,63,-1],[23,62,1],[23,63,-1],[24,44,1],[24,45,-1],[25,44,1],[25,45,-1],[80,50,1],[80,51,-1],[83,50,1],[83,51,-1],[84,76,1],[87,76,1],[88,36,-1],[88,37,1],[89,36,-1],[89,37,1]]},{"rep":[1,15,2,5],"n4":[[17,44,1],[17,45,-1],[19,44,1],[19,45,-1],[21,36,1],[21,37,-1],[23,36,1],[23,37,-1],[24,50,1],[24,51,-1],[25,50,1],[25,51,-1],[26,50,1],[26,51,-1],[27,50,1],[27,51,-1],[80,13,-1],[82,13,-1],[84,62,1],[84,63,-1],[86,62,1],[86,63,-1],[88,76,-1],[89,76,-1],[90,76,-1],[91,76,-1]]},{"rep":[1,15,2,7],"n4":[[17,50,-1],[17,51,1],[18,50,-1],[18,51,1],[21,62,1],[21,63,-1],[22,62,1],[22,63,-1],[24,44,1],[24,45,-1],[25,44,1],[25,45,-1],[80,13,1],[82,13,1],[84,76,1],[86,76,1],[88,36,-1],[88,37,1],[89,36,-1],[89,37,1]]},{"rep":[3,4,9,1],"n4":[[23,45,1],[23,47,-1],[25,76,1],[25,77,-1],[27,76,1],[27,77,-1],[55,68,-1],[55,69,1],[57,4,1],[57,7,-1],[85,37,1],[85,39,-1],[89,12,-1],[89,15,1],[91,12,-1],[91,15,1]]},{"rep":[3,4,9,5],"n4":[[23,68,-1],[23,69,1],[25,76,-1],[25,77,1],[27,76,-1],[27,77,1],[55,37,-1],[55,39,1],[57,45,-1],[57,47,1],[85,4,1],[85,7,-1],[89,12,1],[89,15,-1],[91,12,1],[91,15,-1]]},{"rep":[3,4,9,11],"n4":[[20,68,1],[20,69,-1],[21,68,1],[21,69,-1],[25,45,-1],[25,47,1],[27,45,-1],[27,47,1],[52,4,-1],[52,7,1],[53,4,-1],[53,7,1],[56,37,-1],[56,39,1],[59,37,-1],[59,39,1],[84,76,-1],[84,77,1],[87,76,-1],[87,77,1],[89,12,1],[89,15,-1],[91,12,1],[91,15,-1]]},{"rep":[3,4,9,15],"n4":[[20,12,-1],[20,15,1],[21,12,-1],[21,15,1],[25,68,-1],[25,69,1],[27,68,-1],[27,69,1],[52,76,1],[52,77,-1],[53,76,1],[53,77,-1],[56,37,-1],[56,39,1],[59,37,-1],[59,39,1],[84,4,-1],[84,7,1],[87,4,-1],[87,7,1],[89,45,1],[89,47,-1],[91,45,1],[91,47,-1]]},{"rep":[3,5,9,1],"n4":[[4,56,-1],[5,59,-1],[6,58,-1],[7,56,-1],[16,48,-1],[17,49,-1],[18,50,-1],[19,50,-1],[68,52,1],[69,52,1],[70,54,1],[71,53,1],[80,60,-1],[81,62,-1],[82,62,-1],[83,63,-1]]},{"rep":[3,5,9,2],"n4":[[4,50,-1],[5,49,-1],[6,48,-1],[7,50,-1],[16,54,1],[17,53,1],[18,52,1],[19,52,1],[68,57,-1],[69,57,-1],[70,56,1],[70,57,-1],[70,58,-1],[71,56,1],[71,57,-1],[71,59,-1],[80,60,-1],[80,61,1],[80,62,1],[81,61,1],[82,61,1],[83,61,1],[83,62,1],[83,63,-1]]},{"rep":[3,5,9,7],"n4":[[4,50,1],[5,49,1],[6,48,1],[7,50,1],[16,54,1],[17,53,1],[18,52,1],[19,52,1],[68,57,1],[69,57,1],[70,56,-1],[70,57,1],[70,58,1],[71,56,-1],[71,57,1],[71,59,1],[80,60,1],[80,61,1],[80,62,-1],[81,61,1],[82,61,1],[83,61,1],[83,62,-1],[83,63,1]]},{"rep":[3,15,5,1],"n4":[]},{"rep":[3,15,5,7],"n4":[]}]

DATA.append({"rep":[1,2,4,9],"n4":[[50,6,1],[54,17,-1],[54,18,1],[56,68,1],[59,68,1],[60,80,1],[60,81,-1],[63,80,1],[63,81,-1]]})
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
assert len(DATA)==42 and len(aliases[(1,2,4,9)])==24 and len({tuple(r['rep']) for r in DATA})==42 and sum(len(aliases[tuple(r['rep'])]) for r in DATA)==564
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
CA=[0,0];count=0;dets=0;idempot=comm=0;hist=Counter()
for record in DATA:
 F=tuple(record['rep']);As,n=packet_data[F];assert not n
 forged=[q1_clean(A) for A in As]
 R1=dblock([u[0] for u in forged])
 W=[g for P in forged for g in P[1]]
 RR=[Q for P in forged for Q in P[2]]
 R2=dblock([p[2] for p in RR]);R4=dblock([p[4] for p in RR])
 s=set()
 for i,j,x in record['n4']:
  assert (i,j) not in s and i in range(96) and j in range(96) and int(x)==x and x
  s.add((i,j));R4[i,j]+=x
 D=[4]*24
 for sg in (0,1):
  R=[IDENT-Q.T if sg else Q for Q in (R1,R2,R4)]
  P={l:[(Ann if sg else Pos)[g[l]] for g in W] for l in L}
  M={l:sumembed(U,D) for l,U in P.items()}
  A={l:sumembed([(Pos if sg else Ann)[g[l]] for g in W],D) for l in L}
  for i,(h,Q) in enumerate(zip((1,2,4),R)):
   assert np.array_equal(Q@Q,Q);idempot+=1
   for J in R[:i]:assert np.array_equal(Q@J,J@Q);comm+=1
   assert not np.any(Q@A[h].T) and np.array_equal(M[h]@Q,M[h])
   for l in L:
    if l&h:continue
    assert not np.any(M[l]@Q@A[l].T);CA[sg]+=len(M[l])*len(A[l])
   for l in (3,5,7) if i==0 else [5] if i==2 else []:
    Y=cleancoords(P[h]);B=M[l]@Q
    C=B[:,Y[0]]@Y[1]
    assert np.array_equal(C@M[h],B) and C.shape==(len(M[h]),len(M[h]))
    assert abs(unitdet(C))==1;dets+=1
    hist[sg,h,l,len(C)]+=1
 count+=len(aliases[F])
assert count==564 and (dets,idempot,comm)==(336,252,252)
print('all 42 decorated clean witnesses raw accepted; 564 H packets, 336 exact det ±1, 252 each idempotences/commutators, carry tests',CA)
print('unit rank controls by literal sign/head/partner',sorted(hist.items()))
from fractions import Fraction
WG=Fraction(3995740,12166416);lam=WG/6720
for sg in (0,1):
 charge=np.array([0,0])
 for b,n in ((14,2),(2,2),(4,1),(6,1),(12,1)):
  for l in (1,3,5,7):
   s={l,b}
   if sg==0:s=set(L)-s
   delta=int(5 in s)-int(4 in s)
   charge[0 if 2 in s else 1]+=n*delta
 assert tuple(charge)==((-1,-2) if sg==0 else (2,1))
print('exact charge coefficient in remaining G1 signs: (-1,-2), (+2,+1); remaining original scalar signs opposite; lambda=',lam)
