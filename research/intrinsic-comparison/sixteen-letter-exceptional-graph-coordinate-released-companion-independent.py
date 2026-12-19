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
TOTAL=[0,0];NC=0;FIRST=None;DETS=Counter();RAW=set()
for b,c,d in it.permutations(L,3):
 span=set(lmap((b,c,d,0)))
 if len(span)!=8:continue
 rem=set(L)-span
 while rem:
  a=min(rem);q=(a,a^b,a^c,a^b^c);rem.difference_update(q)
  W=frame_orbit(lmap((a,b,c,d)));assert not RAW.intersection(W);RAW.update(W)
  RR=[rets(g) for g in W]
  Q=packet(W,RR)
  if not Q:continue
  NC+=1
  for sg in (0,1):
   Rs=[I20-S.T if sg else S for S in Q[:3]]
   assert np.array_equal(Rs[1],I20-dblock([*(P[2] for P in RR),np.zeros((4,4),dtype=np.int64)]).T if sg else dblock([*(P[2] for P in RR),np.zeros((4,4),dtype=np.int64)]))
   Ds=[4,4,4,4,1,1,1,1]
   for i,(h,opn) in enumerate(zip(HEADS,Rs)):
    assert np.array_equal(opn@opn,opn)
    for T in Rs[:i]:assert np.array_equal(opn@T,T@opn)
    P,A=signs_pair(W,h,0,sg);X=sumembed(P,Ds);Y=sumembed(A,Ds)
    assert np.array_equal(X@opn,X) and not np.any(opn@Y.T)
    for l in L:
     if l&h:continue
     Y,Z=signs_pair(W,l,0,sg);Y=sumembed(Y,Ds);Z=sumembed(Z,Ds)
     assert not np.any(Y@opn@Z.T);TOTAL[sg]+=len(Y)*len(Z)
    for l in ((3,5,7) if i==0 else [3] if i==1 else [5]):
     Y,_=signs_pair(W,l,0,sg)
     M,r=comparison(Y,P,opn,Ds)
     if i==0:
      assert M.shape==((12,12) if sg else (8,8)) and abs(int(M.det()))==1
      DETS[sg,l,int(M.det())]+=1
     else:assert M.shape==((12,16) if sg else (8,4)) and r==(12 if sg else 4)
assert NC==24 and TOTAL==[24096,24096] and len(RAW)==20160 and sum(DETS.values())==144
print('24 actual G1 exceptional mixed quartets, 144 integer unit determinants, carries per sign:',TOTAL)
print('actual q4 primitive change rank3; actual q2/P3 and q4/P5 rectangular, all nonzero Smith factors unit')
# Original independent raw rank calibrations. Weight accounting remains separate from
# the ambient (20-dimensional) local fixture.
WG=Fraction(3995740,12166416);WC=Fraction(254625,12166416)
GRAPH_ONE=WG/(20160*2*4);USED=24*GRAPH_ONE
MASS=WC/(2*105)
assert MASS/USED==Fraction(407400,199787) and (MASS-USED)/MASS==Fraction(207613,407400)
# Full original scalar orbits, with exact BigInt/Fraction signed per-mask masses.
def sigma(l,t):return l^(t if l&1 else 0)
ALL=set(L)
Cords=[(frozenset(),frozenset(ALL),Fraction(325551,12166416)/2)]
Cords += [(frozenset(A),frozenset(ALL-set(A)),MASS) for A in it.combinations(L,2)]
Cords += [(frozenset((a,b,a^b)),frozenset(ALL-{a,b,a^b}),Fraction(36120,12166416)/(2*35)) for a,b in it.combinations(L,2) if a^b>b]
SCA={mask:w for a,b,w in Cords for mask in (a,b)}
assert len(SCA)==282
used={frozenset((i,14)) for i in COORD}; used|={frozenset(ALL-m) for m in list(used)}
for m in used:SCA[m]-=USED
assert all(x>0 for x in SCA.values())
seen=set();scalarcomps=0
for mask in SCA:
 if mask in seen:continue
 ob=sorted({frozenset(sigma(l,t) for l in mask) for t in (0,2,4,6)},key=lambda m:tuple(sorted(m)))
 assert len({SCA[m] for m in ob})==1 and not seen.intersection(ob)
 seen.update(ob);n=len(ob);H=[i for i,m in enumerate(ob) if 1 in m]
 R=np.zeros((n,n),dtype=np.int64);S=np.eye(n,dtype=np.int64)
 for i in range(n):
  if i in H:R[i,i]=1
  elif len(H)!=2:R[i,H]=1
  else:R[i,H[[j for j in range(n) if j not in H].index(i)]]=1
 assert np.array_equal(R@R,R)
 for h in (2,4):
  Q=np.diag([int(h in a) for a in ob])
  assert np.array_equal(Q@R,R@Q)
 for l in L:
  if l&1:continue
  occ=[l in m for m in ob];assert len(set(occ))==1
 for l in (3,5,7):
  M=[i for i,m in enumerate(ob) if l in m];A=R[np.ix_(M,H)]
  assert A.shape==(len(H),len(H)) and abs(bdet(A))==1
  scalarcomps+=1
assert seen==set(SCA)
print('supply ratio and remaining fraction per used signed mask:',MASS/USED,(MASS-USED)/MASS)
print('remaining scalar shear-orbit literal unit controls:',scalarcomps)
