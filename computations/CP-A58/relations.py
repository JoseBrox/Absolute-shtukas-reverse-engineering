from math import comb
from itertools import product,combinations_with_replacement
from functools import lru_cache
import numpy as np
from phase import phases

def mm(g,h,m):
 a,b,c,d=g;e,f,u,v=h
 return ((a*e+b*u)%m,(a*f+b*v)%m,(c*e+d*u)%m,(c*f+d*v)%m)
def det(g):return g[0]*g[3]-g[1]*g[2]
@lru_cache(None)
def rho(g,m):
 a,b,c,d=g;q=det(g)
 return np.array([[q*sum(comb(4-j,k)*comb(j,i-k)*a**(4-j-k)*c**k*b**(j-i+k)*d**(i-k) for k in range(max(0,i-j),min(i,4-j)+1))%m for j in range(5)] for i in range(5)],dtype=np.int64)
def eps6(g):
 a,b,c,d=g;q=det(g)%8
 return np.array([int(q in (3,5)),(c//2+2*((a-1)//2)*(1-(c//2)%2))%4,(b//2+2*((d-1)//2)*(1-(b//2)%2))%4,0,0,0],dtype=np.int64)
AV=np.array([[8,0,0,0,24],[0,16,8,16,4],[4,0,8,0,0],[4,0,8,0,0],[8,0,0,0,8],[4,0,8,0,0]],dtype=np.int64)
BV=np.array([[0,0,0,0,0],[4,8,8,0,0],[4,0,8,8,0],[5,0,0,0,0],[4,0,0,0,1]],dtype=np.int64)[[4,0,1,2,3]]
STEP=np.array([2,4,4,1,1,1]);
GG=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]
one32=((1,0,0,1),np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64))
def mul32(X,Y):
 g,k,x=X;h,l,y=Y
 return mm(g,h,32),(k+det(g)*l)%32,(x+rho(g,32)@y)%32
pw=[]
for j,g in enumerate(GG):
 a=[one32];h=(g,eps6(g),BV[j])
 for _ in range([16,2,8,8,16][j]):a.append(mul32(a[-1],h))
 pw.append(a)
logs32={pow(5,i,32):i for i in range(8)}
@lru_cache(None)
def normal32(g):
 a,b,c,d=g;ai=pow(a,-1,32);s=int(a%4==3);i=c*ai%32//2;j=b*ai%32//2;u=logs32[(-a if s else a)%32];v=logs32[det(g)*ai%32];Z=one32
 for t,l in enumerate([i,s,u,v,j]):Z=mul32(Z,pw[t][l])
 assert Z[0]==g
 return Z

def beta(g,k):
 _,l,x=normal32(tuple(a%32 for a in g));d=(k-l)%32;assert not np.any(d%STEP);return (x+(d//STEP)@AV)%32

def ch(g,k):return int(det(g)%4==3)+sum((int(x)%2)<<(i+1) for i,x in enumerate(k))
def bp(g,k):
 b=beta(g,k).copy();xx=ch(g,k);q=[(xx>>i)&1 for i in range(7)];chi43=q[1]^q[2]^q[4]^q[5];b[2]+=16*chi43;b[3]+=16*q[1];b[4]+=16*q[6];return b%32
P1=np.array([[1,0,0,0,0],[0,1,0,0,0],[0,1,1,0,0],[0,0,0,1,4],[0,0,0,0,1]])
Pinv=np.array([[1,0,0,0,0],[0,1,0,0,0],[0,-1,1,0,0],[0,0,0,1,-4],[0,0,0,0,1]])
pmods=np.array([16,32,64,64,32]); mods0=np.array([16,32,32,32,32]); steps=np.array([2,8,8,1,1,1]);pairs=list(combinations_with_replacement(range(7),2))
CM=[[sum(1<<(11+l) for l,(i,j) in enumerate(pairs) if (x>>i&1) and(y>>j&1)) for y in range(128)] for x in range(128)]
@lru_cache(None)
def rhoQ(g):return (P1@rho(g,64)@Pinv)%pmods[:,None]
def eps(g):
 r=eps6(g);r[1:3]=phases[tuple(x%16 for x in g)];return r

def test(M):
 I=(1,0,0,1);one=(I,np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64),0,0)
 def make(g,k,i):return (g,k,(P1@bp(g,k))%pmods,1<<i,ch(g,k))
 def mul(X,Y):
  g,k,v,f,c=X;h,l,w,r,d=Y
  return (mm(g,h,M),(k+det(g)*l)%M,(v+rhoQ(g)@w)%pmods, f^r^CM[c][d],c^d)
 trans=[];tp=[]
 for j in range(6):
  k=np.zeros(6,dtype=np.int64);k[j]=steps[j];t=make(I,k,j);trans.append(t);a=[one]
  for _ in range(M//steps[j]):a.append(mul(a[-1],t))
  tp.append(a)
 gg=[(1,0,2,1),(M-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[M//2,2,M//4,M//4,M//2];sg=[make(g,eps(g),6+j) for j,g in enumerate(gg)];sp=[]
 for h,o in zip(sg,ords):
  a=[one]
  for _ in range(o):a.append(mul(a[-1],h))
  sp.append(a)
 logs={pow(5,i,M):i for i in range(M//4)}
 @lru_cache(None)
 def norm(g):
  a,b,c,d=g;ai=pow(a,-1,M);s=int(a%4==3);i=c*ai%M//2;j=b*ai%M//2;u=logs[(-a if s else a)%M];v=logs[det(g)*ai%M];Z=one
  for t,l in enumerate([i,s,u,v,j]):Z=mul(Z,sp[t][l])
  assert Z[0]==g
  return Z
 @lru_cache(None)
 def tr(k):
  Z=one
  for i,j in enumerate(k):Z=mul(Z,tp[i][j])
  return Z
 def normfull(g,k):
  Z=norm(g);t=((k-Z[1])*pow(det(g),-1,M))%M;assert np.all(t%steps==0)
  return mul(Z,tr(tuple(t//steps)))
 piv={};bad=[];nrels=0
 def eq(X,Y,tag):
  nonlocal nrels
  nrels+=1
  assert X[0]==Y[0] and np.array_equal(X[1]%M,Y[1]%M) and X[4]==Y[4]
  dv=(X[2]-Y[2])%pmods
  assert np.all(dv%mods0==0),(X,Y,dv)
  b=(int(dv[2]//32),int(dv[3]//32));x=X[3]^Y[3]
  while x:
   i=x.bit_length()-1
   if i not in piv:piv[i]=(x,b);return
   y,c=piv[i];x^=y;b=(b[0]^c[0],b[1]^c[1])
  if any(b):bad.append((tag,b))
 for i,t in enumerate(trans):eq(tp[i][-1],one,('ordtrans',i))
 for i in range(6):
  for j in range(i):eq(mul(trans[i],trans[j]),mul(trans[j],trans[i]),('transcomm',i,j))
 for i,s in enumerate(sg):
  for j,t in enumerate(trans):
   k=tuple((det(s[0])*t[1]%M)//steps);eq(mul(s,t),mul(tr(k),s),('conj',i,j))
 for i,o in enumerate(ords):eq(sp[i][-1],normfull(sp[i][-1][0],sp[i][-1][1]),('ordsect',i))
 # relations between powers in wrong order; necessary not a completeness claim
 for i in range(1,5):
  for j in range(i):
   for a in range(1,ords[i]):
    for b in range(1,ords[j]):
     Y=mul(sp[i][a],sp[j][b]);eq(Y,normfull(Y[0],Y[1]),('exchange',i,a,j,b))
 print('M',M,'relations',nrels,'rank',len(piv),'bad',len(bad),'first',bad[:8],flush=True)
 for j in range(2):
  sol=0
  for i,(r,b) in sorted(piv.items()):
   if ((r&sol).bit_count()%2)^b[j]:sol|=1<<i
  print('sol',j,hex(sol),flush=True)
 return bad
if __name__=='__main__':
 import sys
 for m in map(int,sys.argv[1:]):test(m)
