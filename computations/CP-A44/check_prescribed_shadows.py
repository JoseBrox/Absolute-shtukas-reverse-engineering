"""Consequence of A43: unique five shadows on the prescribed integral lift.
Use the full tame relations, not a purported global lift construction.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'CP-A41'))
from local_scalar import *
from fractions import Fraction
M=256
U=(-1,2,3,5,7,17,43)
P4=np.array([1,4,6,4,1],dtype=np.int64)
E=np.eye(5,dtype=np.int64)

def dual(g):
 h=inv(g,M)
 return (pow(det(h,M),-1,M)*rho(h,M).T)%M

def patterns(p,sw):
 if p:
  B=mm(PLACES[p][1],(1,0,0,sw),M)
  gs=[mm(mm(inv(B,M),g,M),B,M) for g in ((p,0,0,1),(1,2,0,1))]
  gs=[tuple((-a if g[3]%4==3 else a)%M for a in g) for g in gs]
  f,i=map(dual,gs);ip=E.copy();ss=0*E
  for _ in range(p):ss=(ss+ip)%M;ip=ip@i%M
  R=np.hstack([E-ip,f-ss])%M
 else:
  gs=[(M-1,0,0,1)];R=(E+dual(gs[0]))%M
 n=len(gs);r0=[(g[1]//4+(g[3]-1)//4)%2 for g in gs]
 C=[g[1]//2%2 for g in gs]
 # A,B,R are binary characters, while D=E_shadow=0 by the prescribed mod4 cochain.
 # Fix the entire y mod4 vector. At each generator prescribe the three mod16 projections.
 rows=list(R);base=[0]*5
 for j,g in enumerate(gs):
  for i0 in range(5):
   rr=np.zeros(5*n,dtype=np.int64);rr[5*j:5*j+5]=E[i0]*(M//4)
   rows.append(rr);base.append(((g[1]//2)%4 if i0==3 else 0)*(M//4))
  for pp in (E[0],E[4],P4):
   rr=np.zeros(5*n,dtype=np.int64);rr[5*j:5*j+5]=pp*(M//16)
   rows.append(rr);base.append(0)
 allowed=set();rows=np.array(rows)
 for x in range(1<<(3*n)):
  rhs=base[:]
  for j in range(n):
   a,b,r=((x>>(3*j+i0))&1 for i0 in range(3))
   rhs[5+8*j+5:5+8*j+8]=[(M//16)*8*a,(M//16)*(4*C[j]+8*b),(M//16)*8*((r+r0[j])%2)]
  v,err=solve(rows,rhs,M)
  if v is not None:
   assert np.array_equal(rows@v%M,np.array(rhs)%M)
   allowed.add(x)
 return allowed

def loc(a,p):
 if p==0:return [int(a<0)]
 f,i=kodd(Fraction(a),p,PLACES[p][0]);return [f%2,i%2]

def hil(a,b,p):
 if not p:return int(a<0 and b<0)
 v,x=vp(a,p);w,y=vp(b,p)
 if p==2:
  x,y=modfrac(x,8),modfrac(y,8);return ((x-1)//2*((y-1)//2)+v*(y*y-1)//8+w*(x*x-1)//8)%2
 x,y=modfrac(x,p),modfrac(y,p);return (v*w*((p-1)//2)+w*int(pow(x,(p-1)//2,p)==p-1)+v*int(pow(y,(p-1)//2,p)==p-1))%2

def parity(x):return x.bit_count()%2

def linear_constraints(allowed,n):
 b=next(iter(allowed))
 return [(r,parity(r&b)) for r in range(1,1<<n) if all(parity(r&v)==parity(r&b) for v in allowed)]

def run():
 equations=[]
 for p in (3,5,7,17,43,0):
  allowed=patterns(p,1)|patterns(p,3);n=1 if p==0 else 2
  constraints=linear_constraints(allowed,3*n)
  assert all((v in allowed)==all(parity(v&r)==b for r,b in constraints) for v in range(1<<(3*n)))
  print('place',p,'pattern count',len(allowed))
  for r,b in constraints:
   row=sum(1<<(7*j+i) for j in range(3) for i,u in enumerate(U) if parity(sum(val<<(3*k+j) for k,val in enumerate(loc(u,p)))&r))
   equations.append(row|(b<<21))
 for p in (2,3,5,7,17,43,0):
  for a in (1290,25585,-1):
   row=sum(hil(a,u,p)<<(7*j+i) for i,u in enumerate(U) for j in range(3));equations.append(row|(hil(a,2*25585,p)<<21))
 piv={}
 for r in equations:
  while r&((1<<21)-1):
   k=(r&((1<<21)-1)).bit_length()-1
   if k in piv:r^=piv[k]
   else:piv[k]=r;r=0;break
  assert r==0
 assert len(piv)==21
 v=0
 for k in sorted(piv):v|=(parity(piv[k]&v)^((piv[k]>>21)&1))<<k
 masks=[(v>>(7*j))&127 for j in range(3)]
 def rad(m):
  a=1
  for i,u in enumerate(U):
   if m>>i&1:a*=u
  return a
 print('rank',len(piv),'masks',masks,'squareclasses A,B,R',[rad(m) for m in masks])
 # A214: local C equals R times s(1+s), squareclass 2.
 a,b,r=map(rad,masks)
 print('eta(Y)/8 parity',hil(a,10,2),'Hprime(Y)/8 parity',hil(a,-1,2)^hil(2*r,-5,2),'Zprime(Y)/8 parity',hil(b,2,2))
 assert hil(a,10,2)==hil(a,-1,2)^hil(2*r,-5,2)
 assert hil(b,2,2)==0
 return masks
if __name__=='__main__':run()
