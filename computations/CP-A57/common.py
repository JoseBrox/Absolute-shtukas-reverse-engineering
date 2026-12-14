import itertools as it
from math import comb
import numpy as np
m=16

def dual(g,m=16):
 a,b,c,d=g; z=pow(a*d-b*c,-1,m); a,b,c,d=[x*z%m for x in (d,-b,-c,a)]
 return np.array([[sum(comb(4-j,k)*comb(j,i-k)*a**(4-j-k)*c**k*b**(j-i+k)*d**(i-k) for k in range(max(0,i-j),min(i,4-j)+1))%m for i in range(5)] for j in range(5)],dtype=np.int64)
P=np.array([[0,0,0,0],[0,4,8,0],[0,4,0,0],[1,0,0,0],[4,0,0,8]])
mods=np.array([16,4,2,2]); V=list(it.product(*map(range,mods))); zero=(0,)*4

def encode(x):
 x=np.array(x)%16; assert x[0]==0 and x[2]%4==0 and (x[1]-x[2])%8==0 and (x[4]-4*x[3])%8==0
 return (int(x[3]),int(x[2]//4),int((x[1]-x[2])//8%2),int((x[4]-4*x[3])//8%2))
def act(g):
 return np.array([encode(x) for x in (dual(g)@P).T]).T
gens=[(1,0,2,1),(15,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]
As=[act(g) for g in gens]
def groupgen(gs,mods=mods):
 S={zero}
 for x in gs:
  old=list(S); y=np.array(x)%mods
  while tuple(y) not in S:
   S.update(tuple((np.array(u)+y)%mods) for u in old); y=(y+x)%mods
 return S

def image(A,W): return {tuple((A@v)%mods) for v in W}
def comm(W): return groupgen([tuple(((A-np.eye(4,dtype=int))@v)%mods) for A in As for v in W]+[tuple(2*np.array(v)%mods) for v in W])
pack=lambda vv: sum(int(b)<<i for i,b in enumerate(vv))

def matmul(g,h,m=16):
 a,b,c,d=g;e,f,u,v=h;return ((a*e+b*u)%m,(a*f+b*v)%m,(c*e+d*u)%m,(c*f+d*v)%m)
def matinv(g,m=16):
 a,b,c,d=g;z=pow(a*d-b*c,-1,m);return tuple(x*z%m for x in (d,-b,-c,a))
def frame(p,s):
 if p==0:return [(15,0,0,1)]
 B=(0,1,1,0) if p in (2,3) else (0,1,1,-1) if p in (5,43) else (1,0,0,1)
 B=matmul(B,(1,0,0,s))
 if p==2: gs=[(chi,2*(a+85*b),0,1) for chi,a,b in [(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]]
 else:gs=[(p,0,0,1),(1,2,0,1)]
 out=[]
 for g in gs:
  g=matmul(matmul(matinv(B),g),B)
  if g[3]%4!=1:g=tuple(-x%16 for x in g)
  out.append(g)
 return out
from fractions import Fraction
S=[2,3,5,7,17,43,0]; units=[-1,2,3,5,7,17,43]
cusps={3:Fraction(96,3440),5:Fraction(215,1536),7:Fraction(119,3440),17:Fraction(119,3440),43:Fraction(215,1536)}
def vp(a,p):
 a=Fraction(a);v=0
 while a.numerator%p==0:a/=p;v+=1
 while a.denominator%p==0:a*=p;v-=1
 return v,a

def local_bits(x,p):
 if p==0:return [int(x<0)]
 if p==2:
  v,u=vp(x,2);r=u.numerator*pow(u.denominator,-1,8)%8;sg=int(r%4==3);a=int((-1)**sg*r%8==5);return [sg,v%2,0,a]
 v,u=vp(x,p);t=cusps[p];y=x/t**v;y=Fraction(y);r=y.numerator*pow(y.denominator,-1,p)%p;return [int(pow(r,(p-1)//2,p)==p-1),v%2]
# ensure dyadic gen bits
def kernel(rows,n):
 piv={}
 for x in rows:
  while x:
   i=x.bit_length()-1
   if i in piv:x^=piv[i]
   else:piv[i]=x;break
 out=[]
 for j in range(n):
  if j not in piv:
   x=1<<j
   for i,r in sorted(piv.items()):
    if (r&x).bit_count()%2:x|=1<<i
   out.append(x)
 return out

def span(b):
 out=[0]
 for x in b:out += [v^x for v in out]
 return set(out)

def bits(x,d):return [(x>>i)&1 for i in range(d)]

# original A210 W[3] literal
W3=[8,0,0,0,24,0,16,8,16,4,4,0,8,0,0,4,0,8,0,0,8,0,0,0,8,4,0,8,0,0,0,0,0,0,0,4,8,8,0,0,4,0,8,8,0,5,0,0,0,0,4,0,0,0,1]
# rho primal as transpose of dual(inv(g)), with det twist
rho=lambda g,m: (int(g[0]*g[3]-g[1]*g[2])*dual(matinv(g,m),m).T)%m

def eps6(g):
 a,b,c,d=g;q=(a*d-b*c)%8
 return np.array([int(q in (3,5)),(c//2+2*((a-1)//2)*(1-(c//2)%2))%4,(b//2+2*((d-1)//2)*(1-(b//2)%2))%4,0,0,0])
STEP=np.array([2,4,4,1,1,1]);AV=np.array(W3[:30]).reshape(6,5);BV=np.array(W3[30:]).reshape(5,5)[[4,0,1,2,3]]
from functools import lru_cache
gg=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[16,2,8,8,16];one=((1,0,0,1),np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64));
def multi(X,Y):
 g,k,x=X;h,l,y=Y
 return matmul(g,h,32),(k+(g[0]*g[3]-g[1]*g[2])*l)%32,(x+rho(g,32)@y)%32
pw=[]
for j,g in enumerate(gg):
 a=[one];h=(g,eps6(g),BV[j])
 for _ in range(ords[j]):a.append(multi(a[-1],h))
 pw.append(a)
logs={pow(5,i,32):i for i in range(8)}
@lru_cache(None)
def normal(g):
 a,b,c,d=g;ai=pow(a,-1,32);s=int(a%4==3);i=c*ai%32//2;j=b*ai%32//2;u=logs[(-a if s else a)%32];v=logs[(a*d-b*c)*ai%32];Z=one
 for t,l in enumerate([i,s,u,v,j]):Z=multi(Z,pw[t][l])
 assert Z[0]==g
 return Z

def beta(g,k):
 _,l,x=normal(tuple(a%32 for a in g));d=(k-l)%32;assert not np.any(d%STEP);return (x+(d//STEP)@AV)%32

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

PAR=[Fraction(2),Fraction(96,215),Fraction(119,215),Fraction(3),Fraction(5),Fraction(7)]
def kodd(x,p):
 v,_=vp(x,p);u=x/cusps[p]**v;r=u.numerator*pow(u.denominator,-1,p)%p;g=next(i for i in range(2,p) if len({pow(i,j,p) for j in range(p-1)})==p-1)
 return next(j for j in range(p-1) if pow(g,j,p)==r),v

def k2(x,g):
 v,u=vp(x,2);a=u.numerator*pow(u.denominator,-1,128)%128;s=int(a%4==3);j=next(j for j in range(32) if pow(5,j,128)==(-1)**s*a%128);chi,c2,c5=g
 return (s*((chi-1)//2)+v*c2+j*c5)%32

def data(p):
 if p==2:
  gs=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]
  return (0,1,1,0),[(a,2*(b+21*c),0,1) for a,b,c in gs],np.array([[k2(x,g) for x in PAR] for g in gs])
 if p==0:return (1,0,0,1),[(-1,0,0,1)],np.zeros((1,6),dtype=np.int64)
 B=(0,1,1,0) if p==3 else (0,1,1,-1) if p in (5,43) else (1,0,0,1)
 return B,[(p,0,0,1),(1,2,0,1)],np.array([kodd(x,p) for x in PAR],dtype=np.int64).T

# local Hilbert on generator bits

def hilbits(p,a,b):
 if p==0:return int(a[0])*int(b[0])%2
 if p==2:return int(a[0]*b[0]+a[1]*b[3]+a[3]*b[1])%2
 return int(a[0]*b[1]+a[1]*b[0]+((p-1)//2)*a[1]*b[1])%2

def local_cob(p,gs):
 # V/V[2] invariants boundary in V[2], as 8 e_1,...8 e_4
 AA=[act(g) - np.eye(4,dtype=np.int64) for g in gs];Q=set()
 for v in V:
  ds=[tuple((A@v)%mods) for A in AA]
  if all(u[0]%8==0 and u[1]%2==0 for u in ds):
   # use physical coordinate vector. a=8a0,c=2c0 etc
   vv=[tuple((P@np.array(u)%16//8)[1:]) for u in ds];Q.add(pack([x for row in vv for x in row]))
 return Q

def linearrow(p,pat,n):
 H=np.array(bits(pat,n*4)).reshape(n,4);r=0
 for j in range(4):
  for i,u in enumerate(units):
   if hilbits(p,local_bits(u,p),H[:,j]):r|=1<<(j*7+i)
 return r

