"""Uncarried relation ideals and exact tame local H1 dual restriction (AT-1,k=4).
Run with a39.py and a39jets.py from CP-A39, both exact integer routines.
"""
from pathlib import Path
import sys
sys.path[:0]=[str(Path(__file__).resolve().parents[1]/"CP-A39"),str(Path(__file__).resolve().parents[1])]
from a39 import *
from a39jets import basis,smith,free_kernel,dual_act
from functools import lru_cache

# Coordinates (B,X,R0,R1), actual invariant relations. For the torsion-phase
# primes B=e1-2e*, R1=2B-b, not a division of the original bottom.
def linear_data(p):
 m=2 if p in (5,17) else 1
 if m==1:
  # original bottom, root, e0-p*root, e1-2*root
  F=[[p,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
  I=[[1,2,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
  C=[[1,0,0,0],[0,1,p,2],[0,0,1,0],[0,0,0,1]]
 else:
  F=[[p,0,0,0],[0,1,0,0],[0,0,1,0],[-(p-1)//2,0,0,1]]
  I=[[1,4,0,0],[0,1,0,0],[0,0,1,0],[0,-2,0,1]]
  C=[[2,0,0,1],[0,1,p,2],[0,0,1,0],[-1,0,0,0]]
 return F,I,C,m

def symmat(A,k,M,BL,BR):
 Bidx={x:i for i,x in enumerate(BL)};out=[[0]*len(BR) for _ in BL]
 for j,word in enumerate(BR):
  pol={(0,0,0,0):1}
  for t,e in enumerate(word):
   for _ in range(e):
    z={}
    for a,v in pol.items():
     for i in range(4):
      b=list(a);b[i]+=1;b=tuple(b);z[b]=z.get(b,0)+v*A[i][t]
    pol={a:v%M for a,v in z.items() if v%M}
  for a,v in pol.items():
   if a in Bidx:out[Bidx[a]][j]=v%M
 return out

def inv4(A,M):
 Z=[r[:]+e for r,e in zip(A,eye(4))]
 for k in range(4):
  i=next(i for i in range(k,4) if Z[i][k]%2);Z[k],Z[i]=Z[i],Z[k]
  u=pow(Z[k][k],-1,M);Z[k]=[u*x%M for x in Z[k]]
  for i in range(4):
   if i!=k:
    q=Z[i][k];Z[i]=[(x-q*y)%M for x,y in zip(Z[i],Z[k])]
 assert [r[:4] for r in Z]==eye(4)
 return [r[4:] for r in Z]

def trans(A):return [list(r) for r in zip(*A)]

def relation(F,I,p,M):
 n=len(F);P=eye(n);T=[[0]*n for _ in range(n)]
 for _ in range(p):T=add(T,P,M);P=mul(P,I,M)
 return [a+b for a,b in zip(add(eye(n),P,M,-1),add(F,T,M,-1))]

def test(p,L,N=24,k=4):
 M=2**N;B=basis(k);U=[a for a in B if sum(v>0 for v in a[1:])<2];J=[a for a in B if a[2]+a[3]<=L];n=len(U);h=len(J)
 F,I,C,m=linear_data(p)
 # Verify underlying original action with actual residue phase.
 F0=[[p,0,0,(p-1)*(m-1)//m],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
 I0=[[1,2,2*p,4],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
 assert mul(C,inv4(C,M),M)==eye(4)
 assert mul(F,C,M)==mul(C,F0,M) and mul(I,C,M)==mul(C,I0,M)
 P=symmat(C,k,M,J,U);es=smith(P,M);assert len(es)==n
 # Exact dual actions, no Tate twist after dualizing the original twist (1).
 FJ=trans(symmat(inv4(F,M),k,M,J,J));IJ=trans(symmat(inv4(I,M),k,M,J,J))
 FU=trans(symmat(inv4(F0,M),k,M,U,U));IU=trans(symmat(inv4(I0,M),k,M,U,U));Q=trans(P)
 assert mul(Q,FJ,M)==mul(FU,Q,M) and mul(Q,IJ,M)==mul(IU,Q,M)
 RJ=relation(FJ,IJ,p,M);RU=relation(FU,IU,p,M);Kj,sj=free_kernel(RJ,M);Ku,su=free_kernel(RU,M);assert len(sj)==h and len(su)==n
 prec=N-max(sj+su);m0=2**prec
 R=mul(Q,Kj[:h],m0)+mul(Q,Kj[h:],m0)
 G=[a+b for a,b in zip(R,add(FU,eye(n),m0,-1)+add(IU,eye(n),m0,-1))]
 assert not any(any(r) for r in mul(RU,G,m0));e=smith(G,m0);assert len(e)==n and max(e)<prec
 out=(h,sum(es),max(es),tuple(x for x in e if x));return out
if __name__=='__main__':
 for p in (3,5,7,17,43):
  for L in (1,2,3,4):
   a=test(p,L,24);b=test(p,L,30);assert a==b
   print(p,L,a,flush=True)
