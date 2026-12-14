# Local Q1->Qh lift diagnostics, with all phase alternatives and norm signs.
from relations import *
from lead3 import p3_lead
from fractions import Fraction as F
from collections import Counter
from math import gcd
M=64
solC=0x142001000;solA=0x16181006
I=(1,0,0,1);one=(I,np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64))
def cup(c,d,sol):return (CM[c][d]&sol).bit_count()%2
def mul1(X,Y):
 g,k,v=X;h,l,w=Y;c=ch(g,k);d=ch(h,l)
 u=(v+rhoQ(g)@w)%pmods;u[2]^=32*cup(c,d,solC);u[3]^=32*cup(c,d,solA)
 return mm(g,h,64),(k+det(g)*l)%64,u
def make(g,k,i):
 v=(P1@bp(g,k))%pmods;v[2]^=32*((solC>>i)&1);v[3]^=32*((solA>>i)&1)
 return g,k,v
gg=[(1,0,2,1),(63,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[32,2,16,16,32]
sp=[];tp=[]
for j,g in enumerate(gg):
 a=[one];h=make(g,eps(g),j+6)
 for i in range(ords[j]):a.append(mul1(a[-1],h))
 sp.append(a)
for j in range(6):
 k=np.zeros(6,dtype=np.int64);k[j]=steps[j];a=[one];h=make(I,k,j)
 for i in range(64//steps[j]):a.append(mul1(a[-1],h))
 tp.append(a)
logs={pow(5,i,64):i for i in range(16)}
@lru_cache(None)
def norm(g):
 a,b,c,d=g;ai=pow(a,-1,64);s=int(a%4==3);i=c*ai%64//2;j=b*ai%64//2;u=logs[(-a if s else a)%64];v=logs[det(g)*ai%64];Z=one
 for t,l in enumerate([i,s,u,v,j]):Z=mul1(Z,sp[t][l])
 assert Z[0]==g
 return Z
@lru_cache(None)
def evR(g,k):
 g=tuple(x%64 for x in g);k=np.array(k,dtype=np.int64);Z=norm(g);t=((k-Z[1])*pow(det(g),-1,64))%64;assert np.all(t%steps==0)
 for j,l in enumerate(t//steps):Z=mul1(Z,tp[j][l])
 assert np.all(Z[1]==k);return Z[2]
# exact tame monomials, in the t-H conventions of IR3
cusps={3:F(96,3440),5:F(215,1536),7:F(119,3440),17:F(119,3440),43:F(215,1536)}
pars=[F(2),F(215,96),F(119,215),F(3),F(5),F(7)]
links={5:[(7,1,2,1),(5,0,0,3)],7:[(1,0,3,1),(3,1,3,3)],17:[(1,0,3,3),(3,1,3,1)],43:[(7,1,0,3),(5,0,2,1)]}
def vp(x,p):
 x=F(x);v=0;assert x
 while x.numerator%p==0:x/=p;v+=1
 while x.denominator%p==0:x*=p;v-=1
 return v,x

def invg(g,m):a,b,c,d=g;z=pow(det(g),-1,m);return tuple(x*z%m for x in (d,-b,-c,a))
def gs0(p,sw):
 B=(0,1,1,0) if p==3 else (0,1,1,-1) if p in (5,43) else (1,0,0,1)
 B=mm(B,(1,0,0,sw),256); gs=[mm(mm(invg(B,256),g,256),B,256) for g in [(p,0,0,1),(1,2,0,1)]];return [tuple((-a if g[3]%4==3 else a)%256 for a in g) for g in gs]
@lru_cache(None)
def setup(p):
 # primitive H in F_p^2, so G=H^(p+1) is the corresponding primitive base unit.
 N=p*p-1;G=next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1)
 ns=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
 def mulq(a,b):x,y=a;u,v=b;return ((x*u+ns*y*v)%p,(x*v+y*u)%p)
 def powq(x,n):
  r=(1,0)
  for _ in range(n):r=mulq(r,x)
  return r
 H=None
 for a in range(p):
  for b in range(1,p):
   x=(a,b)
   if powq(x,p+1)==(G,0) and len({powq(x,i) for i in range(N)})==N:H=x;break
  if H:break
 assert H
 exp=[(1,0)]
 for _ in range(1,N):exp.append(mulq(exp[-1],H))
 log={x:i for i,x in enumerate(exp)}
 return N,G,exp,log
class Tame:
 def __init__(self,p):self.p=p;self.N,self.G,self.exp,self.log=setup(p)
 def rational(self,x):
  v,_=vp(x,self.p);u=F(x)/cusps[self.p]**v;r=u.numerator*pow(u.denominator,-1,self.p)%self.p;return F(v),F(self.log[(r,0)])
 def mul(self,a,b):return a[0]+b[0],(a[1]+b[1])%self.N
 def power(self,a,n):return a[0]*n,a[1]*n%self.N
 def div(self,a,b):return self.mul(a,self.power(b,-1))
 def add(self,a,b):
  if a[0]<b[0]:return a
  if b[0]<a[0]:return b
  # z terms in at most quadratic residue extension when valuations tie
  assert a[1].denominator==b[1].denominator==1
  x,y=self.exp[int(a[1])%self.N];u,v=self.exp[int(b[1])%self.N];w=((x+u)%self.p,(y+v)%self.p)
  return None if w==(0,0) else (a[0],F(self.log[w]))
 def root(self,a,off,ori):return self.mul(self.power(a,F(1,2)),(F(0),F((off%2)*self.N,2)))
 def act(self,a,i):return (a[0],(self.p*a[1] if i==0 else a[1]+self.N*a[0])%self.N)
 def sign(self,a):
  assert a[0]==0 and a[1] in (0,F(self.N,2)),(self.p,a)
  return int(a[1]!=0)
 def bits(self,roots,x,y,z,u,v):
  a=self.rational(x);b=self.mul(self.rational(y),u);z0=self.add(a,b);z1=self.add(a,self.mul(b,(F(0),F(self.N,2))));norm=self.mul(self.rational(z*z),self.power(v,2))
  if z0 is None:z0=self.div(norm,z1)
  if z1 is None:z1=self.div(norm,z0)
  assert self.mul(z0,z1)==norm,(self.p,z0,z1,norm)
  r0=self.power(z0,F(1,2));r1=self.div(self.mul(self.rational(z),v),r0);assert self.power(r1,2)==z1
  out=[]
  for i in range(2):
   bit=self.sign(self.div(self.act(u,i),u));out.append(self.sign(self.div(self.act(r1 if bit else r0,i),r0)))
  return np.array(out,dtype=np.int64)
 def zeta(self,k,o):return F(0),F(self.N*pow(o,-1,k),k)%self.N
 def sqrt2(self,o):return self.add(self.zeta(8,o),self.power(self.zeta(8,o),-1))
 def lead(self,sw,o):
  p=self.p;sg=1 if sw==1 else -1;z=self.zeta(8,o);s2=self.sqrt2(o);i=self.zeta(4,o)
  if p in (7,17):
   r=self.rational(-1);sr=self.mul(self.rational(4),(F(1,2),F(0)));w=self.rational(-1 if s2==self.sqrt2(1) else 1)
  else:
   r=self.mul(self.rational(F(-1,4)),(F(-1,2),F(0)));sr=self.mul(self.rational(F(1,4)),(F(-1,2),F(self.N,4)));w=self.div(self.mul(self.rational(-1),(F(-1,8),F(0))),s2)
  xi=self.div(w,self.power(z,3));x=self.power(xi,2)
  if p in (7,17): M=self.div(self.mul(self.rational(2*sg),(F(1,8),F(0))),s2)
  else:
   y=self.mul(self.mul(self.rational(-sg),x),self.power(self.zeta(8,1),-1));X=self.mul(self.mul(self.rational(F(-1,4)),self.power(self.zeta(16,1),-sw)),(F(sw,8)-1,F(0)));main=X if sw==1 else self.div(self.mul(self.rational(4),self.power(sr,3)),X);vv=self.div(main,self.mul(self.rational(2),self.power(y,2)));M=self.div(vv,self.mul(self.mul(s2,self.rational(sg)),y))
   if self.power(M,2)!=y:return None
  if self.power(M,4)!=sr:return None
  return self.power(xi,-1),M
 def lead_ok(self,sw,o,off):
  r2=self.root(self.rational(2),off[0],o)
  if r2!=self.sqrt2(o):return False
  lead=p3_lead(self,sw,o) if self.p==3 else self.lead(sw,o)
  if lead is None:return False
  base1=self.power(self.rational(F(96,215)),F(-1,8));base2=self.power(self.rational(F(119,215)),F(1,8));rr=(self.mul(base1,self.power(self.zeta(8,o),off[1])),self.mul(base2,self.power(self.zeta(8,o),off[2])))
  return lead==rr
 def normsigns(self,ori,off):
  rt=[self.root(self.rational(x),o,ori) for x,o in zip(pars,off)];rt[1]=self.power(self.root(self.rational(F(96,215)),off[1],ori),-1);r2,rli,rm,r3,r5,r7=rt
  ri=(F(0),F(self.N*pow(ori,-1,4),4));rl=self.power(rli,-1);r21=self.mul(r3,r7);r17=self.mul(self.rational(F(215,4)),self.div(self.mul(rl,rm),self.mul(r2,r21)));r645=self.mul(self.rational(F(215,8)),self.mul(r2,rl));r25585=self.mul(self.rational(215),rm)
  s1=self.bits(rt,1,1,1,ri,r2);s2=self.bits(rt,1,1,1,rl,rm) if False else self.bits(rt,1,1,1,rl,rm) # norm 1-lambda, y=1
  s3=self.bits(rt,2,1,1,r2,r2);s4=self.bits(rt,5,2,1,r2,r17);s5=self.bits(rt,27,1,2,r645,r21);s6=self.bits(rt,161,1,4,r25585,r21)
  return (s1^s2^s6,s1^s2^s3^s4^s5)
Hmods=np.array([16,32,64,256,32])
def rh(g):return (P1@rho(g,256)@Pinv)%Hmods[:,None]

def obstruction(p,G,vs):
 D=tuple(rh(g) for g in G);T=np.eye(5,dtype=np.int64);S=np.zeros((5,5),dtype=np.int64)
 for _ in range(p):S=(S+T)%Hmods[:,None];T=(T@D[1])%Hmods[:,None]
 z=((np.eye(5,dtype=np.int64)-T)@vs[0]+(D[0]-S)@vs[1])%Hmods
 assert all(z[j]==0 for j in (0,1,2,4)) and z[3]%64==0,(p,G,vs,z)
 return int(z[3]//64)% (2 if p%4==3 else 4)

def run(p):
 ta=Tame(p);base=np.array([[int(ta.rational(x)[1]//(p+1)),int(ta.rational(x)[0])] for x in pars],dtype=np.int64).T;z=ta.rational(F(96,215));base[:,1]=[-int(z[1]//(p+1)),-int(z[0])]
 stats=Counter(); variations=0; raw=Counter();checked=0;details={}
 for sw in (1,3):
  G=gs0(p,sw);chi=np.array([det(g)%64 for g in G]);ph=np.array([phases[tuple(x%16 for x in g)] for g in G]);Es=np.array([eps6(g) for g in G]);seen=set()
  for ori in range(1,64,2):
   # no AP182 filter: use actual linked roots directly
   K=ori*base; opts=[[o for o in range(s) if np.all((K[:,i]+(chi-1)*o-Es[:,i])%STEP[i]==0)] for i,s in enumerate([2,8,8,2,2,2])]
   for off in product(*opts):
    # no reduced offset filter
    # actual root tests instead
    kk=(K+(chi-1)[:,None]*np.array(off)[None,:])%64
    if not np.all(kk[:,1:3]%8==ph):continue
    if not ta.lead_ok(sw,ori,off):continue
    sC,sA=ta.normsigns(ori,off);vs=[]
    for i,(g,k) in enumerate(zip(G,kk)):
     v=evR(tuple(g),tuple(k)).copy();v[2]^=32*int(sC[i]);v[3]^=32*int(sA[i]);vs.append(v)
    key=tuple(tuple(v) for v in vs)
    o=obstruction(p,G,vs);stats[o]+=1;raw[(sw,o)]+=1;checked+=1
    details.setdefault((sw*ori%16,sw,off[:3]),set()).add(o)
    if key not in seen:seen.add(key);variations+=1
 print('p',p,'cases',checked,'distinct vectors',variations,'obstruction',dict(stats),'frames',dict(raw),flush=True);print('detail',details,flush=True)
if __name__=='__main__':
 for p in (3,5,7,17,43):run(p)
