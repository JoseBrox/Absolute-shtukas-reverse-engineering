from common import *
from phase import phases
M=32;steps=np.array([2,8,8,1,1,1]); E=np.eye(5,dtype=np.int64)
# coefficient coordinates encode x0,x1,x1+x2,x3+4x4,x4
pmods=np.array([16,32,64,64,32]); mods0=np.array([16,32,32,32,32]);
P1=np.array([[1,0,0,0,0],[0,1,0,0,0],[0,1,1,0,0],[0,0,0,1,4],[0,0,0,0,1]])
Pinv=np.array([[1,0,0,0,0],[0,1,0,0,0],[0,-1,1,0,0],[0,0,0,1,-4],[0,0,0,0,1]])
@lru_cache(None)
def rhoQ(g):return (P1@rho(g,64)@Pinv)%pmods[:,None]

def eps(g):
 r=eps6(g);r[1:3]=phases[tuple(x%16 for x in g)];return r

def ch(g,k):return pack([int((g[0]*g[3]-g[1]*g[2])%4==3),*(int(x%2) for x in k)])
def betaPrime(g,k):
 b=beta(g,k).copy();xx=ch(g,k);q=[(xx>>i)&1 for i in range(7)];chi43=q[1]^q[2]^q[4]^q[5];b[2]+=16*chi43;b[3]+=16*q[1];b[4]+=16*q[6];return b%32
pairs=list(it.combinations_with_replacement(range(7),2))
CM=[[sum(1<<(11+l) for l,(i,j) in enumerate(pairs) if (x>>i&1) and(y>>j&1)) for y in range(128)] for x in range(128)]
# tuple (g,k,v,f,char)
I=(1,0,0,1);one=(I,np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64),0,0)
def make(g,k,i):return (g,k,(P1@betaPrime(g,k))%pmods,1<<i,ch(g,k))
def mul(X,Y):
 g,k,v,f,c=X;h,l,w,r,d=Y
 return (matmul(g,h,32), (k+(g[0]*g[3]-g[1]*g[2])*l)%32, (v+rhoQ(g)@w)%pmods, f^r^CM[c][d],c^d)
trans=[];tp=[]
for j in range(6):
 k=np.zeros(6,dtype=np.int64);k[j]=steps[j];t=make(I,k,j);trans.append(t);a=[one]
 for _ in range(32//steps[j]):a.append(mul(a[-1],t))
 tp.append(a)
gg=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[16,2,8,8,16];sg=[make(g,eps(g),6+j) for j,g in enumerate(gg)];sp=[]
for h,o in zip(sg,ords):
 a=[one]
 for _ in range(o):a.append(mul(a[-1],h))
 sp.append(a)
logs={pow(5,i,32):i for i in range(8)}
@lru_cache(None)
def norm(g):
 a,b,c,d=g;ai=pow(a,-1,32);s=int(a%4==3);i=c*ai%32//2;j=b*ai%32//2;u=logs[(-a if s else a)%32];v=logs[(a*d-b*c)*ai%32];Z=one
 for t,l in enumerate([i,s,u,v,j]):Z=mul(Z,sp[t][l])
 assert Z[0]==g
 return Z
@lru_cache(None)
def tr(k):
 Z=one
 for i,j in enumerate(k):Z=mul(Z,tp[i][j])
 return Z

def normfull(g,k):
 Z=norm(g);dt=(g[0]*g[3]-g[1]*g[2])%32;t=((k-Z[1])*pow(dt,-1,32))%32;assert np.all(t%steps==0)
 return mul(Z,tr(tuple(t//steps)))
# equations to equalize formal kernel coordinates (c,a); one system 39 unknowns each
piv={};inconsistent=[];nrels=0

def eq(X,Y):
 global nrels
 nrels+=1
 assert X[0]==Y[0] and np.array_equal(X[1]%32,Y[1]%32) and X[4]==Y[4]
 dv=(X[2]-Y[2])%pmods
 assert np.all(dv%mods0==0),(X,Y,dv)
 b=(int(dv[2]//32),int(dv[3]//32));x=X[3]^Y[3]
 while x:
  i=x.bit_length()-1
  if i not in piv:piv[i]=(x,b);return
  y,c=piv[i];x^=y;b=(b[0]^c[0],b[1]^c[1])
 if any(b):inconsistent.append((nrels,b))

for i,t in enumerate(trans):eq(tp[i][-1],one)
for i in range(6):
 for j in range(i):eq(mul(trans[i],trans[j]),mul(trans[j],trans[i]))
for s in sg:
 for t in trans:
  dt=(s[0][0]*s[0][3]-s[0][1]*s[0][2])%32;k=tuple((dt*t[1]%32)//steps);eq(mul(s,t),mul(tr(k),s))
for g in it.product(range(1,32,2),range(0,32,2),range(0,32,2),range(1,32,4)):
 X=norm(g)
 assert np.all((X[2]-P1@betaPrime(g,X[1]))%mods0==0)
 for h in sg:
  Y=mul(X,h);eq(Y,normfull(Y[0],Y[1]))
print('relations',nrels,'rank',len(piv),'inconsistent',len(inconsistent),'first',inconsistent[:10], 'types', __import__('collections').Counter(b for _,b in inconsistent))
for j in range(2):
 sol=0
 for i,(r,b) in sorted(piv.items()):
  if ((r&sol).bit_count()%2)^b[j]:sol|=1<<i
 print('solution',j,hex(sol),'gens',bits(sol,11),'cups',[pairs[k] for k in range(len(pairs)) if sol>>(11+k)&1])

assert nrels==163891 and len(piv)==24 and len(inconsistent)==57344
assert all(b==(1,0) for _,b in inconsistent) and sol==0x16181006
