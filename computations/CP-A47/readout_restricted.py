"""Optimize scalar readout only on the span of the restricted actual cocycle.
Finite overapproximation with linked octic radicals; successful annihilation
on it suffices for the actual Galois restriction. No ray group computed.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"CP-A46"))
from mixed import *
from itertools import product
M=32;I=(1,0,0,1);mod=np.array([4,4,4,16,16]);proj=np.array([4,4,4,4,16]);S=np.diag([4,4,4,1])
@lru_cache(None)
def action(g):
 a=rho(g,128)*P[None,:];assert np.all(a%P[:,None]==0);return a//P[:,None]%mod[:,None]

def check(B,C,A,D,sign,kill5,full=False):
 gg=[(1,0,C%M,1),((M-1) if sign else 1,0,0,1),(pow(5,A,M),0,0,1),(1,0,0,pow(5,D,M)),(1,B%M,0,1)]
 V=[];span={tuple([0]*5)}
 def add(v):
  v=tuple(map(int,v%proj))
  if v in span:return
  V.append(v);S0=list(span);w=v
  while w not in span:
   span.update(tuple((a+b)%int(m) for a,b,m in zip(s,w,proj)) for s in S0)
   w=tuple((a+b)%int(m) for a,b,m in zip(w,v,proj))
 for j,d in enumerate([2,8,8,1,2 if kill5 else 1,1]):
  k=np.zeros(6,dtype=np.int64);k[j]=d;add(beta(I,k)//P)
 for g in gg:add(beta(g,step_eps(g,3))//P)
 for v in V:
  for g in gg:add(action(g)@v)
 # V is now a stable span of all possible restricted beta values.
 # Kernel 32m3 and correction 16m3 are pointwise fixed in Q.
 for g in gg:
  assert (action(g)@np.array([0,0,0,2,0])-np.array([0,0,0,2,0]))[3]%16==0
  assert np.all((action(g)@np.array([0,0,0,4,0])-np.array([0,0,0,4,0]))%mod==0)
 W=np.vstack([((action(g)-np.eye(5,dtype=np.int64))@np.array(V).T).T%mod for g in gg])
 # l=(4l0,4l1,4l2,1,l4), an arbitrary normalized map Q->Z/16.
 ans,info=solve(W[:,[0,1,2,4]]@S,-W[:,3],16)
 ix=B*C//4*A*D*(1 if sign else 2)*(2 if kill5 else 1)
 if ans is not None:
  l=np.array([4*ans[0],4*ans[1],4*ans[2],1,ans[3]])%16
  assert np.all(W@l%16==0)
  print('index',ix,'par',(B,C,A,D,sign,kill5),'span',len(span),'l',l.tolist(),'gens',V,flush=True)
  if full:
   n=0
   for a,b,c,d in product([((-1)**s*pow(5,A*i,M))%M for s in range(2 if sign else 1) for i in range(8//A)],range(0,M,B),range(0,M,C),range(1,M,4*D)):
    g=(a,b,c,d);k=step_eps(g,3);v=beta(g,k)//P;assert tuple(map(int,v%proj)) in span
    assert np.all(l@(action(g)-np.eye(5,dtype=np.int64))@np.array(V).T%16==0);n+=1
   print('full section/action checks',n,flush=True)
  return l
 return None
if __name__=='__main__':
 params=[]
 for B,C,A,D,sg,k in product([2,4,8,16,32],[2,4,8,16,32],[1,2,4,8],[1,2,4,8],[1,0],[0,1]):
  if B*C%(4*max(A,D)):continue
  ix=B*C//4*A*D*(1 if sg else 2)*(2 if k else 1)
  if ix<=64:params.append((ix,B,C,A,D,sg,k))
 count=0
 for ix,*q in sorted(params):
  count+=1
  a=check(*q)
  if a is not None:
   print('tested',count,'subgroups');check(*q,True);break
 else:print('none',count)
