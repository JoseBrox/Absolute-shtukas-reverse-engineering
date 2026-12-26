#!/usr/bin/env python3
"""AP28Y N=66 exact regular pure F certificate; NumPy integer matrices only."""

import hashlib,json,sys
inp=json.load(sys.stdin)
pins={
 'w':'23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1',
 'n':'55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c',
 'x':'b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915',
 'd':'4c8f3a525459ba54e687c524b9ab3920cbaf9e98badddade9d66cce2c785da03',
 'q':'9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe',
 'g':'bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731',
 'v':'c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5',
 'z':'8fa408374253eb806b27d5b6eec9b82c07c8c31e19a432a05191fd68b2d822a5'
}
assert set(inp)==set(pins)
assert all(hashlib.sha256(inp[k].encode()).hexdigest()==v for k,v in pins.items())
print("8 exact original and accepted source pins")

from fractions import Fraction as Q
D=10**22
def ceil(a,b): return -((-a)//b)
class I:
    def __init__(self,l,h): assert l<=h; self.l=l; self.h=h
    def __neg__(a): return I(-a.h,-a.l)
    def __add__(a,b):
        b=pt(b); return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b): return a+(-pt(b))
    def __rsub__(a,b): return pt(b)+(-a)
    def __mul__(a,b):
        b=pt(b); L=[x*y for x in (a.l,a.h) for y in (b.l,b.h)]
        return I(min(L)//D,ceil(max(L),D))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=pt(b); assert not b.l<=0<=b.h
        if b.h<0: return (-a)/(-b)
        return a*I(D*D//b.h,ceil(D*D,b.l))
    def __rtruediv__(a,b): return pt(b)/a
def pt(x):
    if isinstance(x,I): return x
    x=Q(x); return I(x.numerator*D//x.denominator,ceil(x.numerator*D,x.denominator))
def hull(a,b): return I(min(a.l,b.l),max(a.h,b.h))
# Machin identity for pi and two consecutive exact alternating partial sums.
def atan(x):
    v=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(32))
    return hull(pt(v),pt(v+x**65/65))
pi=16*atan(Q(1,5))-4*atan(Q(1,239))
C=I(39894228040143267793*100,39894228040143267795*100)
assert (2*pi*pt(Q(C.l,D))*pt(Q(C.l,D))).h < D
assert (2*pi*pt(Q(C.h,D))*pt(Q(C.h,D))).l > D
def gaussian(x,integrate):
    # Monotone tails bounded by consecutive alternating sums (0 <= x <= 1.2).
    x=Q(x,D); assert 0<=x<=Q(6,5)
    z=-x*x/2
    v=Q(0); p=Q(1)
    for j in range(20):
        v+=p*(x/(2*j+1) if integrate else 1);p*=z/(j+1)
    nv=v+p*(x/41 if integrate else 1)
    y=hull(pt(v),pt(nv))*C
    return y+Q(1,2) if integrate else y
def phi(x): return hull(gaussian(x.h,False),gaussian(x.l,False))
def mass(x): return hull(gaussian(x.l,True),gaussian(x.h,True))
def quant_bound(k):
    lo=0; hi=6*D//5
    assert gaussian(lo,True).h < k < gaussian(hi,True).l
    # General rational endpoints may lie between fixed-point ulps. A safely
    # bracketed result to 2e-14 is sufficient; strict comparisons only.
    while hi-lo>2000:
        m=(lo+hi)//2; F=gaussian(m,True)
        if F.h < k:lo=m
        elif F.l > k:hi=m
        else:
            e=20000
            assert gaussian(m-e,True).h<k<gaussian(m+e,True).l
            return I(m-e,m+e)
    return I(lo,hi)
def quant(x): return hull(quant_bound(x.l),quant_bound(x.h))
def det(a):
    x,y,z=a
    return x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0])
def solve(a,b):
    v=det(a);return [det([[b[i] if j==k else a[i][j] for j in range(3)] for i in range(3)])/v for k in range(3)]
def rhs(v):
    a,b,c=v
    return [(-2*(a-b))/3,(8*(a-c))/3,(-2*(b-c))/3]

# AP28K exact verified Gaussian enclosure for the literal EX connector rectangle.
QTA=list(map(quant,[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]))
VBOX=hull(pt(Q(429,1000)),pt(Q(432,1000)))
VL=gaussian(VBOX.l,True).h
VH=gaussian(VBOX.h,True).l
PV=phi(VBOX)
a0,u0,tm=QTA
r=pt(Q(1,192000000));t0=tm-pt(Q(1,96000))
a=hull(a0-Q(5,2)*r,a0+Q(21,8)*r)
u=hull(u0-3*r,u0+3*r)
t=hull(t0-r,t0+r)
A,B,C3=map(mass,[a,u,t])
phA,phU,phT=map(phi,[a,u,t])
ctr=[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]
W=[[A,1-B,pt(0)],[1-A,pt(0),C3],[pt(0),B,1-C3]]
h=solve(W,rhs([x-y for x,y in zip((A,B,C3),ctr)]))
v=[pt(Q(2,3))+x for x in h]
assert all(VL<x.l<x.h<VH for x in v)
def Wder(ap,bp,cp):return [[ap,-bp,pt(0)],[-ap,pt(0),cp],[pt(0),bp,-cp]]

N=66

VV=list(map(quant,v)); PVV=list(map(phi,VV))
for dt in [Q(1,16),Q(-1,16)]:
    xi=Q(1,N)
    du=-((2*A-1)/3+dt*((2*C3-1)/3+xi))/((2*B-1)/3-1+2*xi)
    mp=[phA,phU*du,phT*dt]
    hh=solve(W,[s-sum(c0*d0 for c0,d0 in zip(rr,h))
                for s,rr in zip(rhs(mp),Wder(*mp))])
    vp=[a/b for a,b in zip(hh,PVV)]
    beta=sum((2*b-1)*a/6 for a,b in zip(vp,v))/(-vp[1])
    rho=vp[2]/(-vp[1])
    assert vp[1].h<0<vp[2].l
    assert beta.l>pt(Q(1,8)).h and rho.h<pt(Q(407,100)).l
assert 2*814<25*N and 200*26>25*N
for U in [((1,0),(1,1)),((0,1),(1,7))]:
    assert abs(U[0][0]*U[1][1]-U[0][1]*U[1][0])==1
assert Q(674-431,1000)-6*Q(1,192000000)>Q(242,1000)
assert Q(12,10)-Q(967,1000)+Q(1,96000)+2*Q(1,192000000)<Q(234,1000)
assert Q(11,10)-Q(968,1000)-2*Q(1,192000000)>0
assert Q(968,1000)+2*Q(1,192000000)<Q(11,10)
print("2 directed N66 regular derivative bounds; primitive weighted common projection and pure right guards")

eta=Q(3,1000)
om=r/16
def g(x): return 2*phi(x)+x*(2*mass(x)-1)
def bal(a,u,t):return (g(a)+g(u)+g(t))/3-(1-Q(2,N))*u+t/N
anchor=bal(a0,u0,t0)
def root_u(a,t):
    lo=u0.l-4*r.h
    hi=u0.h+4*r.h
    d=lambda x:bal(a,I(x,x),t)-anchor
    assert d(lo).l>0>d(hi).h
    while hi-lo>4000:
      q=(hi+lo)//2; f=d(q)
      if f.l>0:lo=q
      elif f.h<0:hi=q
      else:
        z=4*max(abs(f.l),abs(f.h))+4000
        assert d(q-z).l>0>d(q+z).h
        return I(q-z,q+z)
    return I(lo,hi)
AL=list(map(quant,[pt(Q(k,480)) for k in (408,404,400)]))
c=[v-AL[2] for v in AL]
def reading(a,t):
    u=root_u(a,t)
    A,B,C3=map(mass,[a,u,t])
    W=[[A,1-B,pt(0)],[1-A,pt(0),C3],[pt(0),B,1-C3]]
    h=solve(W,rhs([x-y for x,y in zip((A,B,C3),ctr)]))
    vl=[quant(pt(Q(2,3))+x) for x in h]
    alpha=sum(c)/3+sum(map(g,AL+vl))/6
    offset=[(al+k,-AL[2],-v+k,v+k) for al,v,k in zip(AL,vl,c)]
    return offset[1],offset[2],N*(alpha-eta)
reads=[
  reading(a0-Q(5,2)*r+om,t0+om/16),
  reading(a0+Q(5,2)*r+om,t0-om/16),
  reading(a0-Q(5,2)*r,t0),
  reading(a0+Q(5,2)*r,t0)]
sbox=hull(pt(Q("3.027378742961")),pt(Q("3.027378742962")))
def demand(a,b):
    return [z-sum(x*y for x,y in zip(pair2,a))-sum(x*y for x,y in zip(pair3,b))
            for pair2,pair3,z in reads]
theta=(31,0,26,7);phi0=(2,0,0,0)
assert sum(theta)==N-2
bh=demand(theta,phi0)
out=(N-26)*sbox+26*(-sbox)
assert out.l>max(x.h for x in bh[:2]) and out.h<max(x.l for x in bh)
def types(n):
  for i in range(n+1):
    for j in range(n+1-i):
      for k in range(n+1-i-j):
        yield (n-i-j-k,i,j,k)

# Precompute the contributions from two identical physical score/charge groups.
def contrib(n,typ):
    bx=list(types(n))
    out={}
    for occ in bx:
        m2=occ[1];m3=occ[2]
        grade=(n-m2-m3)*sbox+m3*(-sbox)
        out[occ]=[sum(x*y for x,y in zip(rr[typ],occ))+grade for rr in reads]
    return out
left=contrib(N-2,0); active=contrib(2,1)
cold=pt(-9); hot=pt(-3)
base=[];events=[]
for L,z in left.items():
  for A,w in active.items():
    i2=L[1]+A[1]
    short=[rr[2]-s-t for rr,s,t in zip(reads,z,w)]
    need=I(max(x.l for x in short),max(x.h for x in short))
    if not i2:
      assert not need.l<=0<=need.h
      if need.h<0:base.append((L,A))
    else:
      need=need/i2
      if need.h<cold.l:base.append((L,A))
      elif need.l<=hot.h:events.append((need.l,need.h,L,A))
events.sort()
groups=[]; right=None
for l,h,L,A in events:
  if right is None or l>right:
    groups.append([]); right=h
  else: right=max(h,right)
  groups[-1].append((L,A))
from collections import Counter
assert (len(base),len(events),len(groups))==(87141,57602,52200)
print("exact N66 closed ranges identified, base/events/groups =",len(base),len(events),len(groups))
assert sorted(Counter(map(len,groups)).items())==[(1,46798),(2,5402)]
print("group size counts",sorted(Counter(map(len,groups)).items()))


# Strict positive actual rank of the primitive common earlier/terminal line.
# phi(3.1)>.003 follows by a geometric upper bound on the positive exp series;
# phi(9)/9 < (2/5)/(9*7^20), since e^2>7, from its positive series.
x=Q(961,200)
exp_poly=sum(x**j / __import__('math').factorial(j) for j in range(33))
first=x**33/__import__('math').factorial(33)
assert (Q(C.l,D)/(exp_poly+first/(1-x/34)))>Q(3,1000)
assert sum(Q(2)**j/__import__('math').factorial(j) for j in range(5))==7
assert Q(2,5)/(9*7**20)<Q(1,10**18)
print("checked primitive physical line positivity by actual Gaussian rank bounds")
import math
import numpy as np
p=1048573
assert all(p%d for d in range(2,math.isqrt(p)+1))
n=3*(N-1)
assert n*(p-1)**2 < 2**63 and (p-1)**3 + (p-1) < 2**63

def mono(n0):
    got={}
    powers_a=[[math.comb(k,j)%p for j in range(k+1)] for k in range(n0+1)]
    powers_b=[[math.comb(k,j)*pow(7,j,p)%p for j in range(k+1)] for k in range(n0+1)]
    q={}
    for occ in types(n0):
        a,b,c,e=occ
        if (c,e) not in q:
            q[c,e]=np.convolve(powers_a[c],powers_b[e])%p
        v=np.zeros(n0+1,dtype=np.int64)
        v[b:b+e+c+1]=q[c,e]
        w=(math.comb(n0,b)*math.comb(n0-b,c)*math.comb(n0-b-c,e))%p
        got[occ]=v,w
    return got
L=mono(N-2); A=mono(2)
def vector(l,a):
    v,w=L[l]; z,t=A[a]
    return np.kron(v,z)%p,(w*t)%p

G=np.zeros((n,n),dtype=np.int64)
for l,a in base:
    v,w=vector(l,a)
    G=(G+w*np.outer(v,v))%p
Id=np.eye(n,dtype=np.int64)

def invert(G):
    Z=np.concatenate((G.copy(),Id.copy()),axis=1)
    for i in range(n):
        nz=np.flatnonzero(Z[i:,i])
        assert len(nz)
        j=i+int(nz[0])
        Z[[i,j]]=Z[[j,i]]
        Z[i]=(Z[i]*pow(int(Z[i,i]),-1,p))%p
        fs=Z[:,i].copy()
        fs[i]=0
        Z=(Z-fs[:,None]*Z[i,:])%p
    assert np.array_equal(Z[:,:n],Id)
    return Z[:,n:]
I0=invert(G)
assert np.array_equal((I0@G)%p,Id)
bad,_=vector(theta,phi0)
cnt=0
def check(I):
    global cnt
    assert int(bad@I[:,0])%p!=0
    cnt+=1

def add(I,v,w):
    z=(I@v)%p
    den=(1+w*int(v@z))%p
    assert den
    k=w*pow(den,-1,p)%p
    return (I-k*(np.outer(z,z)%p))%p
check(I0)
for i,gr in enumerate(groups,1):
    assert len(gr)<=2
    pairs=[vector(*x) for x in gr]
    if len(pairs)==2:
        for v,w in pairs:
            check(add(I0,v,w))
    for v,w in pairs:
        I0=add(I0,v,w)
        G=(G+w*np.outer(v,v))%p
    check(I0)
    if i%4096==0:
       assert np.array_equal((I0@G)%p,Id)
assert np.array_equal((I0@G)%p,Id)
assert cnt==63005
print("checked off-column held dual nonvanishing in",cnt,"exact modular states")
print("symmetric exact Gram includes every original left label; realization remains supplied")
