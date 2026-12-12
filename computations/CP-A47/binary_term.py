"""A249 binary correction: exact local ranges with original A210 frames.
This deliberately allows all original root-offset variants. The local
primitive is chosen by the deterministic modular solver; no independent
local choices are promoted to a canonical global pairing.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"CP-A46"))
from localmask import *
from cups import hil
U=(2,3,5,7,17,43,0)
PL={3:(Q(96,3440),(0,1,1,0)),5:(Q(215,1536),(0,1,1,-1)),7:(Q(119,3440),(1,0,0,1)),17:(Q(119,3440),(1,0,0,1)),43:(Q(215,1536),(0,1,1,-1))}
PAR=[Q(2),Q(96,215),Q(119,215),Q(3),Q(5),Q(7)]
W=(1,25585,25585,30,25585)
I=np.eye(5,dtype=np.int64)
def k2(x,g):
 v,u=vp(x,2);a=modfrac(u,128);s=int(a%4==3);j=next(j for j in range(32) if pow(5,j,128)==(-1)**s*a%128);chi,c2,c5=g
 return (s*((chi-1)//2)+v*c2+j*c5)%32

def data(p):
 if p==2:
  gs=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]
  return (0,1,1,0),[(a,2*(b+21*c),0,1) for a,b,c in gs],np.array([[k2(x,g) for x in PAR] for g in gs])
 if p==0:return (1,0,0,1),[(-1,0,0,1)],np.zeros((1,6),dtype=np.int64)
 t,B=PL[p];return B,[(p,0,0,1),(1,2,0,1)],np.array([kodd(x,p,t) for x in PAR],dtype=np.int64).T

def locclass(p,q):
 if p==2:
  assert not q[2];return (-1)**int(q[0])*2**int(q[1])*5**int(q[3])
 if p==0:return (-1)**int(q[0])
 t=vp(PL[p][0],p)[1];t=modfrac(t,p);G=next(g for g in range(2,p) if pow(g,(p-1)//2,p)==p-1)
 return (p*t)**int(q[1])*G**int(q[0])

def run(p,refine=False):
 B0,gs0,base=data(p);base=base*np.array([1,-1,1,1,1,1]);seen=set();out=Counter()
 for sw in ((1,3) if p else (1,)):
  B=mm(B0,(1,0,0,sw),64);gs=[mm(mm(inv(B,64),g,64),B,64) for g in gs0];gs=[tuple((-a if g[3]%4==3 else a)%64 for a in g) for g in gs];es=np.array([eps6(g) for g in gs]);chi=np.array([det(g,32) for g in gs]);D=np.vstack([rho(g,64)-I for g in gs])
  for ori in range(1,32,2):
   K=ori*base
   link={5:[(7,1,2,1),(5,0,0,3)],7:[(1,0,3,1),(3,1,3,3)],17:[(1,0,3,3),(3,1,3,1)],43:[(7,1,0,3),(5,0,2,1)]}.get(p)
   if refine and link and ori%8!=link[(sw-1)//2][0]:continue
   opts=[[o for o in range(STEP[i]) if np.all((K[:,i]+(chi-1)*o-es[:,i])%STEP[i]==0)] for i in range(6)]
   for off in product(*opts):
    if refine and link and tuple(off[:3])!=link[(sw-1)//2][1:]:continue
    if p==5 and (off[1]%2 or off[2]%2!=1):continue
    kk=(K+(chi-1)[:,None]*np.array(off)[None,:])%32;key=tuple(gs)+tuple(map(tuple,kk))
    if key in seen:continue
    seen.add(key);x=2*np.stack([beta(g,k) for g,k in zip(gs,kk)]).ravel();v,err=solve(D,x,32);assert v is not None;assert np.all((D@v-x)%32==0)
    u=(x-D@v)%64;assert np.all(u%32==0);q=(u//32).reshape(len(gs),5)
    bit=sum(hil(w,locclass(p,q[:,j]),p) for j,w in enumerate(W))%2;out[bit]+=1
 print('p',p,'cases',len(seen),'linked',refine,'binary term',dict(out),flush=True)
 return out
if __name__=='__main__':
 for p in U:run(p)
 for p in (5,7,17,43):run(p,True)
