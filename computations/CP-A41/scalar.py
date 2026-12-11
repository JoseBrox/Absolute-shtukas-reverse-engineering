"""Scalar central extension of the A210 overgroup (only overgroup claims).
Uses exact integer congruences. A210's 4 primary witness arrays in generator order.
"""
from itertools import product
from functools import lru_cache
from math import comb
import numpy as np
W=[[0,0,16,0,8,0,16,8,16,4,4,0,8,0,0,0,0,8,0,8,8,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,8,0,0,0,8,8,1,0,0,0,0,0,0,0,0,1],[24,0,0,0,8,0,16,8,16,4,4,0,8,0,0,12,0,0,0,8,8,0,8,0,0,4,0,8,0,0,0,0,0,0,0,12,8,8,0,8,12,0,8,8,8,5,0,0,0,0,4,0,0,0,1],[0,0,16,0,24,0,16,8,16,4,4,0,8,0,0,0,0,0,0,0,8,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,8,0,1,0,0,0,0,0,0,0,0,1],[8,0,0,0,24,0,16,8,16,4,4,0,8,0,0,4,0,8,0,0,8,0,0,0,8,4,0,8,0,0,0,0,0,0,0,4,8,8,0,0,4,0,8,8,0,5,0,0,0,0,4,0,0,0,1]]

def mm(g,h,m):
 a,b,c,d=g;e,f,u,v=h
 return ((a*e+b*u)%m,(a*f+b*v)%m,(c*e+d*u)%m,(c*f+d*v)%m)
def det(g,m):a,b,c,d=g;return (a*d-b*c)%m
@lru_cache(None)
def rho(g,m):
 a,b,c,d=map(int,g);q=a*d-b*c
 return np.array([[q*sum(comb(4-j,s)*comb(j,i-s)*a**(4-j-s)*c**s*b**(j-i+s)*d**(i-s) for s in range(max(0,i-j),min(i,4-j)+1))%m for j in range(5)] for i in range(5)],dtype=np.int64)
@lru_cache(None)
def trow(g):
 a=rho(g,128)[3]-np.eye(5,dtype=np.int64)[3];assert np.all(a%4==0)
 return a//4%32

def eps6(g):
 a,b,c,d=g;q=det(g,8)
 return [int(q in (3,5)),(c//2+2*((a-1)//2)*(1-(c//2)%2))%4,(b//2+2*((d-1)//2)*(1-(b//2)%2))%4,0,0,0]

# Extra actual phases from A218/A226, reproduced on E[8] at good reduction.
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
assert f0(pt(1,2))*pow(f0(A),-1,p)%p==(-i4)%p
assert f1(pt(2,1))*pow(f1(B),-1,p)%p==i4
assert i4*i4%p==p-1
t=f0(pt(1,1))*pow(f0(A),-1,p)%p
z=t*t%p;assert (z-r)**2%p==(-mu)%p;u=z*z%p
G8=[(a,b,c,d) for a,b,c,d in product(range(8),repeat=4) if a%2 and b%2==c%2==0 and d%4==1]
Enew={};Epair={}
a0=pow(f0(B),-1,p);a1=pow(f0(pt(2,1)),-1,p);root_l=pow(f0(A),-2,p)
if a0*a1%p!=root_l:a1=-a1%p
assert a0*a1%p==root_l
for g in G8:
 a,b,c,d=g;sg=(a-1+c+b)//2%2;sgn=1-2*sg
 gt=f0(pt(a+b,c+d))*pow(f0(pt(a,c)),-1,p)%p
 assert pow(gt,4,p)==pow(u,sgn,p)
 v=pow(gt,sgn,p)*pow(t,-1,p)%p;Enew[g]=next(j for j in range(4) if pow(i4,j,p)==v)
 sig=b//2%2;sgn=1 if sig==0 or a1==pow(f0(pt(2,1)),-1,p) else -1
 v=sgn*pow(f0(pt(b+2*sig*a,d+2*sig*c)),-1,p)*pow(a0,-1,p)%p
 assert v in [1,p-1];Epair[g]=int(v==p-1)

def eps(g,ng):
 h=tuple(x%8 for x in g);a,b,c,d=h;q=det(h,8);sg=c//2%2;v=(a+2*sg*b)%8;sgn=1 if v%4==1 else -1
 e=eps6(h)+[((q-1)//2+(1-sgn)//2+(v-sgn)//4)%2,Epair[h],Enew[h]]
 return np.array(e[:ng],dtype=np.int64)

def act(g,k,M):
 a,b,c,d=g;v=k.copy();n=len(k)
 if n>6 and c//2%2:v[6]=k[2]-k[6]
 if n>7 and b//2%2:v[7]=k[1]-k[7]
 if n>8 and (a-1+c+b)//2%2:v[8]=-k[8]
 return det(g,M)*v%M

# Solve exact congruence by minimal valuation elimination.
def solve(A,b,m):
 A=np.asarray(A,dtype=np.int64).copy()%m;b=np.asarray(b,dtype=np.int64).copy()%m;n=A.shape[1];r=A.shape[0];perm=list(range(n));k=0
 while k<min(n,r):
  B=A[k:,k:];D=B&-B;D[D==0]=m;d=int(D.min())
  if d==m:break
  i,j=np.unravel_index(D.argmin(),D.shape);i+=k;j+=k
  A[[i,k]]=A[[k,i]];b[[i,k]]=b[[k,i]];A[:,[j,k]]=A[:,[k,j]];perm[j],perm[k]=perm[k],perm[j]
  u=pow(int(A[k,k])//d,-1,m//d);A[k]=A[k]*u%m;b[k]=b[k]*u%m
  if b[k]%d:return None,(k,d,int(b[k]))
  q=A[k+1:,k]//d;A[k+1:]=(A[k+1:]-q[:,None]*A[k])%m;b[k+1:]=(b[k+1:]-q*b[k])%m;k+=1
 if np.any(b[k:]):return None,(k,m,int(b[k:][b[k:]!=0][0]))
 x=np.zeros(n,dtype=np.int64)
 for i in range(k-1,-1,-1):
  v=int((b[i]-A[i]@x)%m);d=int(A[i,i]);assert v%d==0;x[i]=v//d
 y=x.copy();y[perm]=x;return y,None

def systems(case,ng=6,M=64,coeff=32):
 # A210 primary x = 2 beta mod32. New radicals are ignored by x.
 # Only sign pair (-,+) for the actual A218/A226 new phases (case 2,3).
 st=np.array([2,4,4,1,1,1,2,2,4][:ng],dtype=np.int64)
 n=ng+5;m=coeff;E=np.eye(n,dtype=np.int64);AV=np.zeros((ng,5),dtype=np.int64);AV[:6]=2*np.array(W[case][:30]).reshape(6,5)%32
 # original order (-1 diag,5 diag1,5 diag2,U,L); normal order L,-1,5,5,U.
 BV=2*np.array(W[case][30:]).reshape(5,5)[[4,0,1,2,3]]%32
 gg=[(1,0,2,1),(M-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[M//2,2,M//4,M//4,M//2]
 rows=[];rhs=[];seen=set()
 def ad(r,b):
  r=np.asarray(r,dtype=np.int64)%m;b=int(b)%m;key=r.tobytes()+bytes([b])
  if key not in seen:seen.add(key);rows.append(r);rhs.append(b)
 def tx(k):
  k=k%M;assert np.all(k%st==0);return (k//st)@AV%32
 def tf(k):
  k=k%M;assert np.all(k%st==0);return np.pad(k//st,(0,5))
 one=((1,0,0,1),np.zeros(ng,dtype=np.int64),np.zeros(5,dtype=np.int64),np.zeros(n,dtype=np.int64),0)
 def multi(X,Y):
  g,k,x,l,f=X;h,v,y,ll,ff=Y
  return mm(g,h,M),(k+act(g,v,M))%M,(x+rho(g,32)@y)%32,(l+ll)%m,(f+ff+trow(g)@y)%m
 for i in range(ng):
  ad((M//st[i])*E[i],0)
  for g in gg:
   k=np.zeros(ng,dtype=np.int64);k[i]=st[i];v=act(g,k,M)
   assert np.array_equal(tx(v),rho(g,32)@AV[i]%32)
   ad(tf(v)-E[i],trow(g)@AV[i])
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,eps(g,ng),BV[j],E[ng+j],0)
  for _ in range(ords[j]):a.append(multi(a[-1],h))
  pw.append(a)
 logs={pow(5,i,M):i for i in range(M//4)}
 @lru_cache(None)
 def normal(g):
  a,b,c,d=g;ai=pow(a,-1,M);s=int(a%4==3);i=c*ai%M//2;j=b*ai%M//2;u=logs[(-a if s else a)%M];v=logs[det(g,M)*ai%M];Z=one
  for t,l in enumerate([i,s,u,v,j]):Z=multi(Z,pw[t][l])
  assert Z[0]==g
  return Z
 def rel(X):
  Y=normal(X[0]);k=(X[1]-Y[1])%M
  assert np.array_equal(X[2],(Y[2]+tx(k))%32)
  ad(X[3]-Y[3]-tf(k),Y[4]-X[4])
 for j in range(5):rel(pw[j][ords[j]])
 for i in range(1,5):
  for j in range(i):
   for u in range(1,ords[i]):
    for l in range(1,ords[j]):rel(multi(pw[i][u],pw[j][l]))
 y,err=solve(rows,rhs,m)
 if y is not None:assert np.all((np.array(rows)@y-rhs)%m==0)
 print('scalar',case,ng,M,m,'rows',len(rows),'result',y,'contradiction',err,flush=True)
 return y,err

if __name__=='__main__':
 for case in range(4):systems(case,6,64)
 for case in [2,3]:systems(case,9,64)
