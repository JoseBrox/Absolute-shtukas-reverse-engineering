"""A210: verify the strict order-32 obstruction on E_(96/215).
Only exact integer arithmetic (NumPy int64; all operands small). No elliptic
field is numerically constructed. The actual field/mark identifications are
proved in CP-A36; the finite group is a superset, not an asserted full image.
"""
import numpy as np
import itertools as it
from collections import deque
from fractions import Fraction
from math import comb

M=32
GENS=((31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1),(1,0,2,1))
STEP=np.array([2,4,4,1,1,1],dtype=np.int64)
PARAMS=(Fraction(2),Fraction(96,215),Fraction(119,215),Fraction(3),Fraction(5),Fraction(7))
PLACES={3:(Fraction(96,3440),(0,1,1,0)),5:(Fraction(215,1536),(0,1,1,-1)),7:(Fraction(119,3440),(1,0,0,1)),17:(Fraction(119,3440),(1,0,0,1)),43:(Fraction(215,1536),(0,1,1,-1))}
NORMS=[(1,-1190),(-34,1),(1,-714),(-510,1)]
TORS=[(25585,1),(-1,1),(1290,25585),(1,-1),(1,1290)]
# Four frame groups: (+,-), parity(mu)=0,1; (-,+), parity(mu)=0,1.
# Each group contains the main order-sixteen candidate and two differences.
# The first six rows give translations of size STEP; last five section generators.
WITNESSES=[[[0, 0, 16, 0, 8, 0, 16, 8, 16, 4, 4, 0, 8, 0, 0, 0, 0, 8, 0, 8, 8, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 8, 8, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], [[24, 0, 0, 0, 8, 0, 16, 8, 16, 4, 4, 0, 8, 0, 0, 12, 0, 0, 0, 8, 8, 0, 8, 0, 0, 4, 0, 8, 0, 0, 0, 0, 0, 0, 0, 12, 8, 8, 0, 8, 12, 0, 8, 8, 8, 5, 0, 0, 0, 0, 4, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], [[0, 0, 16, 0, 24, 0, 16, 8, 16, 4, 4, 0, 8, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 8, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 16, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], [[8, 0, 0, 0, 24, 0, 16, 8, 16, 4, 4, 0, 8, 0, 0, 4, 0, 8, 0, 0, 8, 0, 0, 0, 8, 4, 0, 8, 0, 0, 0, 0, 0, 0, 0, 4, 8, 8, 0, 0, 4, 0, 8, 8, 0, 5, 0, 0, 0, 0, 4, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 16, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]]

V=np.array(WITNESSES,dtype=np.int64).reshape(12,55).T
AV=V[:30].reshape(6,5,12); BV=V[30:].reshape(5,5,12)

def mul(g,h,m):
 a,b,c,d=g;e,f,u,v=h
 return ((a*e+b*u)%m,(a*f+b*v)%m,(c*e+d*u)%m,(c*f+d*v)%m)
def det(g,m):return (g[0]*g[3]-g[1]*g[2])%m
def inv(g,m):
 a,b,c,d=g;z=pow(a*d-b*c,-1,m);return tuple(z*x%m for x in (d,-b,-c,a))
def sym(g,m,twist=True):
 a,b,c,d=map(int,g);q=a*d-b*c if twist else 1
 return np.array([[q*sum(comb(4-j,s)*comb(j,i-s)*a**(4-j-s)*c**s*b**(j-i+s)*d**(i-s) for s in range(max(0,i-j),min(i,4-j)+1))%m for j in range(5)] for i in range(5)],dtype=np.int64)
def eps(g):
 a,b,c,d=g;q=det(g,8)
 return np.array([int(q%8 in (3,5)),(c//2+2*((a-1)//2)*(1-(c//2)%2))%4,(b//2+2*((d-1)//2)*(1-(b//2)%2))%4,0,0,0],dtype=np.int64)
def trans(k):
 k=k%32;assert np.all(k%STEP==0)
 return np.einsum('ijk,i->jk',AV,k//STEP)%32

def verify_global():
 # The quartic constraints are themselves cocycles; check the full mod-eight image.
 G8=[(a,b,c,d) for a,b,c,d in it.product(range(8),repeat=4) if a%2 and b%2==c%2==0 and d%4==1]
 assert len(G8)==128
 for g in G8:
  for h in G8:assert not np.any((eps(mul(g,h,8))-eps(g)-det(g,8)*eps(h))%STEP)
 # Translation subgroup exponent and conjugation by section generators.
 for i in range(6):
  assert not np.any((32//STEP[i])*AV[i]%32)
  for g in GENS:assert not np.any((sym(g,32,False)@AV[i]-AV[i])%32)
 for i in range(12):
  if i%3:assert not np.any(V[:,i]%16)
  else:
   assert not np.any(AV[:,:,i]%2)
   for j,g in enumerate(GENS):
    e=eps(g);assert np.array_equal(BV[j,:,i]%2,np.array([e[2]%2,0,0,0,e[1]%2]))
 # Breadth-first table on the elliptic group; all non-tree edges checked directly.
 I=(1,0,0,1);B={I:np.zeros((5,12),dtype=np.int64)};queue=deque([I]);edges=0;relations=0
 while queue:
  g=queue.popleft();act=sym(g,32);e=eps(g)
  for i,h in enumerate(GENS):
   gh=mul(g,h,32);c=e+det(g,32)*eps(h)-eps(gh)
   w=(B[g]+act@BV[i]-trans(c))%32
   if gh not in B:B[gh]=w;queue.append(gh)
   else:assert np.array_equal(w,B[gh]);relations+=1
   edges+=1
 assert len(B)==32768 and edges==163840 and relations==131073
 print('global vertices, generator edges, checked non-tree edges, witnesses:',len(B),edges,relations,12)
 return B

def modfrac(x,m):return x.numerator*pow(x.denominator,-1,m)%m
def vp(x,p):
 x=Fraction(x);v=0;assert x
 while x.numerator%p==0:x/=p;v+=1
 while x.denominator%p==0:x*=p;v-=1
 return v,x

def kodd(x,p,tame):
 v,u=vp(x,p);u/=vp(tame,p)[1]**v
 a=modfrac(u,p);g=next(i for i in range(2,p) if len({pow(i,j,p) for j in range(p-1)})==p-1)
 return next(j for j in range(p-1) if pow(g,j,p)==a),v

def k2(x,g):
 v,u=vp(x,2);a=modfrac(u,128);s=0 if a%4==1 else 1
 j=next(j for j in range(32) if pow(5,j,128)==(-1)**s*a%128)
 chi,c2,c5=g
 return (s*((chi-1)//2)+v*c2+j*c5)%32

def local_data(p):
 if p==2:
  gs=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]
  return (0,1,1,0), [(g,2*(a+21*b),0,1) for g,a,b in gs], np.array([[k2(x,g) for x in PARAMS] for g in gs])
 if p==0:return (1,0,0,1),[(-1,0,0,1)],np.zeros((1,6),dtype=np.int64)
 cusp,B=PLACES[p];return B,[(p,0,0,1),(1,2,0,1)],np.array([kodd(x,p,cusp) for x in PARAMS],dtype=np.int64).T

def variants(p,sgns):
 B0,gs,ks=local_data(p);seen=set()
 for frame in (0,1):
  B=mul(B0,(1,0,0,3) if frame else (1,0,0,1),64)
  G=[mul(mul(inv(B,64),g,64),B,64) for g in gs]
  # The possible quadratic splitting twist is uniquely normalized by the actual mod-four image.
  G=[tuple((-x if g[3]%4==3 else x)%64 for x in g) for g in G]
  assert all(g[3]%4==1 for g in G)
  e=np.array([eps(g) for g in G]);ch=np.array([det(g,64) for g in G]);sign=np.array([1,*sgns,1,1,1])
  for r in range(1,32,2):
   K=r*ks*sign;offsets=[]
   for i in range(6):
    opts=[o for o in range(STEP[i]) if np.all((K[:,i]+(ch-1)*o-e[:,i])%STEP[i]==0)]
    if not opts:break
    offsets.append(opts)
   if len(offsets)!=6:continue
   for o in it.product(*offsets):
    k=(K+(ch-1)[:,None]*np.array(o)[None,:])%32
    key=tuple(G)+tuple(map(tuple,k))
    if key in seen:continue
    seen.add(key)
    yield G,k,frame,r,o

def solve_many(A,b,m):
 A=np.asarray(A,dtype=np.int64).copy()%m;b=np.asarray(b,dtype=np.int64).copy()%m;n=A.shape[1];r=A.shape[0];perm=list(range(n));k=0
 while k<min(n,r):
  B=A[k:,k:];D=B&-B;D[D==0]=m;d=int(D.min())
  if d==m:break
  i,j=np.unravel_index(D.argmin(),D.shape);i+=k;j+=k
  A[[i,k]]=A[[k,i]];b[[i,k]]=b[[k,i]];A[:,[j,k]]=A[:,[k,j]];perm[j],perm[k]=perm[k],perm[j]
  z=pow(int(A[k,k])//d,-1,m//d);A[k]=A[k]*z%m;b[k]=b[k]*z%m
  q=A[k+1:,k]//d;A[k+1:]=(A[k+1:]-q[:,None]*A[k])%m;b[k+1:]=(b[k+1:]-q[:,None]*b[k])%m;k+=1
 if np.any(b[k:]):return None
 x=np.zeros((n,b.shape[1]),dtype=np.int64)
 for i in range(k-1,-1,-1):
  v=(b[i]-A[i]@x)%m;d=int(A[i,i]);
  if np.any(v%d):return None
  x[i]=v//d
 y=x.copy();y[perm]=x;return y

def h2(a,b):
 v,x=vp(a,2);w,y=vp(b,2);x=modfrac(x,8);y=modfrac(y,8)
 return (((x-1)//2)*((y-1)//2)+v*((y*y-1)//8)+w*((x*x-1)//8))%2

def cup_matrix(q):
 vals=[];n=4 if q==2 else 1 if q==0 else 2
 for c in NORMS+TORS:
  a=np.zeros((n,5),dtype=np.int64)
  for i in range(2):
   j=1+2*i
   if q==2:
    for t,b in ((0,-1),(1,2),(3,5)):a[t,j]=h2(c[i],b)
   elif q==0:a[0,j]=int(c[i]<0)
   else:
    F,I=kodd(Fraction(c[i]),q,PLACES[q][0]);a[0,j]=I;a[1,j]=F+int(q%4==3)*I
  vals.append(a.ravel()%2)
 return np.array(vals,dtype=np.int64)

def local_bits(B,q,G,K,case):
 # beta is global mod32, 2 beta mod32 is strict, and 2 beta mod64 is its global lift.
 sel=slice(3*case,3*case+3)
 D=np.vstack([sym(g,64)-np.eye(5,dtype=np.int64) for g in G]);z=[]
 for g,k in zip(G,K):
  g=tuple(x%32 for x in g);z.append((B[g]+trans(k-eps(g)))[:,sel]%32)
 z=2*np.vstack(z)%64
 x=solve_many(D,z,32);assert x is not None
 assert not np.any((D@x-z)%32)
 Q=(z-D@x)%64;assert not np.any(Q%32);Q=Q//32
 # The two auxiliary witnesses are multiples of 16: their strict classes are zero.
 # Thus their compact-support pairings vanish by ordinary global reciprocity.
 assert not np.any(z[:,1:]%32) and not np.any(x[:,1:])
 if q==2:assert not np.any(Q[10:15,:])
 out=cup_matrix(q)@Q%2
 return sum(int(a)<<i for i,a in enumerate(out.T.ravel()))

def run():
 # Independent exact dyadic nome congruence.
 n=1024;hits=[]
 for t in range(2,n,4):
  a=1+t*t+t**6;b=1+2*t+2*t**4+2*t**9
  if (t*pow(a,4,n)*pow(pow(b,4,n),-1,n)-6*pow(215,-1,n))%n==0:hits.append(t)
 assert hits==[1002] and (501-pow(5,85,512))%512==0
 # p=5 root sign: leading coefficient -1/4 of x(A4)/t^{-1/2} is +1 mod5.
 assert -pow(4,-1,5)%5==1 and pow(16,-1,5)==1
 B=verify_global()
 assert not list(variants(5,(1,1))) and not list(variants(5,(-1,-1)))
 for case in range(4):
  signs=(1,-1) if case<2 else (-1,1);par=case%2
  sets=[];counts=[]
  for q in (2,3,5,7,17,43,0):
   vals=set();count=0
   for G,K,frame,r,o in variants(q,signs):
    # The actual p=5 marked square-root identity imposes even lambda offset.
    if q==5 and (o[1]%2 or o[2]%2!=par):continue
    vals.add(local_bits(B,q,G,K,case));count+=1
   assert count>0;sets.append(vals);counts.append(count)
  S={0}
  for vals in sorted(sets,key=len):S={a^b for a in S for b in vals}
  # First witness must annihilate the five integral torsion reductions;
  # both auxiliary witnesses must pair to zero on all nine residuals.
  ans={a for a in S if a<16}
  assert ans=={3},ans
  print('case',case,'local counts',counts,'local outcome sizes',[len(s) for s in sets],'allowed residual mask',ans)
 print('All allowed cases force c1+c2; the compact-support functional is nonzero.')
if __name__=='__main__':run()
