import numpy as np
from fractions import Fraction as Q
import math
D=lambda x:np.nextafter(x,-np.inf)
U=lambda x:np.nextafter(x,np.inf)
def rat(q):
 x=float(q);return D(x),U(x)
def add(a,b):return D(a[0]+b[0]),U(a[1]+b[1])
def sub(a,b):return D(a[0]-b[1]),U(a[1]-b[0])
def mul(a,b):
 z=np.broadcast_arrays(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]);return D(np.minimum.reduce(z)),U(np.maximum.reduce(z))
def pml(a,b):return np.maximum(0.,D(np.maximum(a[0],0.)*np.maximum(b[0],0.))),U(a[1]*b[1])
def pdiv(a,b):return D(np.where(a[0]>=0,a[0]/b[1],a[0]/b[0])),U(np.where(a[1]>=0,a[1]/b[0],a[1]/b[1]))
def neg(a):return -a[1],-a[0]
def clip(a):return np.maximum(a[0],0.),np.minimum(a[1],1.)
def logfrac(t):
 b=sum((2*t**(2*j+1)/Q(2*j+1) for j in range(60)),Q(0))
 return b,b+2*t**121/(1-t*t)
def atanfrac(t):
 b=sum(((-1)**j*t**(2*j+1)/Q(2*j+1) for j in range(31)),Q(0))
 return b-t**63/63,b
l2=logfrac(Q(1,3));l3=logfrac(Q(1,2))
pr=(1-Q(3,8)*l3[1]/l2[0],1-Q(3,8)*l3[0]/l2[1])
pa,pb=rat(pr[0])[0],rat(pr[1])[1]
rho=(D(np.sqrt(pa)),U(np.sqrt(pb)))
tau=(D(np.sqrt(D(1-pb))),U(np.sqrt(U(1-pa))))
ap,bp=atanfrac(Q(1,5)),atanfrac(Q(1,239))
pi=(rat(16*ap[0]-4*bp[1])[0],rat(16*ap[1]-4*bp[0])[1])
C=pdiv((1.,1.),(D(np.sqrt(D(2*pi[0]))),U(np.sqrt(U(2*pi[1])))))
def phi_pospoint(x):
 # x exact IEEE float >=0; exp(-x^2/2) by 128th power
 z=(D(D(x*x)/256),U(U(x*x)/256))
 if (z[1]>1).any(): raise RuntimeError('exp range')
 t=(np.ones_like(x),np.ones_like(x)); a=t
 for k in range(1,29):
  t=pdiv(pml(t,z),(float(k),float(k)))
  a=add(a,t) if k%2==0 else sub(a,t)
 t=pdiv(pml(t,z),(29.,29.))
 a=(D(a[0]-t[1]),a[1])
 for k in range(7):a=pml(a,a)
 return pml(C,a)
def tailpoint(x):
 # normal survival for exact floating inputs, signed
 xo=np.abs(x); pos=(x>=0.)
 choose=xo<=1.5; i0=np.where(choose)[0]; i1=np.where(~choose)[0]
 lo=np.empty_like(xo);hi=np.empty_like(xo)
 if len(i0):
  a0=xo[i0];Z=(D(a0*a0),U(a0*a0));t=(a0,a0);r=t
  for k in range(1,30):
   t=pdiv(pml(pml(t,Z),(float(2*k-1),float(2*k-1))),(float((2*k)*(2*k+1)),float((2*k)*(2*k+1))))
   r=add(r,t) if k%2==0 else sub(r,t)
  t=pdiv(pml(pml(t,Z),(59.,59.)),(3660.,3660.))
  # omitted k=30 is positive, denominator 60*61=3660
  b=pml(C,(r[0],U(r[1]+t[1])))
  lo[i0]=D(.5-b[1]); hi[i0]=U(.5-b[0])
 if len(i1):
  a0=xo[i1]
  L=np.zeros_like(a0);H=U(90/a0)
  for n in range(89,0,-1):
   L,H =D(float(n)/U(a0+H)),U(float(n)/D(a0+L))
  m0=(D(1/U(a0+H)),U(1/D(a0+L)))
  b=pml(phi_pospoint(a0),m0)
  lo[i1],hi[i1]=b
 return np.maximum(np.where(pos,lo,D(1-hi)),0.),np.minimum(np.where(pos,hi,U(1-lo)),1.)
def tailI(a):
 return tailpoint(a[1])[0],tailpoint(a[0])[1]
def F(a): return tailI(neg(a))
def m1(a,b): return np.minimum(a[0],b[0]),np.minimum(a[1],b[1])
from functools import lru_cache
@lru_cache(None)
def mids(lim,N):
 # y= (2k+1)/(2N) for k integer
 k=np.arange(-lim*N,lim*N)
 hh=(2*k+1)/(2*N)
 return (D(hh),U(hh)),hh
def boost(y,N):
  y0,y1=y
  xa=(np.minimum(abs(y0),abs(y1)),np.maximum(abs(y0),abs(y1)))
  qm=pml((2.,2.),tailI(xa))
  B=mul(rho,y)
  vm=F(pdiv(sub((-5.,-5.),B),tau))
  vp=tailI(pdiv(sub((5.,5.),B),tau))
  extraN=m1(pml(rat(Q(49,100)),qm),vm)
  extraP=pml(rat(Q(3,10**6)),qm)
  lower_d=(np.where(y1<-.04,sub(qm,extraN)[0],np.where(y0>.04,sub(qm,extraP)[0],sub(qm,add(vm,vp))[0])),
           np.where(y1<-.04,sub(qm,extraN)[1],np.where(y0>.04,sub(qm,extraP)[1],sub(qm,add(vm,vp))[1])))
  phi=(phi_pospoint(xa[1])[0],phi_pospoint(xa[0])[1])
  wm=np.where(y1<0,3.,1.)
  return B,vm,lower_d,phi,wm
@lru_cache(None)
def bcache(N):
 y,ym=mids(9,N);return y,boost(y,N)
def check(t,N=1000):
 y,(B,V,d0,ph,W)=bcache(N)
 a=clip(sub(F(pdiv(sub(t,B),tau)),V))
 # every midpoint lies strictly inside one log-Lipschitz piece.
 AC=D(D(np.sum(D(D(np.minimum(d0[0],a[0])*ph[0])*W))*(1-1.e-10))/N)
 RC=U(U(np.sum(U(2*U(a[1][:9*N]*ph[1][:9*N])))*(1+1.e-10))/N)
 h0=U(1./N)
 AC=D(AC*D(1-U(35*h0/2)))
 RC=U(RC/D(1-U(21*h0/2)))
 RC=U(RC+U(2*tailpoint(np.array([9.]))[1][0]))
 return AC,RC,D(AC-RC)

def checksuf(t,N=1000):
 y,(B,V,d0,ph,W)=bcache(N)
 a=clip(sub(F(pdiv(sub(t,B),tau)),V))
 b=clip(sub(F(pdiv(sub((5.,5.),B),tau)),F(pdiv(sub(t,B),tau))))
 y0,y1=y
 xa=(np.minimum(abs(y0),abs(y1)),np.maximum(abs(y0),abs(y1)))
 q=pml((2.,2.),tailI(xa))
 h0=U(1./N); lower=D(1-U(21*h0/2)); upper=U(1/D(1-U(19*h0/2)))
 qhi=U(U(q[1]*ph[1])*upper)
 alo=D(D(a[0]*ph[0])*lower)
 diff=np.maximum(0.,U(qhi-alo))
 C=U(U(np.sum(U(diff*W))*(1+1.e-10))/N)
 bt=tailpoint(np.array([9.]))[1][0]
 C=U(C+U(4*U(bt*bt)))
 R=D(D(np.sum(D(2*D(b[0][:9*N]*ph[0][:9*N])))*(1-1.e-10))/N*lower)
 return R,C,D(R-C)

# Carry a certificate for every real t in [-5,5/2], not just grid cuts.
# No optional internal B=1/3 cut is necessary for this.
@lru_cache(None)
def endpoint(t):
 if t==Q(-5):return 0.,0
 tI=rat(t)
 for N in [1000,2500,5000,10000,20000]:
  ans=(check(tI,N) if t<=1 else checksuf(tI,N))
  if ans[-1]>0:return ans[-1],N
 raise RuntimeError(('endpoint',t,N,ans))

def gaperror(a,b):
 # Upper error E such that affine interpolation lower minus theta(1-theta)*E
 am,bm=rat(a),rat(b)
 span=U(F((np.array([bm[0]]),np.array([bm[1]])))[1][0]-F((np.array([am[0]]),np.array([am[1]])))[0][0])
 maxabs=max(abs(am[0]),abs(am[1]),abs(bm[0]),abs(bm[1]))
 philow=phi_pospoint(np.array([maxabs]))[0][0]
 return U(U(span*span)/philow)

pieces=[]
def cover(a,b,depth=0):
 ga,na=endpoint(a);gb,nb=endpoint(b)
 e=gaperror(a,b)
 if a==Q(-5):
  # theta*gb - e*theta*(1-theta) is strictly positive.
  slack=D(gb-e)
 else:
  slack=D(min(ga,gb)-U(e/4))
 if slack>0:
  pieces.append((a,b,ga,gb,slack,max(na,nb),depth))
  return
 if depth>=10:raise RuntimeError(('cover',a,b,ga,gb,e))
 s=(a+b)/2
 cover(a,s,depth+1);cover(s,b,depth+1)

T=[Q(j,4) for j in range(-20,-12)]+[Q(j,12) for j in range(-36,31)]
assert T[0]==-5 and T[-1]==Q(5,2)
for a,b in zip(T,T[1:]):
 cover(a,b)
 print('through',str(b),'pieces',len(pieces),'maxDepth',max(r[-1] for r in pieces),'maxN',max(r[-2] for r in pieces),flush=True)
assert all(pieces[i][1]==pieces[i+1][0] for i in range(len(pieces)-1))
report=min(pieces,key=lambda r:r[4])
print('ALL CONTINUUM',len(pieces),endpoint.cache_info(),'min slack',report,'first',pieces[0],flush=True)

