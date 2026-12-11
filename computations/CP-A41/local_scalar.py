"""Local scalar nullhomotopy modulo 4 on the A210 actual frame alternatives."""
from scalar import *
from fractions import Fraction as Q
from collections import Counter
P=[2,3,5,7,17,43,0];PARAMS=(Q(2),Q(96,215),Q(119,215),Q(3),Q(5),Q(7));PLACES={3:(Q(96,3440),(0,1,1,0)),5:(Q(215,1536),(0,1,1,-1)),7:(Q(119,3440),(1,0,0,1)),17:(Q(119,3440),(1,0,0,1)),43:(Q(215,1536),(0,1,1,-1))}
STEP=np.array([2,4,4,1,1,1]);M=32

def inv(g,m):a,b,c,d=g;z=pow(a*d-b*c,-1,m);return tuple(z*x%m for x in (d,-b,-c,a))
def vp(x,p):
 x=Q(x);v=0;assert x
 while x.numerator%p==0:x/=p;v+=1
 while x.denominator%p==0:x*=p;v-=1
 return v,x

def modfrac(x,m):return x.numerator*pow(x.denominator,-1,m)%m

def kodd(x,p,tame):
 v,u=vp(x,p);u/=vp(tame,p)[1]**v;a=modfrac(u,p);g=next(i for i in range(2,p) if len({pow(i,j,p) for j in range(p-1)})==p-1)
 return next(j for j in range(p-1) if pow(g,j,p)==a),v

def k2(x,g):
 v,u=vp(x,2);a=modfrac(u,128);s=0 if a%4==1 else 1;j=next(j for j in range(32) if pow(5,j,128)==(-1)**s*a%128);chi,c2,c5=g
 return (s*((chi-1)//2)+v*c2+j*c5)%32

def local_data(p):
 if p==2:
  gs=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]
  return (0,1,1,0), [(g,2*(a+21*b),0,1) for g,a,b in gs], np.array([[k2(x,g) for x in PARAMS] for g in gs])
 if p==0:return (1,0,0,1),[(-1,0,0,1)],np.zeros((1,6),dtype=np.int64)
 cusp,B=PLACES[p];return B,[(p,0,0,1),(1,2,0,1)],np.array([kodd(x,p,cusp) for x in PARAMS],dtype=np.int64).T

def variants(p,sgns,par):
 B0,gs,ks=local_data(p);seen=set()
 for frame in (0,1):
  B=mm(B0,(1,0,0,3) if frame else (1,0,0,1),64)
  G=[mm(mm(inv(B,64),g,64),B,64) for g in gs];G=[tuple((-x if g[3]%4==3 else x)%64 for x in g) for g in G]
  E=np.array([eps6(g) for g in G]);ch=np.array([det(g,64) for g in G]);sign=np.array([1,*sgns,1,1,1])
  for r in range(1,32,2):
   K=r*ks*sign;offsets=[[o for o in range(STEP[i]) if np.all((K[:,i]+(ch-1)*o-E[:,i])%STEP[i]==0)] for i in range(6)]
   if any(not a for a in offsets):continue
   for o in product(*offsets):
    if p==5 and (o[1]%2 or o[2]%2!=par):continue
    k=(K+(ch-1)[:,None]*np.array(o)[None,:])%32;key=tuple(G)+tuple(map(tuple,k))
    if key in seen:continue
    seen.add(key);yield G,k

def make_coc(case):
 AV=2*np.array(W[case][:30]).reshape(6,5)%32;BV=2*np.array(W[case][30:]).reshape(5,5)[[4,0,1,2,3]]%32
 gg=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[16,2,8,8,16]
 one=((1,0,0,1),np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64))
 def multi(X,Y):
  g,k,x=X;h,v,y=Y
  return mm(g,h,32),(k+det(g,32)*v)%32,(x+rho(g,32)@y)%32
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,np.array(eps6(g)),BV[j]);
  for _ in range(ords[j]):a.append(multi(a[-1],h))
  pw.append(a)
 logs={pow(5,i,32):i for i in range(8)}
 @lru_cache(None)
 def normal(g):
  a,b,c,d=g;ai=pow(a,-1,32);s=int(a%4==3);i=c*ai%32//2;j=b*ai%32//2;u=logs[(-a if s else a)%32];v=logs[det(g,32)*ai%32];Z=one
  for t,l in enumerate([i,s,u,v,j]):Z=multi(Z,pw[t][l])
  assert Z[0]==g
  return Z
 def coc(g,k):
  _,l,x=normal(tuple(a%32 for a in g));d=(k-l)%32;assert not np.any(d%STEP);return (x+(d//STEP)@AV)%32
 return coc

if __name__=='__main__':
 for case in range(4):
  coc=make_coc(case);sgns=(1,-1) if case<2 else (-1,1)
  for p in P:
   stats=Counter();bad=0;total=0
   for G,K in variants(p,sgns,case%2):
    X=np.stack([coc(g,k) for g,k in zip(G,K)]);D=np.vstack([rho(g,32)-np.eye(5,dtype=np.int64) for g in G]);v,e=solve(D,X.ravel(),32);assert v is not None
    assert not np.any((D@v-X.ravel())%32)
    q=tuple(int(trow(g)@v%4) for g in G)
    stats[q]+=1;total+=1
    obstruction= (q[0]!=0 if p in (2,0) else q[1]!=0 if p!=17 else q[1]%2!=0)
    bad+=obstruction
   print('case',case,'place',p,'count',total,'bad',bad,'scalar mod4 patterns',dict(stats),flush=True)
