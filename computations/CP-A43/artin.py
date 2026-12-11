"""Four-place compact-support Artin evaluation. Exact leading tame monomials.
Uses the pinned A210 primitive cochains, A234 scalar identity, the explicit
cyclic 16-isogeny eighth root (lambda8.py) and the short norm identities.
All possible compatible local frame and root-of-unity orientations are kept.
"""
from good_chars import *
from fractions import Fraction as Q
from collections import Counter
from math import isqrt
# Explicit norm relations for normalized (alpha,beta)=(-2*25585,42), gamma=1.
NORM=[(2,34,6,1,1),(-1505,21,7,2,17),(10965,-10965,0,1,1)]
UNITS=(-1,2,3,5,7,17,43)
def mask(a):
 a=Q(a);z=int(a<0)
 for i,p in enumerate(UNITS[1:],1):
  z|=((vp(a,p)[0]%2)<<i)
 # This routine is used only for the indicated rational S-squareclasses.
 return z
def outer(a,b):
 a,b=mask(a),mask(b)
 return sum(1<<(7*i+j) for i in range(7) for j in range(7) if a>>i&1 and b>>j&1)
J=outer(25585,-51170)^outer(42,1290)
for a,b,x,y,z in NORM:assert x*x-a*y*y==b*z*z;J^=outer(a,b)
SWAPS=[]
for i in range(7):
 assert (J>>(8*i))&1==0
 for j in range(i+1,7):
  assert (J>>(7*i+j))&1==(J>>(7*j+i))&1
  if J>>(7*i+j)&1:SWAPS.append((i,j))
print('normalized exact norm identities',NORM,'swap correction',SWAPS)

class Tame:
 def __init__(self,p):
  self.p=p;self.N=p*p-1;self.G=next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1)
  self.n=next(n for n in range(2,p) if pow(n,(p-1)//2,p)==p-1)
  self.one=(1,0)
  self.H=next((a,b) for a,b in product(range(p),repeat=2) if (a or b) and self.pow((a,b),p+1)==(self.G,0) and len({self.pow((a,b),j) for j in range(self.N)})==self.N)
  self.logs={self.pow(self.H,j):j for j in range(self.N)};assert len(self.logs)==self.N
  self.it=self.N//4;self.zt=self.N//8
  a=self.pow(self.H,self.zt);b=self.pow(self.H,-self.zt);v=self.add(a,b);assert self.mul(v,v)==(2,0)
  self.s2t=self.logs[v]
 def mul(self,x,y):
  a,b=x;c,d=y;p=self.p;return ((a*c+self.n*b*d)%p,(a*d+b*c)%p)
 def add(self,x,y):return ((x[0]+y[0])%self.p,(x[1]+y[1])%self.p)
 def pow(self,x,e):
  e%=self.N;z=self.one
  while e:
   if e&1:z=self.mul(z,x)
   x=self.mul(x,x);e//=2
  return z
 def mono(self,x):
  L,v=kodd(Q(x),self.p,PLACES[self.p][0]);return (Q(v),Q(L*(self.p+1)))
 def prod(self,x,y):return (x[0]+y[0],x[1]+y[1])
 def quot(self,x,y):return (x[0]-y[0],x[1]-y[1])
 def powm(self,x,e):return (x[0]*e,x[1]*e)
 def neg(self,x):return (x[0],x[1]+self.N//2)
 def eq(self,x,y):return x[0]==y[0] and (x[1]-y[1])%self.N==0
 def root(self,x):return self.powm(x,Q(1,2))
 def unit(self,e):return (Q(0),Q(e))
 def rootunity(self,e):return self.unit(Q(self.N)*e)
 def addm(self,x,y):
  if x[0]<y[0]:return x
  if y[0]<x[0]:return y
  # In the only equal-valuation cases (rational plus a quadratic
  # monomial) both leading residues belong to F_{p^2}.
  assert x[1].denominator==y[1].denominator==1
  z=self.add(self.pow(self.H,int(x[1])),self.pow(self.H,int(y[1])))
  return None if z==(0,0) else (x[0],Q(self.logs[z]))
 def act(self,x,v,k):
  # F^v I^k on tame leading monomials. Negative Frobenius powers
  # use inverses mod the full finite root order; denominators are dyadic.
  e=x[1]+k*self.N*x[0];den=e.denominator;assert den&(den-1)==0
  scale=pow(self.p,v,self.N*den)
  return (x[0],e*scale)
 def sign(self,x,y):
  assert x[0]==y[0],(self.p,x,y)
  e=(x[1]-y[1])%self.N
  assert e in (0,self.N//2),(self.p,x,y,e)
  return int(e!=0)
 def orientation(self,ori):
  zg=self.zt*pow(ori,-1,8);ig=2*zg
  a=self.pow(self.H,zg);b=self.pow(self.H,-zg);s2g=self.logs[self.add(a,b)]
  assert self.mul(self.pow(self.H,s2g),self.pow(self.H,s2g))==(2,0)
  eps2=self.sign(self.unit(s2g),self.unit(self.s2t))
  return zg,ig,s2g,eps2
 def leads(self,ori):
  p=self.p;zg,ig,s2g,eps2=self.orientation(ori)
  # All formulas are in terms of the true t, with t/p as in A210.
  if p in (7,17):
   r=self.mono(-1);s=self.prod(self.mono(4),(Q(1,2),Q(0)))
   delta0=s;delta1=self.neg(s)
   # v0 = sqrt2_g * i_g * f0(A8)*f1(A8+B4)
   col=self.prod(self.mono(-4),self.prod(self.unit(ig),(Q(1,2),Q(eps2*self.N//2))))
   # w=v/(sqrt2_g i_g f1(A8)) has lead -eps2, eps=-1 at good frame.
   w=self.mono(1 if eps2 else -1)
  else:
   assert p in (5,43)
   r=self.prod(self.mono(Q(-1,4)),(Q(-1,2),Q(0)))
   s=self.prod(self.mono(Q(1,4)),(Q(-1,2),Q(self.it)))
   delta0=self.addm(r,s);delta1=self.addm(r,self.neg(s));assert delta0 and delta1
   col=self.prod(self.mono(Q(-1,4)),(Q(-1,2),Q(s2g+ig+self.it)))
   # u~(1/2)t^-1/4, v~(1/2)t^-3/8, f1/f0~1, eps=-1.
   w=self.prod(self.mono(-1),(Q(-1,8),Q(-s2g)))
  assert self.eq(self.powm(col,2),self.prod(delta0,delta1))
  assert self.eq(self.powm(w,8),self.mono(Q(96,215)))
  r8=self.quot(self.unit(3*zg),w)
  assert self.eq(self.powm(r8,8),self.mono(Q(215,96)))
  return r,s,delta0,delta1,col,r8
 def offset(self,root,x,m,ori):
  can=self.powm(self.mono(x),Q(1,m))
  return next(j for j in range(m) if self.eq(root,self.prod(can,self.rootunity(Q(j*pow(ori,-1,m),m)))))
 def sqrtbasis(self,ori,r,s):
  zg,ig,s2g,eps2=self.orientation(ori)
  return [self.unit(ig),self.unit(s2g),self.powm(r,-1),s,self.root(self.mono(3)),self.root(self.mono(5)),self.root(self.mono(7))]
 def sqrt_rat(self,a,roots):
  # Global multiplicative convention: choose the roots of the rational
  # basis (-1,2,lambda^-1,mu,3,5,7) and the positive rational factor.
  pars=[Q(-1),Q(2),Q(215,96),Q(119,215),Q(3),Q(5),Q(7)]
  w=mask(a)
  for bits in range(128):
   d=Q(1);m=self.unit(0)
   for j,x in enumerate(pars):
    if bits>>j&1:d*=x;m=self.prod(m,roots[j])
   if mask(d)!=w:continue
   rat=Q(a)/d;assert rat>0
   n=isqrt(rat.numerator);q=isqrt(rat.denominator);assert n*n==rat.numerator and q*q==rat.denominator
   m=self.prod(m,self.mono(Q(n,q)));assert self.eq(self.powm(m,2),self.mono(a));return m
  raise AssertionError('basis')
 def normsign(self,a,b,x,y,z,roots,v,k):
  sa=self.sqrt_rat(a,roots);sb=self.sqrt_rat(b,roots)
  T=self.prod(self.mono(y),sa)
  if x:
   X=self.mono(x);C=self.addm(X,T)
   if C is None:
    C1=self.addm(X,self.neg(T));assert C1 is not None
    C=self.quot(self.mono(b*z*z),C1)
  else:C=T
  h0=self.root(C);h1=self.quot(self.prod(self.mono(z),sb),h0)
  assert self.eq(self.powm(h1,2),self.quot(self.mono(b*z*z),C))
  swap=self.sign(self.act(sa,v,k),sa)
  # g acts on source-indexed root h_swap for target 0.
  return self.sign(self.act(h1 if swap else h0,v,k),h0)
 def primitive(self,ori,g,X,v,k,r,s,d0,d1,col):
  A,B=chiA(g),chiB(g);assert A==0
  h0=self.root(d0);h1=self.quot(col,h0);assert self.eq(self.powm(h1,2),d1)
  h=self.sign(self.act(h1 if B else h0,v,k),h0)
  roots=self.sqrtbasis(ori,r,s)
  # xi is the explicit binary cochain, not just its cohomology class.
  xi=0
  for a,b,x,y,z in NORM:xi^=self.normsign(a,b,x,y,z,roots,v,k)
  chars=[self.sign(self.act(self.sqrt_rat(a,roots),v,k),self.sqrt_rat(a,roots)) for a in UNITS]
  for i,j in SWAPS:xi^=chars[i]*chars[j]
  # At rec(mu), chi_lambda=0 by Steinberg, so Theta=h00+Z.
  assert chars[0]==chiS(g) and chars[1]==chi2(g)
  assert self.sign(self.act(r,v,k),r)==A and self.sign(self.act(s,v,k),s)==B
  Y,Z=proj(X);return (F0(g)+4*(h^Z^xi))%8,h,xi,Z

# Exact local arithmetic in all full frame choices. Actual E[128] matrix
# is needed for the primitive contraction (not an arbitrary mod64 lift).
def matgen(p,s):
 B0=PLACES[p][1];B=mm(B0,(1,0,0,s),128)
 gs=[mm(mm(inv(B,128),g,128),B,128) for g in ((p,0,0,1),(1,2,0,1))]
 return [tuple((-a if g[3]%4==3 else a)%128 for a in g) for g in gs]
def F0(g):
 a=g[0]%32
 if a%4==3:a=-a%32
 return [pow(5,i,32) for i in range(8)].index(a)

def powpair(g,k,e):
 def mul(X,Y):
  g,k=X;h,l=Y;return mm(g,h,128),(k+det(g,32)*l)%32
 if e<0:g,k=inv(g,128),(-pow(det(g,32),-1,32)*k)%32;e=-e
 a=((1,0,0,1),np.zeros(6,dtype=np.int64));b=(g,k)
 while e:
  if e&1:a=mul(a,b)
  b=mul(b,b);e//=2
 return a

def run(p):
 Tm=Tame(p)
 # kodd returns (unit discrete log, valuation)
 L,v=kodd(Q(119,215),p,PLACES[p][0]);it=v*((p-1)//2)-L
 sgn=np.array([1,-1,1,1,1,1]);_,_,raw=local_data(p);base=raw*sgn
 coc=make_coc(3);stats=Counter();detail=[];valid=0
 for sw in (1,3):
  gs=matgen(p,sw);es=np.array([eps6(g) for g in gs]);chi=np.array([det(g,32) for g in gs])
  for ori in range(1,32,2):
   r,s,d0,d1,col,r8=Tm.leads(ori)
   can=Tm.powm(Tm.mono(Q(96,215)),Q(-1,8))
   ol=next(j for j in range(8) if Tm.eq(r8,Tm.prod(can,Tm.rootunity(Q(j*pow(ori,-1,8),8)))))
   om0=Tm.offset(s,Q(119,215),2,ori)
   zg,ig,s2g,eps2=Tm.orientation(ori);o2=Tm.offset(Tm.unit(s2g),2,2,ori)
   for om in (om0,om0+2):
    off=np.array([o2,ol,om,0,0,0]);K=(ori*base+(chi-1)[:,None]*off)%32
    if np.any((K-es)%STEP):continue
    if p==5 and (ol%2 or om%2!=1):continue
    # Check actual lambda inverse eighth-root phases directly in tame
    # monomials (the inverse log is retained, not reduced to [0,p-2]).
    zeta8=Tm.rootunity(Q(pow(ori,-1,8),8))
    for i,(vf,ii) in enumerate(((1,0),(0,1))):
     assert Tm.eq(Tm.quot(Tm.act(r8,vf,ii),r8),Tm.powm(zeta8,int(K[i,1])))
    X=[coc(g,k) for g,k in zip(gs,K)]
    # The normalized actual alpha,beta are fixed on all generators.
    if tuple(alphabeta(g,x) for g,x in zip(gs,X))!=tuple((f,i) for f,i in zip(local_char(-51170,p),local_char(42,p))):continue
    D=np.vstack([rho(g,32)-np.eye(5,dtype=np.int64) for g in gs]);vv,err=solve(D,np.array(X).ravel(),32);assert vv is not None
    assert not np.any((D@vv-np.array(X).ravel())%32)
    g1,k1=powpair(gs[0],K[0],v);g2,k2=powpair(gs[1],K[1],it)
    g=mm(g1,g2,128);kk=(k1+det(g1,32)*k2)%32;xx=coc(g,kk)
    assert np.array_equal(xx,(rho(g,32)-np.eye(5,dtype=np.int64))@vv%32)
    # Primitive independence: row t(g_art) annihilates the entire
    # joint invariant kernel modulo32, certified by a row-span solve.
    coef,err=solve(D.T,trow(g),32);assert coef is not None
    assert np.array_equal(coef@D%32,trow(g))
    # Dropped offsets act by coboundaries of these actual translation
    # vectors; projected x and the Artin contraction are unchanged.
    AV=2*np.array(W[3][:30]).reshape(6,5)%32
    for j in range(6):
     w=AV[j]*(2 if j==1 else 1)%32
     assert trow(g)@w%32==0
     for gg in gs:assert proj((rho(gg,32)-np.eye(5,dtype=np.int64))@w%32)==(0,0)
    f,h,xi,Z=Tm.primitive(ori,g,xx,v,it,r,s,d0,d1,col)
    t=int(trow(g)@vv%32);assert t%4==0
    art=(f-t//4)%8;stats[art]+=1;valid+=1;detail.append((sw,ori,ol,om,art,f,h,xi,Z,t//4))
 print('p',p,'v',v,'inertia',it,'cases',valid,'Artin values',dict(stats),flush=True)
 for z in detail[:12]:print(' ',z)
 assert (valid,set(stats))=={5:(16,{5}),7:(8,{6}),17:(16,{4}),43:(8,{1})}[p]
 return set(stats)

def local_char(a,p):
 L,v=kodd(Q(a),p,PLACES[p][0]);return L%2,v%2
if __name__=='__main__':
 sets=[run(p) for p in (5,7,17,43)];s={sum(t)%8 for t in product(*sets)}
 assert s=={0}
 print('possible sums',s,'order-two sums',s&{0,4},'d parity = 0')
