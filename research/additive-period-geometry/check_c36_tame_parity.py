"""AP182: exact leading-term evaluation of the A210/A234/CB106 Artin parity.
Inputs: the actual marked-frame theorem and cochains of A210/A218/A234,
A235's reciprocity formula, and CB106's sparse tensor identities.
No numerical p-adic approximation, field-splitting claim, or F9 lift.
Python 3, NumPy, SymPy. All algebraic signs are exact.
"""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from math import gcd,isqrt
import sympy as sp

class Field:
 def __init__(self,p):
  self.p=p
  G=next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1);self.G=G
  X=sp.symbols('X')
  fs=sp.factor_list(X**16-G,modulus=p)[1]
  self.f=tuple(int(c)%p for c in reversed(sp.Poly(fs[0][0],X).all_coeffs()));self.n=len(self.f)-1;self.q=p**self.n
  self.zero=(0,)*self.n;self.one=self.el(1)
  self.delta=self.el([0,1]);assert self.pow(self.delta,16)==self.el(G)
  self.gamma=self.pow(self.delta,2);self.zeta16=self.pow(self.delta,p-1);self.zeta=self.pow(self.gamma,p-1);assert self.pow(self.zeta,4)==self.el(-1)
  assert self.n%4==0
  self.logs={pow(G,i,p):i for i in range(p-1)}
  # delta has the full 2-part of the multiplicative order if the extension
  # degree is the minimum for a 16th root of a primitive residue.
  self.nonres=self.delta
  assert self.pow(self.nonres,(self.q-1)//2)==self.el(-1)
 def el(self,c):
  if isinstance(c,int):c=[c]
  if isinstance(c,Q):c=[c.numerator*pow(c.denominator,-1,self.p)]
  assert len(c)<=self.n
  return tuple(int(x)%self.p for x in c)+ (0,)*(self.n-len(c))
 def add(self,a,b):return tuple((x+y)%self.p for x,y in zip(a,b))
 def neg(self,a):return tuple(-x%self.p for x in a)
 def sub(self,a,b):return self.add(a,self.neg(b))
 @lru_cache(maxsize=500000)
 def mul(self,a,b):
  p,n=self.p,self.n;c=[0]*(2*n-1)
  for i,x in enumerate(a):
   if x:
    for j,y in enumerate(b):
     if y:c[i+j]+=x*y
  for i in range(2*n-2,n-1,-1):
   v=c[i]%p
   if v:
    for j,w in enumerate(self.f[:-1]):
     if w:c[i-n+j]-=v*w
  return tuple(x%p for x in c[:n])
 @lru_cache(maxsize=500000)
 def pow(self,a,n):
  if n<0:
   assert a!=self.zero
   n%=self.q-1
  b=self.one
  while n:
   if n&1:b=self.mul(b,a)
   a=self.mul(a,a);n//=2
  return b
 def div(self,a,b):assert b!=self.zero;return self.mul(a,self.pow(b,-1))
 @lru_cache(None)
 def sqrt(self,a):
  assert a!=self.zero and self.pow(a,(self.q-1)//2)==self.one,('non square',self.p,a)
  t=self.q-1;s=0
  while t%2==0:t//=2;s+=1
  c=self.pow(self.nonres,t);x=self.pow(a,(t+1)//2);u=self.pow(a,t);m=s
  while u!=self.one:
   i=1;v=self.mul(u,u)
   while v!=self.one:i+=1;v=self.mul(v,v);assert i<m
   b=self.pow(c,1<<(m-i-1));x=self.mul(x,b);c=self.mul(b,b);u=self.mul(u,c);m=i
  assert self.mul(x,x)==a
  return x
 def sign(self,a):assert a in (self.one,self.el(-1)),(self.p,'not sign',a);return int(a!=self.one)
 def eval8(self,a):
  out=self.zero
  for j,x in enumerate(a):out=self.add(out,self.mul(self.el(x),self.pow(self.zeta16,j)))
  return out

# exact Q(zeta16) coefficients, independent of residue characteristic
C0=(Q(0),)*8;C1=(Q(1),)+(Q(0),)*7
def ca(a,b):return tuple(x+y for x,y in zip(a,b))
def cs(a,c):return tuple(x*c for x in a)
def cm(a,b):
 x=[Q(0)]*8
 for i,u in enumerate(a):
  for j,v in enumerate(b):x[(i+j)%8]+=(-1)**((i+j)//8)*u*v
 return tuple(x)
def cz(n):
 x=[Q(0)]*8;n%=16;x[n%8]=(-1)**(n//8);return tuple(x)
def cp(a,n):
 assert n>=0;x=C1
 for _ in range(n):x=cm(x,a)
 return x
N=48
def sa(a,b):return [ca(x,y) for x,y in zip(a,b)]
def ss(a,b):return sa(a,[cs(x,-1) for x in b])
def sm(a,b):
 c=[C0]*N
 for i,u in enumerate(a):
  if u!=C0:
   for j,v in enumerate(b[:N-i]):
    if v!=C0:c[i+j]=ca(c[i+j],cm(u,v))
 return c
@lru_cache(None)
def tate(a,b):
 # w=zeta16^a t^(b/8); q=t^2. The common constant -2s1 cancels in x-differences.
 a%=16;b%=16;assert (a,b)!=(0,0)
 x=[C0]*N;y=[C0]*N
 if b==0:
  u=cz(a);m=16//gcd(a,16);v=C0
  for j in range(m):v=ca(v,cs(cz(a*j),Q(-j,m)))
  assert cm(v,ca(C1,cs(u,-1)))==C1
  x[0]=cm(u,cp(v,2));y[0]=cm(cm(u,ca(C1,u)),cp(v,3))
 for n in range(-N,N+1):
  e=b+16*n
  if e==0:continue
  sign=1 if e>0 else -1;e=abs(e)
  for j in range(1,(N-1)//e+1):
   z=cz(a*sign*j);x[e*j]=ca(x[e*j],cs(z,j));y[e*j]=ca(y[e*j],cs(z,sign*j*j))
 return x,y

def lead(x,F):
 e=next(i for i,v in enumerate(x) if v!=C0);c=F.eval8(x[e]);assert c!=F.zero,('unexpected p-cancellation',F.p,e,x[e]);return (e,c)
class Tame:
 def __init__(self,p):
  self.p=p;self.F=Field(p);self.u=self.F.one;self.minus=self.F.el(-1)
  self.cusp=Q(215,1536) if p in (5,43) else Q(119,3440)
  self.frame0=(0,1,1,-1) if p in (5,43) else (1,0,0,1)
  assert self.vp(self.cusp)[0]==1
 def mul(self,a,b):return a[0]+b[0],self.F.mul(a[1],b[1])
 def div(self,a,b):return a[0]-b[0],self.F.div(a[1],b[1])
 def pow(self,a,n):return a[0]*n,self.F.pow(a[1],n)
 def neg(self,a):return a[0],self.F.neg(a[1])
 def sqrt(self,a):assert a[0]%2==0;return a[0]//2,self.F.sqrt(a[1])
 def add(self,*a):
  # exact when leading terms do not all cancel. Callers handle specified cancellations.
  e=min(v[0] for v in a);x=self.F.zero
  for v,c in a:
   if v==e:x=self.F.add(x,c)
  assert x!=self.F.zero,('unresolved leading cancellation',self.p,a)
  return e,x
 def act(self,a,g):
  e,c=a
  return (e,self.F.pow(c,self.p)) if g==0 else (e,self.F.mul(c,self.F.pow(self.F.zeta,e)))
 def sign(self,a):assert a[0]==0,('nonzero exponent',self.p,a);return self.F.sign(a[1])
 def vp(self,x):
  x=Q(x);n=0;assert x
  while x.numerator%self.p==0:x/=self.p;n+=1
  while x.denominator%self.p==0:x*=self.p;n-=1
  return n,x
 def kodd(self,x):
  v,u=self.vp(x);u/=self.vp(self.cusp)[1]**v;z=u.numerator*pow(u.denominator,-1,self.p)%self.p
  return self.F.logs[z],v
 def rat(self,x):
  L,v=self.kodd(x);return 8*v,self.F.el(pow(self.F.G,L,self.p))
 def root(self,x,n): # n=2,4,8: canonical root leading term with unit gamma^(8L/n)
  L,v=self.kodd(x);assert 8%n==0
  return 8*v//n,self.F.pow(self.F.gamma,8*L//n)
 def pt(self,i,j,d):
  a,b,c,e=self.frame0;return (a*i+b*d*j,c*i+e*d*j)
 def prepare(self,d,ysign):
  x0=tate(*self.pt(8,0,d))[0];x1=tate(*self.pt(0,8,d))[0];xl=tate(*self.pt(8,8,d))[0]
  D=ss(x1,x0);Dlead=lead(D,self.F);sqrtD=self.sqrt(Dlead)
  if ysign:sqrtD=self.neg(sqrtD)
  ee=[x0,x1,xl]
  @lru_cache(None)
  def fun16(i,j,which):
   x,y=tate(*self.pt(i,j,d));den=self.mul(lead(y,self.F),sqrtD)
   e=ee[which];others=[ee[j] for j in range(3) if j!=which]
   X=ss(x,e);P=ss(sm(X,X),sm(ss(e,others[0]),ss(e,others[1])))
   a=self.div(lead(P,self.F),den)
   double=tate(*self.pt(2*i,2*j,d))[0];expect=self.div(lead(ss(double,e),self.F),Dlead)
   assert self.pow(a,2)==expect,('duplication',self.p,d,i,j,which,a,expect)
   return a
  def fun(i,j,which):return fun16(2*i,2*j,which)
  self.f=fun;self.f16=fun16;self.r=self.pow(fun(1,0,0),2);self.s=self.pow(fun(0,1,1),2)
  assert self.pow(self.r,2)==self.rat(Q(96,215));assert self.pow(self.s,2)==self.rat(Q(119,215))
  self.i4=self.div(fun(2,1,1),fun(0,1,1));assert self.pow(self.i4,2)==(0,self.minus)
  assert self.div(fun(1,2,0),fun(1,0,0))==self.neg(self.i4),('quartic sign',self.p,d)
  # Rational marked fourth-division signs are fixed by the good frame.
  ya=self.div(lead(tate(*self.pt(4,0,d))[1],self.F),self.mul((0,self.F.el(2)),self.pow(sqrtD,3)))
  yb=self.div(lead(tate(*self.pt(0,4,d))[1],self.F),self.mul((0,self.F.el(2)),self.pow(sqrtD,3)))
  rm1=self.neg(self.div(self.rat(Q(119,215)),(0,self.F.el(2)))) if self.r==(0,self.u) else self.add(self.r,(0,self.minus))
  sp1=self.add(self.s,(0,self.u))
  self.mark_sign=(self.sign(self.div(ya,self.mul(self.i4,self.mul(self.r,rm1)))),self.sign(self.div(yb,self.mul(self.s,sp1))))
  return sqrtD
 def lambda_eighth(self,z8,s2):
  s,u,v=(self.f(1,0,j) for j in range(3));c=self.div(v,self.mul(s,u));assert c in (self.i4,self.neg(self.i4))
  # x(A8)=s(c/2)(s+u-c)^2.  Use s^2-u^2=1 if the pole terms cancel.
  if s[0]<0 and s==self.neg(u):w=self.neg(c)
  else:w=self.add(s,u,self.neg(c))
  root_c2=self.div((0,self.F.pow(z8,1 if c==self.i4 else -1)),s2)
  R=self.div(self.mul(root_c2,w),self.f16(1,0,0))
  assert self.pow(R,2)==self.pow(s,-1)
  return R
 def roots(self,orient):
  z8=self.F.pow(self.F.zeta,pow(orient,-1,8));iz=(0,self.F.pow(z8,2));assert iz==self.i4
  s2=(0,self.F.add(z8,self.F.pow(z8,-1)));assert self.pow(s2,2)==self.rat(2)
  return z8,s2
 def w_orbit(self,s2,vs=(1,1)):
  f=self.f;r,s=self.r,self.s;one=(0,self.u);two=(0,self.F.el(2))
  u=[self.mul(s2,self.mul(f(2*i,1,0),f(2*i,1,1))) for i in (0,1)]
  v=[self.mul(s2,self.mul(f(1,2*j,0),self.mul(self.i4,f(1,2*(1-j),1)))) for j in (0,1)]
  for j in range(2):
   if vs[j]<0:v[j]=self.neg(v[j])
  assert self.mul(u[0],u[1])==self.mul(v[0],v[1]),('rowcol products',self.p)
  ds=[]
  for i,j in product(range(2),repeat=2):
   sr=s if not i else self.neg(s);rr=r if not j else self.neg(r)
   # At a mu cusp r is a unit with leading +/-1, s has positive val 1/2.
   # If 1+rr cancels, (1+rr)(1-rr)=mu gives strictly higher val than sr.
   if rr[0]==0 and rr[1]==self.minus and sr[0]>0:delta=sr
   else:delta=self.add(one,sr,rr)
   ds.append(delta)
  w=[self.sqrt(ds[0]),None,None,None];w[1]=self.div(u[0],w[0]);w[2]=self.div(v[0],w[0]);w[3]=self.div(u[1],w[2]);assert self.mul(w[1],w[3])==v[1]
  assert all(self.pow(x,2)==d for x,d in zip(w,ds)),('orbit squares',self.p)
  return w

@lru_cache(None)
def good_signs():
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
 s2=next(a for a in range(p) if a*a%p==2)
 r,ya=ec(A,A);s,yb=ec(B,B);s=(s-1)%p
 assert (r,ya,s,yb)==(25,2373,1419,795)
 assert r*r%p==lam and s*s%p==mu
 assert (ya+i4*r*(r-1))%p==0 and (yb-s*(1+s))%p==0
 assert f0(pt(1,2))*pow(f0(A),-1,p)%p==(-i4)%p
 assert f1(pt(2,1))*pow(f1(B),-1,p)%p==i4
 u=[s2*f0(pt(2*j,1))*f1(pt(2*j,1))%p for j in (0,1)]
 v=[s2*f0(pt(1,2*j))*i4*f1(pt(1,2*(1-j)))%p for j in (0,1)]
 vs=[1,1]
 if u[0]*u[1]%p!=v[0]*v[1]%p:vs[1]=-1;v[1]=-v[1]%p
 assert u[0]*u[1]%p==v[0]*v[1]%p
 # Global zeta8 is fixed by the least sqrt2 and i4 at the good frame.
 z8=next(x for x in range(p) if x*x%p==i4 and (x+pow(x,-1,p))%p==s2)
 assert z8==1133
 # Verify the Weil pairing with the same finite-field frame.  This fixes
 # the orientation, rather than allowing all square roots of i4 locally.
 def neg(P):return (P[0],-P[1]%p) if P is not None else None
 def line(P,Q,R):
  if P is None or Q is None:return 1
  x,y=P;u,v=Q;r,s=R
  if x==u and (y+v)%p==0:return (r-x)%p
  t=((3*x*x-2*(1+lam)*x+lam)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
  Z=ec(P,Q);assert Z
  return (s-y-t*(r-x))*pow(r-Z[0],-1,p)%p
 def mill(P,R):
  Q=P;z=1
  for _ in range(3):z=z*z*line(Q,Q,R)%p;Q=ec(Q,Q)
  assert Q is None;return z
 vals=[]
 for x in range(p):
  r=x*(x-1)*(x-lam)%p;y=next((y for y in range(1,p) if y*y%p==r),None)
  if y:
   S=(x,y)
   try:vals.append(mill(A,ec(B,S))*pow(mill(A,S),-1,p)*mill(B,neg(S))*pow(mill(B,ec(A,neg(S))),-1,p)%p)
   except (ValueError,TypeError,AssertionError):continue
  if len(vals)==20:break
 assert vals==[z8]*20
 # Actual row/column product signs as computed independently in A234.
 phases={}
 for a,b,c,d in product(range(8),repeat=4):
  if not(a%2 and b%2==c%2==0 and d%4==1):continue
  aa=c//2%2;bb=b//2%2;D=(a*d-b*c)%8;C=int(D in (3,5));S=(a-1)//2%2
  gu=(-1)**C*s2*f0(pt(b+2*bb*a,d+2*bb*c))*f1(pt(b+2*bb*a,d+2*bb*c))%p
  gv=vs[aa]*(-1)**(C+S)*s2*f0(pt(a+2*aa*b,c+2*aa*d))*i4*f1(pt(a+2*(1-aa)*b,c+2*(1-aa)*d))%p
  rr=gu*pow(u[0],-1,p)%p;ss=gv*pow(v[0],-1,p)%p
  assert rr in (1,p-1) and ss in (1,p-1)
  phases[(a,b,c,d)]=(int(rr==p-1),int(ss==p-1))
 return vs,u,v,phases

# A210 primary witness arrays in cases 2,3, with the two auxiliary arrays.
W2=[0,0,16,0,24,0,16,8,16,4,4,0,8,0,0,0,0,0,0,0,8,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,8,0,1,0,0,0,0,0,0,0,0,1]
W3=[8,0,0,0,24,0,16,8,16,4,4,0,8,0,0,4,0,8,0,0,8,0,0,0,8,4,0,8,0,0,0,0,0,0,0,4,8,8,0,0,4,0,8,8,0,5,0,0,0,0,4,0,0,0,1]
from math import comb
import numpy as np
STEP=np.array([2,4,4,1,1,1]);PARAMS=(Q(2),Q(96,215),Q(119,215),Q(3),Q(5),Q(7));PARAM_SIGNED=(Q(2),1/PARAMS[1],PARAMS[2],Q(3),Q(5),Q(7));SIGNS=[1,-1,1,1,1,1]
def mm(g,h,m):
 a,b,c,d=g;e,f,u,v=h
 return ((a*e+b*u)%m,(a*f+b*v)%m,(c*e+d*u)%m,(c*f+d*v)%m)
def det(g,m):a,b,c,d=g;return (a*d-b*c)%m
def inv(g,m):a,b,c,d=g;z=pow(a*d-b*c,-1,m);return tuple(z*x%m for x in (d,-b,-c,a))
@lru_cache(None)
def rho(g,m):
 a,b,c,d=map(int,g);q=a*d-b*c
 return np.array([[q*sum(comb(4-j,s)*comb(j,i-s)*a**(4-j-s)*c**s*b**(j-i+s)*d**(i-s) for s in range(max(0,i-j),min(i,4-j)+1))%m for j in range(5)] for i in range(5)],dtype=np.int64)
def trow(g):
 a=rho(g,128)[3]-np.eye(5,dtype=np.int64)[3];assert np.all(a%4==0);return a//4%32
def eps6(g):
 a,b,c,d=g;q=det(g,8)
 return [int(q in (3,5)),(c//2+2*((a-1)//2)*(1-(c//2)%2))%4,(b//2+2*((d-1)//2)*(1-(b//2)%2))%4,0,0,0]
def solve(A,b,m):
 A=np.asarray(A,dtype=np.int64).copy()%m;b=np.asarray(b,dtype=np.int64).copy()%m;n=A.shape[1];r=A.shape[0];perm=list(range(n));k=0
 while k<min(n,r):
  B=A[k:,k:];D=B&-B;D[D==0]=m;d=int(D.min())
  if d==m:break
  i,j=np.unravel_index(D.argmin(),D.shape);i+=k;j+=k
  A[[i,k]]=A[[k,i]];b[[i,k]]=b[[k,i]];A[:,[j,k]]=A[:,[k,j]];perm[j],perm[k]=perm[k],perm[j]
  u=pow(int(A[k,k])//d,-1,m//d);A[k]=A[k]*u%m;b[k]=b[k]*u%m
  if b[k]%d:return None
  q=A[k+1:,k]//d;A[k+1:]=(A[k+1:]-q[:,None]*A[k])%m;b[k+1:]=(b[k+1:]-q*b[k])%m;k+=1
 if np.any(b[k:]):return None
 x=np.zeros(n,dtype=np.int64)
 for i in range(k-1,-1,-1):
  v=int((b[i]-A[i]@x)%m);d=int(A[i,i]);assert v%d==0;x[i]=v//d
 y=x.copy();y[perm]=x;return y

def make_coc(W):
 AV=2*np.array(W[:30]).reshape(6,5)%32;BV=2*np.array(W[30:]).reshape(5,5)[[4,0,1,2,3]]%32
 gg=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[16,2,8,8,16]
 one=((1,0,0,1),np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64))
 def multi(X,Y):
  g,k,x=X;h,v,y=Y
  return mm(g,h,32),(k+det(g,32)*v)%32,(x+rho(g,32)@y)%32
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,np.array(eps6(g)),BV[j])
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
  _,l,x=normal(tuple(a%32 for a in g));d=(np.array(k)-l)%32;assert not np.any(d%STEP);return (x+(d//STEP)@AV)%32
 return coc
COC={2:make_coc(W2),3:make_coc(W3)}
def proj(X):assert not np.any(X%np.array([2,16,16,16,2]));return (int(X[4]//2%8),int((X[0]//2+X[1]//16+X[2]//16)%2))
def F0(g):
 a=g[0]%32
 if a%4==3:a=-a%32
 return [pow(5,i,32) for i in range(8)].index(a)
P=(-1,2,3,5,7,17,43)
def sv(x):
 x=Q(x);z=int(x<0);a,b=abs(x.numerator),x.denominator
 for i,p in enumerate(P[1:],1):
  c=0
  while a%p==0:a//=p;c^=1
  while b%p==0:b//=p;c^=1
  z|=c<<i
 assert a==b==1,(x,a,b)
 return z
def tens(a,b):return sum(1<<(7*i+j) for i in range(7) for j in range(7) if a>>i&1 and b>>j&1)
CAND_ROWS='''2 -51170 -17 1 128/1505 42/17
2 -51170 17 129 1/10 1505/1377 17/42
2 51170 -17 301 21/17 306/5 301/256
2 51170 17 21 8/17 28/243 96/215
2 -357 -42 129 1/10 128/1505 42/17
2 -357 42 1 1505/1377 17/42
2 357 -42 21 8/17 28/243 215/96
2 357 42 301 4/21 5/306 45/301
3 -51170 -42 129 1/10 243/28 18/17
3 -51170 42 1 16807/14620 17/42
3 51170 -42 21 9/8 243/215 8/17
3 51170 42 301 1/10 28/243 8/17
3 -357 -17 1 243/28 18/17
3 -357 17 129 1/10 16807/14620 17/42
3 357 -17 301 18 243/215 36/85
3 357 17 21 28/243 8/17'''
CANDS=[]
for row in CAND_ROWS.splitlines():
 c,a,b,g,*xs=row.split();c,a,b,g=map(int,(c,a,b,g));xs=tuple(map(Q,xs));rr=tens(sv(25585),sv(a))^tens(sv(b),sv(1290))^tens(sv(g),sv(g))
 for x in xs:rr^=tens(sv(x),sv(1-x))
 assert all(not(rr>>(8*i)&1) for i in range(7));assert all((rr>>(7*i+j)&1)==(rr>>(7*j+i)&1) for i in range(7) for j in range(7))
 CANDS.append((c,a,b,g,xs,tuple((P[i],P[j]) for i in range(7) for j in range(i+1,7) if rr>>(7*i+j)&1)))
BAS=(Q(-1),)+PARAM_SIGNED
BAS_MASK={}
for mask in range(128):
 b=Q(1)
 for i,q in enumerate(BAS):
  if mask>>i&1:b*=q
 BAS_MASK[sv(b)]=(mask,b)
assert len(BAS_MASK)==128

@lru_cache(None)
def bfactor(x):
 mask,b=BAS_MASK[sv(x)];v=Q(x)/b;assert v>0;n,d=isqrt(v.numerator),isqrt(v.denominator);assert n*n==v.numerator and d*d==v.denominator
 return mask,Q(n,d)

def chi(T,x,g):return T.kodd(x)[g]%2

@lru_cache(None)
def local_norm_sign(T,x,basis,g):
 def sqrtq(x):
  mask,b=bfactor(x);r=T.rat(b)
  for i,q in enumerate(basis):
   if mask>>i&1:r=T.mul(r,q)
  assert T.pow(r,2)==T.rat(x)
  return r
 r,t=sqrtq(x),sqrtq(1-x);y=1-x
 # If t is a unit with leading -1, use (1+t)(1-t)=x exactly.
 if t[0]==0 and t[1]==T.minus:z=T.div(T.rat(x),(0,T.F.el(2)))
 else:z=T.add((0,T.u),t)
 w=T.sqrt(z);cy=T.sign(T.div(T.act(t,g),t));cx=T.sign(T.div(T.act(r,g),r));assert cy==chi(T,y,g) and cx==chi(T,x,g)
 return T.sign(T.div(T.act(w,g),T.mul(T.pow(r,cy),T.pow(w,1-2*cy))))

@lru_cache(None)
def check_primitive_independence(p,G):
 # Artin term (up to an irrelevant sign) is (trow(F)+1_{p=7}trow(I))v/4.
 # Any two primitives differ by a kernel vector of AA. Test row span exactly.
 AA=np.vstack([rho(g,32)-np.eye(5,dtype=np.int64) for g in G]);row=(trow(G[0])+int(p==7)*trow(G[1]))%32
 vv=solve(AA.T,row,32);assert vv is not None and np.array_equal(AA.T@vv%32,row)
 return True

def signs_at_p(T,d,ys,orient,case):
 # Fix the compatible actual leading roots for the three marked coordinates.
 # Remaining choices overapproximate actual decomposition embeddings.
 z8,s2=T.roots(orient);f=T.f
 cr=[T.root(PARAMS[0],2),T.pow(T.root(PARAMS[1],8),-1),T.root(PARAMS[2],4)]
 tr=[s2,T.lambda_eighth(z8,s2),f(0,1,1)]
 os=[]
 for a,b,n in zip(cr,tr,(2,8,4)):
  zz=T.F.pow(z8,8//n);opts=[j for j in range(n) if T.mul(a,(0,T.F.pow(zz,j)))==b];assert len(opts)==1;os.append(opts[0])
 if T.p==5 and (os[1]%2 or os[2]%2!=case%2):return []
 # the actual affine x=2 beta uses Kummer moduli 4,16,16,4,2,4 (or smaller).
 # offsets at F multiply p-1, and all square-root choices use their parity.
 moduli=(4,16,16,4,2,4);mods=[max(2,m//gcd(T.p-1,m)) for m in moduli]
 opts=[range(o,max(n,m),n) for o,n,m in zip(os,(2,8,4),mods[:3])]+[range(m) for m in mods[3:]]
 # Use true Tate splitting twist (normalized by d=1 mod4 on marked frame).
 B0=T.frame0;B=(B0[0],B0[1]*d,B0[2],B0[3]*d)
 G=[mm(mm(inv(B,128),g,128),B,128) for g in ((T.p,0,0,1),(1,2,0,1))];G=[tuple((-x if g[3]%4==3 else x)%128 for x in g) for g in G]
 assert check_primitive_independence(T.p,tuple(G))
 W=T.w_orbit(s2,good_signs()[0]);norm=[]
 for gidx,g in enumerate(G):
  A=T.sign(T.div(T.act(T.r,gidx),T.r));B=T.sign(T.div(T.act(T.s,gidx),T.s));assert A==g[2]//2%2 and B==g[1]//2%2
  h=[T.sign(T.div(T.act(W[2*(i^B)+(j^A)],gidx),W[2*i+j])) for i,j in product(range(2),repeat=2)]
  assert (sum(h)%2)==(A^B^((g[0]-1)//2%2))
  assert (h[0]^h[1],h[0]^h[2])==good_signs()[3][tuple(x%8 for x in g)],('actual rowcol mismatch',T.p,d,ys,orient,gidx,g,h)
  norm.append((A,B,h[0]^h[1],h[0]^h[2],h[0]))
 ks=[T.kodd(x) for x in PARAMS];out=[]
 for off in product(*opts):
  K=[tuple((orient*ks[i][gi]*SIGNS[i]+(det(g,32)-1)*off[i])%32 for i in range(6)) for gi,g in enumerate(G)]
  if any(any((ki-e)%s for ki,e,s in zip(k,eps6(g),STEP)) for g,k in zip(G,K)):continue
  XX=[COC[case](g,k) for g,k in zip(G,K)];AA=np.vstack([rho(g,32)-np.eye(5,dtype=np.int64) for g in G]);vv=solve(AA,np.concatenate(XX),32)
  assert vv is not None and np.array_equal(AA@vv%32,np.concatenate(XX))
  fo=[int(trow(g)@vv%32) for g in G];assert all(x%4==0 for x in fo)
  fo=[x//4 for x in fo];base=[];chars=[]
  for gi,g in enumerate(G):
   a,b,c,e=g;R=b//2*pow(a,-1,8)%8;L=c//2*pow(a,-1,8)%8;Y,Z=proj(XX[gi]);assert (Y-L)%4==0
   A,B,row,col,h00=norm[gi];C=A^B^((a-1)//2%2);U=(Y-L)//4%2^(L//2%2);V=R//2%2^Z
   al=U^col^(A*C);be=V^row;chars.append((al,be));Theta=h00^(A*row)^((A+1)*Z%2);base.append((F0(g)+4*Theta-fo[gi])%8)
  # Fix the actual global basis square roots; each norm-pair root is then a rational factor times their product.
  basis=[T.i4]
  for x,s,o in zip(PARAMS,SIGNS,off):
   a=T.pow(T.root(x,2),s);basis.append(T.neg(a) if o%2 else a)
  assert basis[1]==s2 and T.pow(basis[2],-1)==T.r and basis[3]==T.s
  for idx,(cc,al,be,ga,xs,sw) in enumerate(CANDS):
   if cc!=case or any(chars[g]!=(chi(T,al,g),chi(T,be,g)) for g in range(2)):continue
   xi=[]
   for gi in range(2):
    xx=sum(local_norm_sign(T,x,tuple(basis),gi) for x in xs)+sum(chi(T,x,gi)*chi(T,y,gi) for x,y in sw);xi.append(xx%2)
   q=tuple((base[i]+4*xi[i]+2*chi(T,ga,i))%8 for i in range(2))
   assert q[1]*(T.p-1)%8==0,('not local char',T.p,case,d,ys,orient,off,idx,q)
   art=((-q[0]) if T.p in (5,43) else q[0]+(q[1] if T.p==7 else 0))%8
   out.append((idx,art,q,tuple(off),orient,d,ys,tuple(chars)))
 return out

def run_local():
 out={}
 for p in (5,7,17,43):
  T=Tame(p);v=[]
  for d,ys in product((1,3),range(2)):
   T.prepare(d,ys)
   if T.mark_sign!=(1,0):continue
   for orient in range(1,32,2):
    if (0,T.F.pow(T.F.zeta,2*pow(orient,-1,8)))!=T.i4:continue
    # e_8(A8,B8)=global zeta8; on the toric-first Tate frame
    # e_8(zeta8,t^(1/4))=local zeta8.
    if orient*det(T.frame0,8)*d%8!=1:continue
    for case in (2,3):v+=signs_at_p(T,d,ys,orient,case)
  out[p]=v
  print('p',p,'local exact tame signs',len(v),'candidate/art sets',[(i,sorted({r[1] for r in v if r[0]==i})) for i in range(len(CANDS))],flush=True)
 for i,c in enumerate(CANDS):
  vals={0}
  for p in out:vals={(a+b)%8 for a in vals for b in {r[1] for r in out[p] if r[0]==i}}
  print('candidate',i,c[:4],'sum masks',sorted(vals),flush=True)
 return out

# A210 local reciprocity audit, with exactly the pinned auxiliary arrays.
AUX0=[0]*55;AUX0[8]=16;AUX0[13]=16
AUX1=[0]*55
for i in [5,6,10,15,35,36,40]:AUX1[i]=16
# Recover undoubled beta by a parallel section computation, not dividing x mod32.
def make_beta(W):
 AV=np.array(W[:30]).reshape(6,5)%32;BV=np.array(W[30:]).reshape(5,5)[[4,0,1,2,3]]%32
 gg=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[16,2,8,8,16]
 one=((1,0,0,1),np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64))
 def multi(X,Y):
  g,k,x=X;h,v,y=Y
  return mm(g,h,32),(k+det(g,32)*v)%32,(x+rho(g,32)@y)%32
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,np.array(eps6(g)),BV[j])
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
  _,l,x=normal(tuple(a%32 for a in g));d=(np.array(k)-l)%32;assert not np.any(d%STEP);return (x+(d//STEP)@AV)%32
 return coc
BETA={2:[make_beta(w) for w in (W2,AUX0,AUX1)],3:[make_beta(w) for w in (W3,AUX0,AUX1)]}
NORMS=[(1,-1190),(-34,1),(1,-714),(-510,1)]
TORS=[(25585,1),(-1,1),(1290,25585),(1,-1),(1,1290)]
PLACES={3:(Q(96,3440),(0,1,1,0)),5:(Q(215,1536),(0,1,1,-1)),7:(Q(119,3440),(1,0,0,1)),17:(Q(119,3440),(1,0,0,1)),43:(Q(215,1536),(0,1,1,-1))}
def vp(x,p):
 x=Q(x);n=0;assert x
 while x.numerator%p==0:x/=p;n+=1
 while x.denominator%p==0:x*=p;n-=1
 return n,x
def mf(x,m):return x.numerator*pow(x.denominator,-1,m)%m
def kodd(x,p):
 v,u=vp(x,p);u/=vp(PLACES[p][0],p)[1]**v;a=mf(u,p);g=next(i for i in range(2,p) if len({pow(i,j,p) for j in range(p-1)})==p-1)
 return next(j for j in range(p-1) if pow(g,j,p)==a),v
def k2(x,g):
 v,u=vp(x,2);a=mf(u,128);s=0 if a%4==1 else 1;j=next(j for j in range(32) if pow(5,j,128)==(-1)**s*a%128);chi,c2,c5=g
 return (s*((chi-1)//2)+v*c2+j*c5)%32
def h2(a,b):
 v,x=vp(a,2);w,y=vp(b,2);x,y=mf(x,8),mf(y,8);return (((x-1)//2)*((y-1)//2)+v*((y*y-1)//8)+w*((x*x-1)//8))%2
@lru_cache(None)
def cup_matrix(q):
 vals=[];n=4 if q==2 else 1 if q==0 else 2
 for c in NORMS+TORS:
  a=np.zeros((n,5),dtype=np.int64)
  for i in range(2):
   j=1+2*i
   if q==2:
    for t,b in ((0,-1),(1,2),(3,5)):a[t,j]=h2(c[i],b)
   elif q==0:a[0,j]=int(c[i]<0)
   else:
    F,I=kodd(c[i],q);a[0,j]=I;a[1,j]=F+int(q%4==3)*I
  vals.append(a.ravel()%2)
 return np.array(vals,dtype=np.int64)
@lru_cache(None)
def local_mask(p,case,G,K):
 D=np.vstack([rho(g,64)-np.eye(5,dtype=np.int64) for g in G]);mask=0
 for j,co in enumerate(BETA[case]):
  z=2*np.concatenate([co(g,k) for g,k in zip(G,K)])%64;v=solve(D,z,32);assert v is not None
  Q=(z-D@v)%64;assert not np.any(Q%32);Q=Q//32
  if j:assert not np.any(z%32) and not np.any(v)
  if p==2:assert not np.any(Q[10:15])
  bits=cup_matrix(p)@Q%2
  mask|=sum(int(x)<<(9*j+i) for i,x in enumerate(bits))
 return mask

def alphabeta(g,X):
 a,b,c,d=g;Y,Z=proj(X);R=b//2*pow(a,-1,8)%8;L=c//2*pow(a,-1,8)%8;A=c//2%2;B=b//2%2;C=A^B^((a-1)//2%2)
 assert (Y-L)%4==0
 U=(Y-L)//4%2^(L//2%2);V=R//2%2^Z;row,col=good_signs()[3][tuple(x%8 for x in g)]
 return U^col^(A*C),V^row

def local_bits(x,p):
 if p==0:return (int(x<0),)
 if p==2:
  v,u=vp(x,2);a=mf(u,8);return (int(a%4==3),v%2,0,int(a in (3,5)))
 return tuple(k%2 for k in kodd(x,p))

def GKs(p):
 if p==2:
  gs=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)];B0=(0,1,1,0);G=[(g,2*(a+21*b),0,1) for g,a,b in gs];ks=np.array([[k2(x,g) for x in PARAMS] for g in gs])
 elif p==0:B0=(1,0,0,1);G=[(-1,0,0,1)];ks=np.zeros((1,6),dtype=np.int64)
 else:B0=PLACES[p][1];G=[(p,0,0,1),(1,2,0,1)];ks=np.array([kodd(x,p) for x in PARAMS]).T
 seen=set()
 for d in (1,3):
  B=mm(B0,(1,0,0,d),64);gg=[mm(mm(inv(B,64),g,64),B,64) for g in G];gg=tuple(tuple((-x if g[3]%4==3 else x)%64 for x in g) for g in gg)
  E=np.array([eps6(g) for g in gg]);ch=np.array([det(g,64) for g in gg]);sign=np.array(SIGNS)
  for r in range(1,32,2):
   K=r*ks*sign;opts=[[o for o in range(STEP[i]) if np.all((K[:,i]+(ch-1)*o-E[:,i])%STEP[i]==0)] for i in range(6)]
   if any(not a for a in opts):continue
   for o in product(*opts):
    if p==5 and (o[1]%2 or o[2]%2!=1):continue
    k=tuple(map(tuple,(K+(ch-1)[:,None]*np.array(o)[None,:])%32));key=gg,k
    if key in seen:continue
    seen.add(key);yield gg,k

def replay_masks(out):
 for i in (9,11):
  case,al,be,ga,*_=CANDS[i];sets={}
  for p in (2,3,0):
   v=set()
   for G,K in GKs(p):
    chars=tuple(alphabeta(g,COC[case](g,k)) for g,k in zip(G,K));goal=tuple(zip(local_bits(al,p),local_bits(be,p)))
    if chars==goal:v.add((local_mask(p,case,G,K),0))
   sets[p]=v
  for p in (5,7,17,43):
   v=set()
   for ii,art,q,off,r,d,ys,ch in out[str(p)]:
    if ii!=i:continue
    B=mm(PLACES[p][1],(1,0,0,d),64);G=tuple(mm(mm(inv(B,64),g,64),B,64) for g in ((p,0,0,1),(1,2,0,1)));G=tuple(tuple((-x if g[3]%4==3 else x)%64 for x in g) for g in G)
    # Offset reduction modulo the original six steps preserves the A210 pairing.
    K=tuple(tuple((r*kodd(x,p)[gi]*SIGNS[j]+(det(g,32)-1)*(off[j]%STEP[j]))%32 for j,x in enumerate(PARAMS)) for gi,g in enumerate(G))
    v.add((local_mask(p,case,G,K),art))
   sets[p]=v
  print('candidate',i,'local mask/Artin counts',[(p,len(v)) for p,v in sets.items()],flush=True)
  a={(0,0)}
  for p,v in sets.items():a={(m^n,(s+t)%8) for m,s in a for n,t in v}
  vals=sorted(s for m,s in a if m==3)
  print('candidate',i,'global reciprocity surviving sums',vals,flush=True)
  assert vals==([0] if i==9 else []),('reciprocity',i,vals)

if __name__=='__main__':
 import json
 vs,u,v,_=good_signs();print('good frame: signs, row roots, column roots',vs,u,v,flush=True)
 out=run_local()
 expected={5:{8:[1],9:[1],10:[5],11:[1]},7:{0:[2],9:[2]},17:{4:[2],5:[4],6:[0],7:[6],8:[6],9:[0],10:[0],11:[2]},43:{1:[5],9:[5]}}
 assert {p:len(v) for p,v in out.items()}=={5:256,7:256,17:512,43:256}
 for p,v in out.items():
  actual={i:sorted({r[1] for r in v if r[0]==i}) for i in {r[0] for r in v}}
  assert actual==expected[p],(p,actual)
 assert set.intersection(*(set(v) for v in expected.values()))=={9}
 assert sum(v[9][0] for v in expected.values())%8==0
 replay_masks({str(p):v for p,v in out.items()})
 print('AP182: actual candidate case 3, alpha=-51170, beta=42, gamma=1; Artin sum 0 mod 8; d even on pinned pairing inputs.')
