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

# 0.001-grid directed integral lower bounds for template cap and exact bracket on normalization.
Xlo=-5;Xhi=5;N=1000
idx=np.arange(Xlo*N,Xhi*N)
xx=(D(idx/N),U(idx/N));xm=(D((idx+.5)/N),U((idx+.5)/N))
PX=(phi_pospoint(np.maximum(np.abs(xm[0]),np.abs(xm[1])))[0],
    phi_pospoint(np.minimum(np.abs(xm[0]),np.abs(xm[1])))[1])
BX=F(neg(pdiv(mul(rho,xm),tau)))
AB=pml(PX,BX)
ps=pdiv(xm,tau)
GX=pdiv((phi_pospoint(np.maximum(abs(ps[0]),abs(ps[1])))[0],phi_pospoint(np.minimum(abs(ps[0]),abs(ps[1])))[1]),tau)
Cc=rat(Q(16,5))
def mint(a,b):return np.minimum(a[0],b[0]),np.minimum(a[1],b[1])
aslow=rat(Q(1112,1000));ashigh=rat(Q(1114,1000))
GG=mint(pml(aslow,GX),pml(Cc,AB))
GH=mint(pml(ashigh,GX),pml(Cc,AB))
# Absolute log Lipschitz of both Bφ and φτ is <11 on [-5,5].
FL=D(1-U(11/(2*N))); FH=U(1/FL)
tl=U(U(np.sum(GG[1])*(1+1e-10))/N*FH)
th=D(D(np.sum(GH[0])*(1-1e-10))/N*FL)
print('coarse norm a bounds',tl,th,flush=True)
# Tight exact normalization with crossing bracket and separate primitive sums, if first-order bounds too wide.
# A global second derivative bound is available for smooth template branches and only a single cut interval is lost.
def phiI(z):
 loabs=np.where(np.logical_and(z[0]<0,z[1]>0),0,np.minimum(np.abs(z[0]),np.abs(z[1])))
 hiabs=np.maximum(np.abs(z[0]),np.abs(z[1]))
 return phi_pospoint(hiabs)[0],phi_pospoint(loabs)[1]
def phir(z):
 return pdiv(phiI(pdiv(z,tau)),tau)
def boundlog(a,b,v):
 x=a# unused helper
def normT(a):
 # On a single sign-tested interval near the crossing use arbitrary capacity bounds.
 br=add(mul((1.,1.),xm),rat(Q(1,2*N)))
 bl=sub(xm,rat(Q(1,2*N)))
 # interval for g ratios across the whole x bin, evaluate monotone g0/(Bφ) at its two endpoints.
 ratioleft=pdiv(phir(bl),pml(F(neg(pdiv(mul(rho,bl),tau))),phiI(bl)))
 ratioright=pdiv(phir(br),pml(F(neg(pdiv(mul(rho,br),tau))),phiI(br)))
 L=pml(a,ratioright)[1]<Cc[0]
 H=pml(a,ratioleft)[0]>Cc[1]
 # integrate smooth integrands via midpoint, second derivative <60 on both branch densities times a or C.
 TL=mint(pml(a,GX),pml(Cc,AB))
 # ambiguous cells: first-order relative envelope; usually only one.
 amb=~(L|H)
 A0=D(np.sum(TL[0][~amb])*(1-1e-10)/N-60*10/(24*N*N))
 A1=U(np.sum(TL[1][~amb])*(1+1e-10)/N+60*10/(24*N*N))
 return D(A0+D(np.sum(TL[0][amb])/N*FL)),U(A1+U(np.sum(TL[1][amb])/N*FH))
print('tight a bracket',normT(aslow),normT(ashigh),flush=True)
assert normT(aslow)[1]<1. and normT(ashigh)[0]>1.
# lower g integral from u_i to +5, using first-order pointwise envelope.
gi=D(D(GG[0]*FL)/N)
gup=D(np.cumsum(gi[::-1])[::-1]*(1-1e-10))
gup=np.r_[gup,0.]
# outward interval primitive native C_y over [segment left, cut].
def cert_at(y,c,startpos=False):
 yy=rat(y); rr=mul(rho,yy)
 q=pml((2.,2.),tailI((np.array([yy[0]]),np.array([yy[1]]))))
 ixL=5000 if startpos else 0
 # find a crossing bracket for the exact monotone ratio f_y/(q*g_*), evaluating g as bounded template.
 def pair(i):
  u=rat(Q(i+Xlo*N,N)); v=sub(u,rr)
  c0=pdiv(phir((np.array([v[0]]),np.array([v[1]]))),q)
  p0=phir((np.array([u[0]]),np.array([u[1]])))
  b0=pml(F(neg(pdiv(mul(rho,(np.array([u[0]]),np.array([u[1]]))),tau))),phiI((np.array([u[0]]),np.array([u[1]]))))
  template=(mint(pml(aslow,p0),pml(Cc,b0))[0][0],mint(pml(ashigh,p0),pml(Cc,b0))[1][0])
  r0=pdiv(c0,template)
  return r0[0][0],r0[1][0]
 from scipy.special import ndtr
 yr=float(y); sqr=np.sqrt(2*np.pi); rr0=.6369; tt0=.771; a0=1.113
 kx=np.arange(ixL,10001); xx0=kx/N-5
 cp=np.exp(-.5*((xx0-rr0*yr)/tt0)**2)/(tt0*sqr)
 gr=np.minimum(a0*np.exp(-.5*(xx0/tt0)**2)/(tt0*sqr),3.2*ndtr(-rr0*xx0/tt0)*np.exp(-.5*xx0**2)/sqr)
 ic=int(np.searchsorted(cp/(gr*2*ndtr(-yr)),float(c)))+ixL
 cl,ch=rat(c)
 left=max(ixL,ic-2)
 while left>ixL and pair(left)[1]>cl:left=max(ixL,left-3)
 right=min(10000,ic+2)
 while right<10000 and pair(right)[0]<ch:right=min(10000,right+3)
 # left limit means no known native at all; right limit means no guaranteed cap above.
 leftx=rat(Q(left+Xlo*N,N)); ul=rat(Q(ixL+Xlo*N,N))
 def PP(z):
  z=pdiv(sub(z,rr),tau)
  a=F((np.array([z[0]]),np.array([z[1]]))); b=tailI((np.array([z[0]]),np.array([z[1]])))
  return a,b
 a,b=PP(leftx);cc,dd=PP(ul)
 si=max(0.,sub(a,cc)[0][0],sub(dd,b)[0][0])
 return D(D(si/q[1][0])+D(rat(c)[0]*gup[right]))

bounds=[(Q(1,1000),Q(1,200),Q(21,10)),(Q(1,200),Q(1,50),Q(9,5)),(Q(1,50),Q(2,25),Q(3,2)),(Q(2,25),Q(1,4),Q(32,25)),(Q(1,4),Q(4),Q(59,50))]
pieces=0
def cov(a,b,c,depth=0):
 global pieces
 vl=cert_at(a,c); hh=rat(b-a)[1]
 if D(vl*D(1-U(rat(Q(537,100))[1]*hh)))>1.:
  pieces+=1;return
 if depth==15: raise RuntimeError(a,b,c,vl)
 m=(a+b)/2
 cov(a,m,c,depth+1);cov(m,b,c,depth+1)
for a,b,c in bounds:
 cov(a,b,c)
 print('through',b,pieces,flush=True)
assert cert_at(Q(4),Q(3),True)>1.
# On [0,.001], analytic finite max f/g ≤4.5 from h(κ·5) ≤ κ·5+1/(κ·5).
# This last bound uses nearest smaller a only if native branch dominates (much smaller).
v=(Q(9,2)*Q(1,1000)*Q(2,5))
upper=rat(v)[1]
for a,b,c in bounds+[(Q(4),Q(12),Q(3))]:
 al=tailI((np.array([rat(a)[0]]),np.array([rat(a)[1]])))
 bl=tailI((np.array([rat(b)[0]]),np.array([rat(b)[1]]))) if b!=12 else (np.array([0.]),np.array([0.]))
 upper=U(upper+U(rat(c)[1]*U(U(al[1][0]*al[1][0])-D(bl[0][0]*bl[0][0]))))
print('upper integrated R',upper,flush=True)
assert upper<.35

