"""Exact additional norm-unit orbit at E[8], and necessary higher quotient relations.
Uses A218's section conventions and the actual frame at the split good prime 2857.
"""
from pathlib import Path
import sys
sys.path[:0]=[str(Path(__file__).resolve().parents[1]/"CP-A39"),str(Path(__file__).resolve().parents[1])]
from a39 import *
import numpy as np
from functools import lru_cache
p=2857;lam=96*pow(215,-1,p)%p;mu=(1-lam)%p;A=(231,2726);B=(262,2508);i4=896

def ec(P,Q):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u and (y+v)%p==0:return None
 t=((3*x*x-2*(1+lam)*x+lam)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
 z=(t*t+1+lam-x-u)%p;return z,(t*(x-z)-y)%p

def mult(n,P):
 Q=None
 for _ in range(n%8):Q=ec(Q,P)
 return Q

def pt(a,c):return ec(mult(a,A),mult(c,B))
def f0(P):x,y=P;return (x*x-lam)*pow(2*y,-1,p)%p
def f1(P):x,y=P;return ((x-1)**2-mu)*pow(2*y,-1,p)%p
r=ec(A,A)[0];s=(ec(B,B)[0]-1)%p
assert r*r%p==lam and s*s%p==mu
# Verify actual quartic signs of A218.
assert f0(pt(1,2))*pow(f0(A),-1,p)%p==(-i4)%p
assert f1(pt(2,1))*pow(f1(B),-1,p)%p==i4
assert i4*i4%p==p-1
# Third two-torsion half, 2(A8+B8).
t=f0(pt(1,1))*pow(f0(A),-1,p)%p
z=t*t%p
assert (z-r)**2%p==(-mu)%p
u=z*z%p
assert u!=pow(u,-1,p)
# radicand u=(r +/- i*s)^2; conjugation inverts according to chi_{-lambda mu}.
def mm(g,h,m):a,b,c,d=g;e,f,u,v=h;return ((a*e+b*u)%m,(a*f+b*v)%m,(c*e+d*u)%m,(c*f+d*v)%m)
def det(g,m):a,b,c,d=g;return (a*d-b*c)%m
G8=[(a,b,c,d) for a,b,c,d in product(range(8),repeat=4) if a%2 and b%2==c%2==0 and d%4==1]
Enew={}
for g in G8:
 a,b,c,d=g;sign=(a-1+c+b)//2%2;eps=1-2*sign
 gt=f0(pt(a+b,c+d))*pow(f0(pt(a,c)),-1,p)%p
 assert pow(gt,4,p)==pow(u,eps,p),(g,gt,u,eps)
 v=pow(gt,eps,p)*pow(t,-1,p)%p
 e=next(j for j in range(4) if pow(i4,j,p)==v)
 Enew[g]=e

def eps7(g):
 a,b,c,d=g;q=det(g,8);sg=c//2%2;v=(a+2*sg*b)%8;s=1 if v%4==1 else -1
 return [int(q in (3,5)),(c//2+2*((a-1)//2)*(1-(c//2)%2))%4,(b//2+2*((d-1)//2)*(1-(b//2)%2))%4,0,0,0,((q-1)//2+(1-s)//2+(v-s)//4)%2]
# In addition to A218's norm pair (1-r,1+r), retain the analogous (1+s,1-s).
# The roots for its first radicand x(B4)=1+s are f0(B8), etc. Use directly computed sign.
# lambda^-1 is coordinate 1, so take the inverse pair (1+s)^-1,(1-s)^-1.
a0=pow(f0(B),-1,p);a1=pow(f0(pt(2,1)),-1,p)
# choose signs of pair so product equals the selected square root lambda^-1.
root_l=pow(f0(A),-2,p)
if a0*a1%p!=root_l:a1=-a1%p
assert a0*a1%p==root_l
Epair={}
for g in G8:
 a,b,c,d=g;sig=b//2%2
 # target-zero: take source sig, whose root is f0(B8+sig*A4)^-1 times chosen sign
 sg=1 if sig==0 or a1==pow(f0(pt(2,1)),-1,p) else -1
 v=sg*pow(f0(pt(b+2*sig*a,d+2*sig*c)),-1,p)*pow(a0,-1,p)%p
 assert v in [1,p-1]
 Epair[g]=int(v==p-1)
step=np.array([2,4,4,1,1,1,2,2,4],dtype=np.int64)
def eps(g):
 h=tuple(x%8 for x in g)
 return np.array(eps7(g)+[Epair[h],Enew[h]],dtype=np.int64)
def act(g,k,m):
 a,b,c,d=g;v=k.copy()
 if c//2%2:v[6]=k[2]-k[6]
 if b//2%2:v[7]=k[1]-k[7]
 if (a-1+c+b)//2%2:v[8]=-k[8]
 return det(g,m)*v%m
for g in G8:
 for h in G8:assert not np.any((eps(mm(g,h,8))-eps(g)-act(g,eps(h),8))%step),(g,h)
print('actual phase checks',len(G8)**2,'t',t,'z',z,'unit',u,'pair root',a0,a1,flush=True)

def solve(m,fix4=False,ng=9,GM=None):
 if GM is None:GM=m
 st=step[:ng];n=5*(ng+5);E=np.eye(n,dtype=np.int64);av=E[:5*ng].reshape(ng,5,n);bv=E[5*ng:].reshape(5,5,n)
 A=[];rhs=[];seen=set();gg=[(1,0,2,1),(GM-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ordr=[GM//2,2,GM//4,GM//4,GM//2]
 @lru_cache(None)
 def D(g):return np.array(dual([list(g[:2]),list(g[2:])],m),dtype=np.int64)
 def es(g):return eps(g)[:ng]
 def ac(g,k):return act(g,np.pad(k,(0,9-ng)),GM)[:ng]
 def trans(k):
  k=k%GM;assert not np.any(k%st);return np.einsum('ijk,i->jk',av,k//st)%m
 def ad(rows,b=0,d=m):
  rows=np.array(rows).reshape(-1,n)*(m//d)%m;b=np.broadcast_to(b,(len(rows),))*(m//d)%m
  for r,v in zip(rows,b):
   key=r.tobytes()+int(v).to_bytes(2,'little')
   if key not in seen:A.append(r);rhs.append(v);seen.add(key)
 for i in range(ng):
  ad(av[i]*(GM//st[i]));ad(av[i],0,2)
  for g in gg:
   v=np.zeros(ng,dtype=np.int64);v[i]=st[i];ad(D(g)@av[i]-trans(ac(g,v)))
 for j,g in enumerate(gg):ad(bv[j],[0,0,0,es(g)[2]%2,0],2)
 pr=np.array([[1,0,0,0,0],[0,0,0,0,1],[1,4,6,4,1]])
 for v in av:ad(pr@v,0,8)
 for j,g in enumerate(gg):ad(pr@bv[j],[0,4*(es(g)[2]%2),0],8)
 if fix4:
  for i in range(ng):ad(av[i],([0,0,0,st[i],0] if i==2 else [0]*5),4)
  for j,g in enumerate(gg):ad(bv[j],[0,0,0,es(g)[2],0],4)
 one=((1,0,0,1),np.zeros(ng,dtype=np.int64),np.zeros((5,n),dtype=np.int64))
 def mult(X,Y):return mm(X[0],Y[0],GM),(X[1]+ac(X[0],Y[1]))%GM,(X[2]+D(X[0])@Y[2])%m
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,es(g),bv[j]);
  for _ in range(ordr[j]):a.append(mult(a[-1],h))
  pw.append(a)
 logs={pow(5,i,GM):i for i in range(GM//4)}
 def normal(g):
  a,b,c,d=g;ai=pow(a,-1,GM);s=int(a%4==3);i=c*ai%GM//2;j=b*ai%GM//2;u=logs[(-a if s else a)%GM];v=logs[det(g,GM)*ai%GM];Z=one
  for t,l in enumerate([i,s,u,v,j]):Z=mult(Z,pw[t][l])
  assert Z[0]==g
  return Z
 def rel(X):Y=normal(X[0]);ad(X[2]-Y[2]-trans(X[1]-Y[1]))
 for j in range(5):rel(pw[j][ordr[j]])
 for i in range(1,5):
  for j in range(i):
   for u in range(1,ordr[i]):
    for l in range(1,ordr[j]):rel(mult(pw[i][u],pw[j][l]))
 print('solve',m,GM,fix4,'rows',len(A),flush=True);A=np.array(A);rhs=np.array(rhs);V=np.eye(n,dtype=np.int64);digs=[]
 for k in range(n):
  sub=A[k:,k:];dv=sub&-sub;dv[dv==0]=m;d=int(dv.min());
  if d==m:break
  i,j=np.unravel_index(dv.argmin(),dv.shape);i+=k;j+=k;A[[i,k]]=A[[k,i]];rhs[[i,k]]=rhs[[k,i]];A[:,[j,k]]=A[:,[k,j]];V[:,[j,k]]=V[:,[k,j]]
  u=pow(int(A[k,k])//d,-1,m//d);A[k]=A[k]*u%m;rhs[k]=rhs[k]*u%m
  if rhs[k]%d:print('contradiction pivot',k,d,rhs[k]);return
  q=A[k+1:,k]//d;A[k+1:]=(A[k+1:]-q[:,None]*A[k])%m;rhs[k+1:]=(rhs[k+1:]-q*rhs[k])%m
  q=A[k,k+1:]//d;V[:,k+1:]=(V[:,k+1:]-V[:,k,None]*q)%m;A[k,k+1:]=0;digs.append(d)
 if np.any(rhs[len(digs):]):print('contradiction zero row',len(digs),rhs[len(digs):][rhs[len(digs):]!=0][:10]);return
 x=V@np.array([int(rhs[i])//digs[i] if i<len(digs) else 0 for i in range(n)])%m
 print('solution',m,x.reshape(-1,5).tolist());return x
if __name__=='__main__':
 for m,GM in [(32,32),(64,64),(32,64),(64,128)]:
  assert solve(m,GM=GM) is None
