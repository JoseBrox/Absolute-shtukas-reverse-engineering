"""A46: mixed-modulus primal lift on strengthened octic overgroups.
Exact arithmetic, A210 case3 and actual A43/AP182 division-field roots.
"""
from itertools import product
from functools import lru_cache
from math import comb
import numpy as np
AV=np.array([[8,0,0,0,24],[0,16,8,16,4],[4,0,8,0,0],[4,0,8,0,0],[8,0,0,0,8],[4,0,8,0,0]],dtype=np.int64)
BV=np.array([[0,0,0,0,0],[4,8,8,0,0],[4,0,8,8,0],[5,0,0,0,0],[4,0,0,0,1]],dtype=np.int64)[[4,0,1,2,3]]
STEP=np.array([2,4,4,1,1,1]);N=np.array([4,32,32,128,16]);P=np.array([1,8,8,8,1])

def mm(g,h,m):
 a,b,c,d=g;e,f,u,v=h
 return ((a*e+b*u)%m,(a*f+b*v)%m,(c*e+d*u)%m,(c*f+d*v)%m)
def det(g,m):a,b,c,d=g;return (a*d-b*c)%m
def inv(g,m):a,b,c,d=g;z=pow(a*d-b*c,-1,m);return tuple(z*x%m for x in (d,-b,-c,a))
@lru_cache(None)
def rho(g,m):
 a,b,c,d=map(int,g);q=a*d-b*c
 return np.array([[q*sum(comb(4-j,s)*comb(j,i-s)*a**(4-j-s)*c**s*b**(j-i+s)*d**(i-s) for s in range(max(0,i-j),min(i,4-j)+1))%m for j in range(5)] for i in range(5)],dtype=np.int64)
def eps6(g):
 a,b,c,d=g;q=det(g,8)
 return [int(q in (3,5)),(c//2+2*((a-1)//2)*(1-(c//2)%2))%4,(b//2+2*((d-1)//2)*(1-(b//2)%2))%4,0,0,0]

# Exact prime-to-2857 torsion calculations. F_(p^2) suffices for E[16].
p=2857
n=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
class F:
 __slots__=('a','b')
 def __init__(self,a,b=0):
  if isinstance(a,F):self.a,self.b=a.a,a.b
  else:self.a,self.b=int(a)%p,int(b)%p
 def __add__(self,x):x=F(x);return F(self.a+x.a,self.b+x.b)
 __radd__=__add__
 def __neg__(self):return F(-self.a,-self.b)
 def __sub__(self,x):return self+-F(x)
 def __rsub__(self,x):return F(x)+-self
 def __mul__(self,x):x=F(x);return F(self.a*x.a+n*self.b*x.b,self.a*x.b+self.b*x.a)
 __rmul__=__mul__
 def inv(self):z=pow((self.a*self.a-n*self.b*self.b)%p,-1,p);return F(self.a*z,-self.b*z)
 def __truediv__(self,x):return self*F(x).inv()
 def __rtruediv__(self,x):return F(x)*self.inv()
 def __pow__(self,m):
  if m<0:return self.inv()**(-m)
  x=F(1);a=self
  while m:
   if m&1:x=x*a
   a=a*a;m//=2
  return x
 def __eq__(self,x):x=F(x);return (self.a,self.b)==(x.a,x.b)
 def __hash__(self):return hash((self.a,self.b))
 def __repr__(self):return str((self.a,self.b))
 def sqrt(self):
  if self==0:return self
  q=p*p;assert self**((q-1)//2)==1
  s=0;d=q-1
  while d%2==0:d//=2;s+=1
  z=next(F(a,1) for a in range(p) if F(a,1)**((q-1)//2)!=1)
  c=z**d;x=self**((d+1)//2);t=self**d;m=s
  while t!=1:
   j=next(j for j in range(1,m) if t**(1<<j)==1)
   b=c**(1<<(m-j-1));x=x*b;t=t*b*b;c=b*b;m=j
  assert x*x==self;return x
lam=F(96)/215;mu=1-lam

def ec(P,Q):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u and y+v==0:return None
 t=(3*x*x-2*(1+lam)*x+lam)/(2*y) if x==u else (v-y)/(u-x)
 z=t*t+1+lam-x-u;return z,t*(x-z)-y

def half(P):
 x,y=P;r=[(x-e).sqrt() for e in (F(0),F(1),lam)]
 if r[0]*r[1]*r[2]!=-y:r[0]=-r[0]
 s=r[0]*r[1]+r[0]*r[2]+r[1]*r[2]
 z=x+s;v=-y-(r[0]+r[1]+r[2])*s
 Q=(z,v);assert ec(Q,Q)==P
 return Q
A8=(F(231),F(2726));B8=(F(262),F(2508));A16=half(A8);B16=half(B8)
def mult(n,P):
 Q=None
 while n:
  if n&1:Q=ec(Q,P)
  P=ec(P,P);n//=2
 return Q
pts={(a,b):ec(mult(a,A16),mult(b,B16)) for a,b in product(range(16),repeat=2)};assert len(set(pts.values()))==256

def f0(P):x,y=P;return (x*x-lam)/(2*y)
def f1(P):x,y=P;return ((x-1)**2-mu)/(2*y)
def fl(P):x,y=P;return ((x-lam)**2-lam*(lam-1))/(2*y)
I=F(896);zeta=F(1133);sqrt2=zeta+zeta**-1
assert zeta*zeta==I and sqrt2==200

def lroot(P16,ig,zg,s2):
 P8=ec(P16,P16);r=ec(P8,P8)[0];assert r*r==lam
 def one(P):
  X=-P[0];return (X+r)**2/X
 a1=1+r*r-6*r;b1=-4*r*(1-r)**2
 X8=one(P8);assert X8**2==b1
 root2=2*X8+a1;u=-ig*f0(P8)
 assert (1+u)**4==root2 and u*u==-r
 X16=one(P16);Z=X16+a1+b1/X16-root2
 assert Z*Z==root2*8*u*(1+u*u)
 v=Z/(2*(1+u)**2);w=v/(s2*ig*f1(P8));assert w**8==lam
 z=zg**3/w;assert z*z==1/f0(P8);return z
# B8 formula: U^2-S^2=1; c=f_lambda/(US) is a literal sign.
def mroot(P16,ig,s2):
 P8=ec(P16,P16);S=f1(P8);U=f0(P8);c=fl(P8)/(U*S);assert c in (F(1),F(-1))
 assert U*U-S*S==1
 assert P8[0]-1==c*S*(S+U+c)**2/2
 w=(S+U+c)*(F(1) if c==1 else ig)/(s2*f1(P16))
 assert w*w==1/S
 return 1/w
LR=lroot(A16,I,zeta,sqrt2);MR=mroot(B16,I,sqrt2)
assert LR**8==1/lam and MR**8==mu
G16=[g for g in product(range(16),repeat=4) if g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1]
phases={}
for g in G16:
 a,b,c,d=g;chi=det(g,8);zg=zeta**chi;ig=zg**2;s2=zg+zg**-1
 LRg=lroot(pts[a,c],ig,zg,s2);MRg=mroot(pts[b,d],ig,s2)
 vals=[next(i for i in range(8) if q==zeta**i) for q in (LRg/LR,MRg/MR)]
 assert vals[0]%4==eps6(g)[1] and vals[1]%4==eps6(g)[2]
 phases[g]=vals
for g in G16:
 for h in G16[::127]:assert all((a-b-det(g,8)*c)%8==0 for a,b,c in zip(phases[mm(g,h,16)],phases[g],phases[h]))
print('actual octic phases checked',len(phases),'roots',LR,MR,flush=True)

def step_eps(g,mode):
 e=eps6(g);a,b=phases[tuple(x%16 for x in g)]
 if mode&1:e[1]=a
 if mode&2:e[2]=b
 return np.array(e,dtype=np.int64)

def normal_beta():
 gg=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]
 one=((1,0,0,1),np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64))
 def multi(X,Y):
  g,k,x=X;h,v,y=Y
  return mm(g,h,32),(k+det(g,32)*v)%32,(x+rho(g,32)@y)%32
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,np.array(eps6(g)),BV[j]);
  for _ in range([16,2,8,8,16][j]):a.append(multi(a[-1],h))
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
beta=normal_beta()

def solve(A,b,m):
 A=np.asarray(A,dtype=np.int64).copy()%m;b=np.asarray(b,dtype=np.int64).copy()%m;n=A.shape[1];r=A.shape[0];V=np.eye(n,dtype=np.int64);k=0;digs=[]
 while k<min(n,r):
  B=A[k:,k:];D=B&-B;D[D==0]=m;d=int(D.min());
  if d==m:break
  i,j=np.unravel_index(D.argmin(),D.shape);i+=k;j+=k
  A[[i,k]]=A[[k,i]];b[[i,k]]=b[[k,i]];A[:,[j,k]]=A[:,[k,j]];V[:,[j,k]]=V[:,[k,j]]
  u=pow(int(A[k,k])//d,-1,m//d);A[k]=A[k]*u%m;b[k]=b[k]*u%m
  if b[k]%d:return None,(k,d,int(b[k]))
  q=A[k+1:,k]//d;A[k+1:]=(A[k+1:]-q[:,None]*A[k])%m;b[k+1:]=(b[k+1:]-q*b[k])%m
  q=A[k,k+1:]//d;V[:,k+1:]=(V[:,k+1:]-V[:,k,None]*q)%m;A[k,k+1:]=0
  digs.append(d);k+=1
 if np.any(b[k:]):return None,(k,m,int(b[k:][b[k:]!=0][0]))
 x=np.zeros(n,dtype=np.int64);x[:k]=b[:k]//np.array(digs,dtype=np.int64);return V@x%m,(digs,V)

def test(mode,M=32):
 st=STEP.copy();
 if mode&1:st[1]=8
 if mode&2:st[2]=8
 nvar=11;E=np.eye(nvar,dtype=np.int64);gg=[(1,0,2,1),(M-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[M//2,2,M//4,M//4,M//2]
 def ep(g):return step_eps(g,mode)
 A=[];rhs=[];seen=set()
 def ad(x,v):
  x=np.array(x,dtype=np.int64)%8;v=int(v)%8;key=tuple(x)+(v,)
  if key not in seen:A.append(x);rhs.append(v);seen.add(key)
 av=[];bv=[]
 for i in range(6):
  v=np.zeros(6,dtype=np.int64);v[i]=st[i];av.append(beta((1,0,0,1),v)%N)
 for g in gg:bv.append(beta(g,ep(g))%N)
 def tx(k):
  k=k%M;assert np.all(k%st==0)
  j=k//st;return (j@av)%N,j@E[:6]%8
 def eq(X,Y):
  x,l=X;y,h=Y;r=(y-x)%N
  assert not any(r[j] for j in (0,1,2,4)),(r,X,Y)
  assert r[3]%16==0,(r,X,Y)
  ad(l-h,r[3]//16)
 for i in range(6):
  v=np.zeros(6,dtype=np.int64);v[i]=st[i]
  eq(((M//st[i])*av[i]%N,(M//st[i])*E[i]%8),(np.zeros(5,dtype=np.int64),np.zeros(nvar,dtype=np.int64)))
  for g in gg:
   eq((rho(g,128)@av[i]%N,E[i]),tx(det(g,M)*v))
 one=((1,0,0,1),np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64),np.zeros(nvar,dtype=np.int64))
 def multi(X,Y):
  g,k,x,l=X;h,v,y,hv=Y
  return mm(g,h,M),(k+det(g,M)*v)%M,(x+rho(g,128)@y)%N,(l+hv)%8
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,ep(g),bv[j],E[6+j]);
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
  Y=normal(X[0]);t,l=tx(X[1]-Y[1]);eq((X[2],X[3]),((Y[2]+t)%N,(Y[3]+l)%8))
 for j in range(5):rel(pw[j][ords[j]])
 for i in range(1,5):
  for j in range(i):
   for u in range(1,ords[i]):
    for l in range(1,ords[j]):rel(multi(pw[i][u],pw[j][l]))
 ans,info=solve(A,rhs,8)
 print('mode',mode,'M',M,'rows',len(A),'solution',ans,'info',info if ans is None else info[0],flush=True)
 if ans is not None:
  assert np.all((np.array(A)@ans-rhs)%8==0)
  if M==32:
   for g in product(range(M),repeat=4):
    if not(g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1):continue
    X=normal(g)
    for j in range(5):rel(multi(X,pw[j][1]))
   assert np.all((np.array(A)@ans-rhs)%8==0)
   print('all section edges verified',32768*5,flush=True)
 return ans
if __name__=='__main__':
 # Certify the action and central coordinate used in the mixed tests.
 Q=N//P;cent=np.array([0,0,0,16,0],dtype=np.int64)
 for h in ((33,0,0,1),(1,32,0,1),(1,0,32,1),(1,0,0,33)):
  A=rho(h,128)*P[None,:];assert np.all(A%P[:,None]==0)
  assert np.all((A//P[:,None]-np.eye(5,dtype=np.int64))%Q[:,None]==0)
 count=0
 for g in product(range(32),repeat=4):
  if not(g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1):continue
  A=rho(g,128)*P[None,:];assert np.all(A%P[:,None]==0)
  assert np.all(((A//P[:,None])*Q[None,:])%Q[:,None]==0)
  assert np.array_equal((rho(g,128)@cent)%N,cent);count+=1
 print('mixed action and centrality',count,'matrices verified',flush=True)
 for mode in (0,1,2,3):
  for M in (32,64):test(mode,M)
