"""Local order-four scalar correction mask for actual case-3 beta.
A189 formula at p=5; overapproximate every marked frame/orientation.
"""
from mixed import *
from fractions import Fraction as Q
from collections import Counter

def vp(x,p):
 x=Q(x);v=0;assert x
 while x.numerator%p==0:x/=p;v+=1
 while x.denominator%p==0:x*=p;v-=1
 return v,x

def modfrac(x,m):return x.numerator*pow(x.denominator,-1,m)%m

def kodd(x,p,tame):
 v,u=vp(x,p);u/=vp(tame,p)[1]**v;a=modfrac(u,p);g=next(i for i in range(2,p) if len({pow(i,j,p) for j in range(p-1)})==p-1)
 return next(j for j in range(p-1) if pow(g,j,p)==a),v

def run(refine=False):
 p=5;t=Q(215,1536);pars=[Q(2),Q(96,215),Q(119,215),Q(3),Q(5),Q(7)];base=np.array([kodd(x,p,t) for x in pars],dtype=np.int64).T*np.array([1,-1,1,1,1,1]);I=np.eye(5,dtype=np.int64);stats=Counter();seen=set()
 for sw in (1,3):
  B=mm((0,1,1,-1),(1,0,0,sw),64)
  gs=[mm(mm(inv(B,64),g,64),B,64) for g in ((p,0,0,1),(1,2,0,1))]
  gs=[tuple((-x if g[3]%4==3 else x)%64 for x in g) for g in gs];es=np.array([eps6(g) for g in gs]);chi=np.array([det(g,32) for g in gs]);D=np.vstack([rho(g,64)-I for g in gs]);
  for ori in range(1,32,2):
   if refine and ori%8 != (7 if sw==1 else 5):continue
   K=ori*base
   opts=[[o for o in range(STEP[i]) if np.all((K[:,i]+(chi-1)*o-es[:,i])%STEP[i]==0)] for i in range(6)]
   for off in product(*opts):
    if off[1]%2 or off[2]%2!=1:continue
    if refine and tuple(off[:3]) != ((1,2,1) if sw==1 else (0,0,3)):continue
    kk=(K+(chi-1)[:,None]*np.array(off)[None,:])%32;key=tuple(gs)+tuple(map(tuple,kk))
    if key in seen:continue
    seen.add(key);x=2*np.stack([beta(g,k) for g,k in zip(gs,kk)]).ravel();v,err=solve(D,x,32);assert v is not None;assert np.all((D@v-x)%32==0)
    u=(x-D@v)%64;assert np.all(u%32==0);q=(u//32).reshape(2,5)
    bit=int((q[1,3]+q[0,1]+q[0,2])%2);stats[bit]+=1
 print('p=5 exact local E3 correction possibilities',dict(stats),'cases',len(seen))
 return stats
if __name__=='__main__':
 assert run()=={0:64,1:64};assert run(True)=={1:8}
 print('actual AP182/A238 linked p=5 normalization forces the order-two class')
