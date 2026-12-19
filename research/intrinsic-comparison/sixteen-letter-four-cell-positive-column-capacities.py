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

def ex(x):return float(x),float(x)
def intB(a,b,N=20000):
 ar=np.arange(N)*2.+1.
 frac=(D(ar/(2*N)),U(ar/(2*N)))
 width=sub(b,a)
 y=add(a,pml(frac,width))
 j=F(neg(pdiv(mul(rho,y),tau)))
 py=(phi_pospoint(np.maximum(np.abs(y[0]),np.abs(y[1])))[0],
     phi_pospoint(np.where(y[0]*y[1]<=0.,0.,np.minimum(np.abs(y[0]),np.abs(y[1]))))[1])
 zp=pml(j,py)
 h=pdiv(width,(float(N),float(N)))
 hm=(D(1-U(18*h[1]/2)),U(1/D(1-U(18*h[1]/2))))
 zz=(D(np.sum(zp[0])*(1-1.e-10)),U(np.sum(zp[1])*(1+1.e-10)))
 return pml(pml(zz,h),hm)
def iaF(x):
 return tuple(z[0] for z in F((np.array([x[0]]),np.array([x[1]]))))
def iaTail(x):return iaF(neg(x))
def vv(x):return np.array([x[0]]),np.array([x[1]])
ss=(rat(Q(52138393,10**8))[0],rat(Q(52138394,10**8))[1]);left=rat(Q(-1,5))
assert iaF(pdiv(mul(rho,(ss[0],ss[0])),tau))[1]<rat(Q(2,3))[0]
assert iaF(pdiv(mul(rho,(ss[1],ss[1])),tau))[0]>rat(Q(2,3))[1]
Q9=(0.,iaTail(ex(9))[1])
P1=intB(ex(-9),left)
P0=add(intB(ss,ex(9)),Q9)
P5=add(intB(ex(1),ex(9)),Q9)
DL=sub(pml(rat(Q(4,3)),P1),iaF(pdiv(left,tau)))
D0=sub(sub(ex(1),pml(rat(Q(4,3)),add(sub(iaF(ss),iaF(left)),pml(ex(3),P0)))),iaF(pdiv(left,tau)))
DR=sub(sub(ex(1),pml(ex(4),P0)),iaF(pdiv(ss,tau)))
DE=sub(pml(rat(Q(132,100)),iaTail(ex(5))),iaTail(pdiv(ex(5),tau)))
DU=sub(sub(ex(1),pml(ex(4),P5)),iaF(pdiv(ex(1),tau)))
Cd=pdiv(phi_pospoint(np.array([1.])) , phi_pospoint(np.array([0.])))
# at u=1, use direct directed enclosure of 4 B φ / φ_τ.
def pnorm_single(poscoord):
 return (phi_pospoint(np.array([poscoord[1]]))[0][0],phi_pospoint(np.array([poscoord[0]]))[1][0])
rat1=pdiv(pml(pml(ex(4),iaTail(pdiv(rho,tau))),pnorm_single(ex(1))),pdiv(pnorm_single(pdiv(ex(1),tau)),tau))
print('D1 D2 D3 D4 D5 ratio@1',DL,D0,DR,DE,DU,rat1)
assert min(DL[0],D0[0],DR[0],DU[0])>0.001 and DE[0]>3e-7 and rat1[1]<1.
print('universal central native nearzero capacity gaps pass')


assert DE[0] > rat(Q(378,10**9))[1]
assert iaTail(pdiv(ex(5),tau))[1] < rat(Q(1,10**9))[0]
assert rat1[1] < rat(Q(886534,10**6))[0]
