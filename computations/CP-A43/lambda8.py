"""Explicit eighth root of lambda in the actual 16-division field.
Exact reduction at the pinned split good prime 2857, using the cyclic
2-isogeny chain. No global class-group calculation.
"""
from good_chars import *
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
 def inv(self):
  z=pow((self.a*self.a-n*self.b*self.b)%p,-1,p);return F(self.a*z,-self.b*z)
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
I=F(i4)

def chain(P16,ig):
 P8=ec(P16,P16);r=ec(P8,P8)[0];assert r*r==lam
 # On swapped curve X=-x, use two successive isogenies and translations.
 def one(P):
  X=-P[0];return (X+r)**2/X
 a1=1+r*r-6*r;b1=-4*r*(1-r)**2
 X8=one(P8);assert X8**2==b1
 root2=2*X8+a1
 u=ig*f0(P8)
 if (1+u)**4!=root2:u=-u;eps=-1
 else:eps=1
 assert (1+u)**4==root2 and u*u==-r
 X16=one(P16);Z=X16+a1+b1/X16-root2
 assert Z*Z==root2*8*u*(1+u*u)
 v=Z/(2*(1+u)**2);assert v*v==2*u*(1+u*u)
 return u,v,eps
u,v,eps=chain(A16,I);print('A16',A16,'B16',B16,'u',u,'v',v,'epsilon',eps)

# Determine the normalized alpha character directly on the actual mod16 image.
# For a choice of primitive zeta8 squaring to i4, choose the reference sqrt2
# and multiply the inverse eighth root by zeta8^j (j odd).
zs=[F(a) for a in range(p) if a*a%p==i4];assert len(zs)==2
COC3=make_coc(3)
# Gamma(16) mod32 fixes the projected x: exact generator checks.
for g in [(17,0,0,1),(1,16,0,1),(1,0,16,1),(1,0,0,17)]:
 assert proj(COC3(g,np.zeros(6,dtype=np.int64)))==(0,0)
G=[g for g in product(range(16),repeat=4) if g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1]
# precompute w_g for each zeta8 sign; root of unity equality in this good
# residue field implies equality for the actual algebraic roots.
found=[]
for zeta in zs:
 s2=zeta+zeta**-1;w=v/(s2*I*f1(A8));assert w**8==lam
 values=[]
 for g in G:
  P=pts[g[0],g[2]];P8=ec(P,P);ig=I**det(g,8);sg=s2*(-1)**chi2(g);ug,vg,eg=chain(P,ig);assert eg==eps
  wg=vg/(sg*ig*f1(P8));assert wg**8==lam
  values.append((g,w/wg))
 for j in (1,3,5,7):
  errs=[];diffs=set()
  for g,a in values:
   ratio=a*zeta**(j*(det(g,8)-1));k=next(k for k in range(8) if ratio==zeta**k)
   e=np.array(eps6(g));assert (k-e[1])%4==0;e[1]=k
   # alpha uses Y only, independent of all other radical values.
   a,b=alphabeta(g,COC3(g,e));target=chiS(g)^chi2(g)^chiB(g);diffs.add(a^target)
   if a!=target:errs.append(g)
  print('zeta8',zeta,'j',j,'alpha error count',len(errs),'bits',diffs)
  if not errs:found.append((zeta.a,j))
assert eps==-1 and found==[(1133,3),(1133,7)]
assert (F(1133)+F(1133)**-1)==200
print('normalized eighth root verified on',len(G),'marked mod16 matrices')
