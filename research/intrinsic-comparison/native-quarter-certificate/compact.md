# Full accepted native Q: directed certificate on the last compact region

**Directed certificate for the full quarter comparison.** This note is the outward interval certificate on t∈[-.5,5], d∈[.01,5]. The prior exact analytic strips settle t≤−.5, t≥5 and d≤.01, d≥5. Together these bounds establish the full original accepted Q table in the complete-D/conditional-reverse-rank architecture. It does not upgrade the existing partial native H/M mask or authorize arbitrary adjacent U/D contextual comparisons.

## 1. Exact integrands and directed interval computation

All notation and physical covers are in the [conditional comparison](../sixteen-letter-full-native-quarter-conditional-comparison.md). Let F(y)=[2Φ(y)−1]² for the actual literal Q sum (standardized), b=F(d), s=1−b and g_t(y)=P_native(U>t|Y=y,Q), h_t=1−g_t. The two equivalent difference forms are
    Δ_g=∫_{y>d}min(g_t,b)dF −∫_{y≤d}(g_t−b)_+dF,
    Δ_h=∫_{y≤d}min(h_t,s)dF −∫_{y>d}(h_t−s)_+dF.
Their difference is exactly zero after use of the same marginals.

For .001≤y≤6, subdivide U in [-5,5] into exact rational .01 intervals and Y into 2,800 rational bins. These are the union of the exact native r/q_M interval endpoints (2,580 bins up to y=4), d-grid edges, and increments of 1/80 above 4. In each cell evaluate the exact native G=min(aφ_τ(u),3.2Bφ) and φ_τ(u−ρy) by outward binary64 intervals over both whole coordinates, and then the exact cell pointwise Q central density (φ_τ−r(y)G)_+. The enclosed r(y) is the preset directed r/q_M interval multiplied by enclosed q_M=2T(y); above y=4 use .999996≤r/q_M≤3 from the already accepted cap replay. The a bounds are the prior native template normalization. Multiply by .01 and sum forward or backward to enclose the central lower/upper-U tail pointwise throughout each Y bin. No root crossings or observed U-grid values are used to estimate continuous cell integrals.

For each Y interval [a,b], exterior low U≤−5 uses exactly Q=α n_y, with α=min(1,u²y). After transforming u to positive w≥5, mean μ=−ρy. For upper U≥5 the Gaussian part uses μ=ρy. For fixed α-parameter x and Gaussian mean μ the integral is
    J(x,μ)=T((v−μ)/τ)+x[M(5,μ)−M(v,μ)],   v=max(5,x^−1/2),
    M(v,μ)=(μ²+τ²)T((v−μ)/τ)+τ(v+μ)φ((v−μ)/τ).
This is exact by splitting α at v and integrating truncated normal second moment. On [.001,6] the high Gaussian density at fixed w≥5 increases with y, and the low one decreases, since ρ·6<5. The α factor increases with y. Thus extreme endpoints can be chosen independently: low J(a,−ρb) lower and J(b,−ρa) upper; high J(a,ρa) lower and J(b,ρb) upper. The true high Q part is Gaussian J minus a nonnegative correction bounded above by (16/.936)T(y)B(5)T(5), since K≤2B, Z≥.936 and α≤1; it is also ≥.35 J by the accepted high patch. Take the stronger of the two lower bounds and the Gaussian upper. Add these entire exterior parts to their corresponding central tails and divide by q_Q(y)=2Φ(y)−1 to enclose h and g. Tighten further by exact complement (use the intersection, not an average). Integrated Q Y bin weights are outward differences of actual F at bin edges. No use of native potential approximations beyond the exact directed reference data.

Elementary interval machinery: rational intervals for native log constants via atanh logarithm series; Machin's formula and alternating arctan for π. `phi_pospoint` evaluates exp(−x²/2) by 2048th powering of the order-28 alternating range-reduced enclosure; square 11 times with directed endpoints. For small |z|≤1.5, use alternating exact integral Taylor for Φ. Otherwise bound the normal Mills continued fraction by starting r_90∈[0,90/|z|] and recursing r_k=k/(|z|+r_{k+1}); this comes from positive ratios of integrals I_k=∫₀∞x^k exp(−|z|x−x²/2)dx and I_0=1/(|z|+r_1). Negative tails use exact complement interval. Float conversion is bracketed by adjacent representable values. All supplied square roots use IEEE rounding bracket. Signed interval quotient chooses endpoint ordering on sign. NumPy products and linear accumulation involve only nonnegative terms, at most 2,800 or 1,000 terms, so relative outward cushion 10^−10 exceeds sequential binary64 error by over two orders of magnitude (≤(N+O(1))2^−53/(1−(N+O(1))2^−53)). Add/min tails and signed differences all directed separately. The absolute 10^−290 cushion covers any nonnegative accumulation underflow. Primitive quantities preceding sums use directed U/D on each real operation; no transcendental system approximations are read.

## 2. Whole rectangles, not sampled cuts

T-cut rectangles are [t0,t1] of width .05, from −.5 to 5; h increases in t and g decreases, so exact endpoint whole-Y envelopes give lower h(t0), upper h(t1), lower g(t1), upper g(t0). D-cut boxes [d0,d1] are width .01 from .01 to 1, then .025 through 5. Their axes coincide with exact integration bin edges, not approximate Float64 comparisons (Fraction keys). For the h-form use lower h on y≤d0 and s_min=1−F(d1) as the lower L; use upper h on y>d0 and s_min as the upper R. Explicitly, narrower conditions give lower sums in the positive integral, broader conditions give upper sums in the offending integral, valid simultaneously for every t,d in the box. If upper h on all y>d0 including the true tail is ≤s_min, offending part vanishes and this exact monotonicity check by itself certifies the box. For the g-form use lower g on y>d1 and b_min=F(d0) in the positive part; use upper g on y≤d1 and b_min for the offending part. Each of the two independently certifies the box if its resulting difference is nonnegative.

Virtual Y tails: 0<y<.001 is always left of d; omit it harmlessly from h positive L, but bound its entire g offending integral by min(F(.001), 2A√F(.001)), A=T((t0−ρ·.001)/τ), by g_t≤min(1,A/√F(y)). For y>6 ignore its favorable g positive term. For h offending bound pointwise h_t(y) ≤ T((ρ·6−t1)/τ)/q_Q(6), monotone native conditional Gaussian cap, and multiply the upper positive part by exact upper P_Q(Y>6). These omissions and additions only weaken the certificate. No arrays beyond a finite subrange are presumed to approximate zero.

**Portable replay:** run the Python block below with one argument, the exact text of [ratio envelopes](ratio-data.md) preserved verbatim (the program reads only its JSON block). It checks 110·259=28,490 whole rectangles. Source model constants: accepted capped-template Q and both unchanged tail patches, cited in the neighboring strips; all internal data sources are stated here. The Python block is copied from the second guarded run, whose output is appended below when completed. Independent hostile review should especially check pointwise inequalities before cutoff monotonicity, the bounds for y outside the grid, and the precision/cancellation rationale.

```python
import numpy as np
from fractions import Fraction as Q
import math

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
 # x exact IEEE float >=0; exp(-x^2/2) by 2048th power
 z=(D(D(x*x)/4096),U(U(x*x)/4096))
 if (z[1]>1).any(): raise RuntimeError('exp range')
 t=(np.ones_like(x),np.ones_like(x)); a=t
 for k in range(1,29):
  t=pdiv(pml(t,z),(float(k),float(k)))
  a=add(a,t) if k%2==0 else sub(a,t)
 t=pdiv(pml(t,z),(29.,29.))
 a=(D(a[0]-t[1]),a[1])
 for k in range(11):a=pml(a,a)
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


import base64,zlib,json
def phiI(z):
 loabs=np.where(np.logical_and(z[0]<0,z[1]>0),0,np.minimum(np.abs(z[0]),np.abs(z[1])))
 hiabs=np.maximum(np.abs(z[0]),np.abs(z[1]))
 return phi_pospoint(hiabs)[0],phi_pospoint(loabs)[1]
def phir(z):
 return pdiv(phiI(pdiv(z,tau)),tau)
def mint(a,b):return np.minimum(a[0],b[0]),np.minimum(a[1],b[1])
def ar(l):
 z=np.array([float(i) for i in l]); return D(z),U(z)
def arpos(l):
 z=np.array([float(i) for i in l]); return np.maximum(0.,D(z)),U(z)
def intsum(a,axis=-1):
 assert a[0].shape[axis]<100000
 return np.maximum(0.,D(np.sum(np.maximum(0.,a[0]),axis=axis)*(1-1.e-10))),U(np.sum(np.maximum(0.,a[1]),axis=axis)*(1+1.e-10))

# BINARY64 outward interval arrays; positive cumulative sums have <4000 terms.
def z64(a):
 x=np.asarray(a,dtype=float);return D(x),U(x)
def xq(a): return (a,a)
def phiI(z):
 loabs=np.where(np.logical_and(z[0]<0,z[1]>0),0,np.minimum(np.abs(z[0]),np.abs(z[1])))
 hiabs=np.maximum(np.abs(z[0]),np.abs(z[1]))
 shape=hiabs.shape
 return phi_pospoint(hiabs.ravel())[0].reshape(shape),phi_pospoint(loabs.ravel())[1].reshape(shape)
def tI(z):
 shape=z[0].shape
 a=tailI((z[0].ravel(),z[1].ravel()));return a[0].reshape(shape),a[1].reshape(shape)
def nPhi(z):return pdiv(phiI(pdiv(z,tau)),tau)
def pp(a):return np.maximum(a[0],0.),np.maximum(a[1],0.)
def imax(a,b):return np.maximum(a[0],b[0]),np.maximum(a[1],b[1])
def imin(a,b):return np.minimum(a[0],b[0]),np.minimum(a[1],b[1])
def qY(y):return clip(sub((1.,1.),pml((2.,2.),tI(y))))
def FQ(y):z=qY(y);return clip(pml(z,z))
def ar(xs):
 v=np.array([float(i) for i in xs]);return D(v),U(v)
def weight(l,r):
 return clip(sub(FQ(ar(r)),FQ(ar(l))))
def truncated(u,m):
 z=pdiv(sub(u,m),tau)
 return add(pml(add(pml(tau,tau),mul(m,m)),tI(z)),mul(pml(tau,add(u,m)),phiI(z)))
def atail(y,m):
 w=imax((5.,5.),pdiv((1.,1.),(D(np.sqrt(y[0])),U(np.sqrt(y[1])))))
 return add(tI(pdiv(sub(w,m),tau)),pml(y,pp(sub(truncated((5.,5.),m),truncated(w,m)))))
def outer(vY):
 yl=(vY[0],vY[0]); yr=(vY[1],vY[1]); signL=neg(mul(rho,yr)); signH=neg(mul(rho,yl))
 azL=atail(yl,signL)[0];azH=atail(yr,signH)[1]
 hzL=atail(yl,mul(rho,yl))[0];hzH=atail(yr,mul(rho,yr))[1]
 xsub=pml(pml((8.,8.),tI(vY)),pml(pdiv((2.,2.),rat(Q(936,1000))),pml(tI(pdiv(mul(rho,(5.,5.)),tau)),tI((np.array(5.),np.array(5.))))))
 return (azL,azH),(np.maximum(pml(rat(Q(35,100)),(hzL,hzL))[0],D(hzL-xsub[1])),hzH)
def cumsum0(x,rev=False):
 a,b=x
 if rev:a=a[:,::-1];b=b[:,::-1]
 vv=(np.maximum(0.,D(D(np.cumsum(a,axis=1)*(1-1.e-10))-1.e-290)),U(U(np.cumsum(b,axis=1)*(1+1.e-10))+1.e-290))
 zero=np.zeros((a.shape[0],1))
 return (np.c_[zero,vv[0]][:,::-1],np.c_[zero,vv[1]][:,::-1]) if rev else (np.c_[zero,vv[0]],np.c_[zero,vv[1]])
def profile(Yedges,rL0,rH0):
 nu=1000
 us=[Q(-5)+Q(i,100) for i in range(nu+1)]
 uED0,uED1=ar(us);uL=uED0[:-1];uH=uED1[1:];uslab=(uL[None,:],uH[None,:])
 a0=(rat(Q("1.113018035411834716796875"))[0],rat(Q("1.113018035650253295898438"))[1])
 B=tI(pdiv(mul(rho,uslab),tau))
 gf=imin(pml(a0,nPhi(uslab)),pml(rat(Q("3.2")),pml(B,phiI(uslab))))
 ys0,ys1=ar(Yedges)
 Y=(ys0[:-1],ys1[1:]);m=len(Y[0])
 dout=[[] for _ in range(4)]
 for a in range(0,m,24):
  sl=slice(a,a+24); yy=(Y[0][sl],Y[1][sl]);vY=(yy[0][:,None],yy[1][:,None]); qM=pml((2.,2.),tI(vY));qQ=clip(sub((1.,1.),qM))
  r=pml((rL0[sl,None],rH0[sl,None]),qM)
  nd=nPhi(sub(uslab,mul(rho,vY)))
  z=pp(sub(nd,pml(r,gf)));vn=pml(z,rat(Q(1,100)))
  h,g=cumsum0(vn),cumsum0(vn,rev=True); lt,rt=outer(yy)
  h=clip(pdiv(add(h,(lt[0][:,None],lt[1][:,None])),qQ));g=clip(pdiv(add(g,(rt[0][:,None],rt[1][:,None])),qQ))
  # Both tails should sum to one; use independently valid complements to tighten outward.
  hc=clip(sub((1.,1.),g));gc=clip(sub((1.,1.),h))
  for j, v in enumerate([np.maximum(h[0],hc[0]),np.minimum(h[1],hc[1]),np.maximum(g[0],gc[0]),np.minimum(g[1],gc[1])]):
   dout[j].append(v)
 return us,[np.vstack(a) for a in dout]
def dsetup(CE,YY):
 u={y:i for i,y in enumerate(YY)}
 ls=CE[:-1];hs=CE[1:]; 
 f0=FQ(ar(ls));f1=FQ(ar(hs)); 
 b0=f0[0];s1=clip(sub((1.,1.),f1))[0]
 lidx=np.array([u[k] for k in ls]);hidx=np.array([u[k] for k in hs]);
 return ls,hs,b0,s1,lidx,hidx
def sumL(v):return np.maximum(0.,D(D(np.sum(v,axis=1)*(1-1.e-10))-1.e-290))
def sumH(v):return U(U(np.sum(v,axis=1)*(1+1.e-10))+1.e-290)
def diag(Y, us, hh, CE, ts):
 n=len(Y)-1
 px=weight(Y[:-1],Y[1:])
 sT=clip(sub((1.,1.),FQ(ar([Y[-1]]))))[1][0]
 stiny=FQ(ar([Y[0]]))[1][0];tinyS=U(np.sqrt(stiny))
 ls,ds,b0,s1,li,hi=dsetup(CE,Y)
 need=np.arange(n)[None,:]
 lev={u:i for i,u in enumerate(us)}
 gl=need<hi[:,None];hl=need<li[:,None]
 wlow=px[0][None,:];whi=px[1][None,:]
 out=[]; cols=[]; minimum=1.; exactly_zero=0; hform=0; gform=0
 hbL,hbH,gbL,gbH=hh
 for a,b in zip(ts[:-1],ts[1:]):
  u0,u1=lev[a],lev[b]
  # h_t increases in t, g_t decreases in t. y above 6 is always on right.
  hh0=hbL[:,u0][None,:];hh1=hbH[:,u1][None,:]; gg0=gbL[:,u1][None,:];gg1=gbH[:,u0][None,:]
  vTail=tI(pdiv(sub(mul(rho,z64(np.array([6.]))),ar([b])),tau))[1][0]
  vTail=U(vTail/qY(z64(np.array([6.])))[0][0])
  th=pml((2.,2.),tI(pdiv(sub(ar([a]),mul(rho,ar([Y[0]]))),tau)))[1][0]
  ptiny=min(stiny,U(th*tinyS))
  HdL=sumL(np.where(hl,np.minimum(hh0,s1[:,None])*wlow,0.))
  HdH=U(sumH(np.where(~hl,np.maximum(0.,U(hh1-s1[:,None]))*whi,0.))+U(sT*np.maximum(0.,U(vTail-s1))))
  GdL=sumL(np.where(~gl,np.minimum(gg0,b0[:,None])*wlow,0.))
  GdH=U(sumH(np.where(gl,np.maximum(0.,U(gg1-b0[:,None]))*whi,0.))+ptiny)
  dz=np.maximum(D(HdL-HdH),D(GdL-GdH))
  # Exact activation shortcut when all right high h values are at most s_1.
  zero=np.all(np.where(~hl,hh1<=s1[:,None],True),axis=1)&(vTail<=s1)
  dz=np.where(zero,np.maximum(0.,dz),dz)
  assert np.all(np.isfinite(dz))
  exactly_zero+=int(np.sum(zero));hform+=int(np.sum(D(HdL-HdH)>0));gform+=int(np.sum(D(GdL-GdH)>0))
  if np.any(~zero): minimum=min(minimum,float(np.min(dz[~zero])))
  neglist=np.where(dz<0)[0]
  cols.append(list(map(int,neglist)))
  out.append([float(a),float(b),len(neglist),float(np.min(dz)),[float(ls[j]) for j in neglist[::max(1,len(neglist)//8)]]])
 print('boxes automatically by zero h',exactly_zero,'positive h form',hform,'positive g form',gform,'min margin outside automatic zeros',minimum,flush=True)
 return out,cols

import json,sys
from pathlib import Path
trs=json.loads(Path(sys.argv[1]).read_text().split('```json')[1].split('```')[0])
rnd=[];ix=0;z=0
for f,t,n in [(Q(".001"),Q(".01"),90),(Q(".01"),Q(".1"),90),(Q(".1"),Q(1),900),(Q(1),Q(4),1500)]:
 for j in range(n):
  d,w=trs[ix];ix+=1;z+=d
  rnd.append((f+(t-f)*Q(j,n),f+(t-f)*Q(j+1,n),Q(z,10**8),Q(z+w,10**8)))
assert ix==2580
CE=[Q(i,100) for i in range(1,101)]+[Q(1)+Q(i,40) for i in range(1,161)]
YY=sorted(set([v for a in rnd for v in a[:2]]+CE+[Q(4)+Q(i,80) for i in range(161)]))
rL=[];rH=[];ix=0
for a,b in zip(YY[:-1],YY[1:]):
 if a>=4:
  rL.append(Q(".999996"));rH.append(Q(3))
 else:
  while a>=rnd[ix][1]:ix+=1
  c,d,l,h=rnd[ix];assert c<=a and b<=d;rL.append(l);rH.append(h)
ts=[Q(-1,2)+Q(i,20) for i in range(111)]
import time
assert (len(YY),len(CE),len(ts))==(2801,260,111)
tt=time.time();print('start',len(YY),len(CE),len(ts),flush=True)
us,hh=profile(YY,ar(rL)[0],ar(rH)[1]);print('p done secs',time.time()-tt,flush=True)
assert np.all(hh[0]<=hh[1]) and np.all(hh[2]<=hh[3])
out,bad=diag(YY,us,hh,CE,ts)
print('diag secs',time.time()-tt,'failing boxes',sum(len(q) for q in bad),flush=True)
print('failed rows',[row for row in out if row[2]],flush=True)
assert not any(bad)

```

## Guarded exact outward run receipt

```text
start 2801 260 111
p done secs 12.062479257583618
boxes automatically by zero h 5797 positive h form 18890 positive g form 26610 min margin outside automatic zeros 1.654505963795794e-08
diag secs 15.150195837020874 failing boxes 0
failed rows []
```
The three form counts overlap; total tested boxes is 28,490. Every box outside the automatic zero-h class has a directed comparator margin at least 1.6545·10^-8. The 5,797 automatic cases have the stronger exact pointwise vanishing condition on the native offending part and require no strict numerical gap. The computed h and g interval arrays also passed all lower ≤ upper coherence checks before certification. The portable script below the proof reads the same literal 2,580 delta-coded rational rows as the guarded run, whose launcher supplied those parsed rows inline (no other data were changed).

## Finite transfer and scope

Combine the four analytically covered exterior strips (big/small D, t≤−.5, t≥5) with this compact run. For each fixed finite coarse partition of the actual Q U,Y grids, only U thresholds at coarse edges are needed; conditional expectation of g_t inside Y bins reduces the literal lower Fréchet positive-part count by Jensen at each coarse D edge and does not change the auxiliary rectangle. Blend a vanishing amount of the exact product Q law at the same coarse margins for strictly feasible nontrivial cuts, fit the exact finite physical Y-bin marginals and rational U flags within the reserves, and put the correct literal fine Y-atom masses inside each bin independently of U conditional on the bin. At fixed U, source LHS of (⋆) is convex in b, auxiliary RHS affine within one Y bin, so all fine D thresholds satisfy the same source comparison; by ordinary positive-part interpolation no sampled-threshold assumption enters this finite step. Exact reflected rank overlaps then implement the true original literal physical Q input conditional on private Q output Y′. Use joint coarse U conventions on Q and all nonquarter types, while Q and nonquarter marginals may differ as prescribed. The actual literal and private Y coordinates are independent; conditional anti-rank is not an assumption that they are equal or a re-use of the old unconditional anti-rule. Equal counts within the complete private D panel and same-type opposite products carry by the actual two rooted permutations. No claim is made for nonquarter native pairing below the existing retained mask, arbitrary fine-anchor subsets, all nonbit flags, or the full sixteen-letter gate.
