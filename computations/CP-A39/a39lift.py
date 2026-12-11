from a39 import *
from collections import Counter
M=16
steps=[2,4,4,1,1,1,2]
AV=[[0,0,0,0,0],[0,8,0,0,0],[0,0,0,4,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,8,0,0,0]]
BV=[[0,0,0,0,0],[0,0,0,0,0],[0,4,4,0,0],[0,0,0,0,0],[0,0,0,1,4]]
GS=[[[1,0],[2,1]],[[15,0],[0,1]],[[5,0],[0,1]],[[1,0],[0,5]],[[1,2],[0,1]]]
def flat(g):return tuple(x for r in g for x in r)
def eps(g):
 a,b,c,d=flat(g);q=(a*d-b*c)%8;sg=c//2%2;u=(a+2*sg*b)%8;s=1 if u%4==1 else -1
 return [int(q in (3,5)),(c//2+2*((a-1)//2)*(1-(c//2)%2))%4,(b//2+2*((d-1)//2)*(1-(b//2)%2))%4,0,0,0,((q-1)//2+(1-s)//2+(u-s)//4)%2]
def det(g):a,b,c,d=flat(g);return (a*d-b*c)%M
def act(g,k):
 v=k[:];
 if g[1][0]//2%2:v[6]=k[2]-k[6]
 return [det(g)*x%M for x in v]
def vadd(*vs):return [sum(x)%M for x in zip(*vs)]
def neg(v):return [-x%M for x in v]
def tr(k):
 assert all(x%s==0 for x,s in zip(k,steps));return [sum(x//s*r[j] for x,s,r in zip(k,steps,AV))%M for j in range(5)]
def sections():
 q=[eye(2)];v={flat(q[0]):[0]*5}
 for g in q:
  for h,y in zip(GS,BV):
   gh=mul(g,h,M);c=vadd(eps(g),act(g,eps(h)),neg(eps(gh)));z=vadd(v[flat(g)],matv(dual(g,M),y,M),neg(tr(c)));key=flat(gh)
   if key not in v:v[key]=z;q.append(gh)
   else:assert v[key]==z
 assert len(q)==2048
 return v
SECT=sections()
def coc(g,k):
 g=[[x%M for x in r] for r in g];return vadd(SECT[flat(g)],tr(vadd(k,neg(eps(g)))))
def logs(p):
 for g in range(2,p):
  L={pow(g,i,p):i for i in range(p-1)}
  if len(L)==p-1:return L
 raise Exception()
def obstruction(p):
 vals=set();count=0;pre=set();stats=Counter()
 for sw in (1,3) if p else (1,):
  if p:
   B=[[0,1],[1,0]] if p==3 else [[0,1],[1,-1]] if p in (5,43) else eye(2)
   B=mul(B,[[1,0],[0,sw]],32);gs=[mul(mul(inv2(B,32),g,32),B,32) for g in [[[p,0],[0,1]],[[1,2],[0,1]]]];gs=[scale(g,-1,32) if g[1][1]%4==3 else g for g in gs];word=[1,2,-1]+[-2]*p
   L=logs(p)
   if p==3:ks=[(L[pow(16,-1,p)],0,0),(-1,0,0)]
   elif p in (7,17):ks=[(0,L[16%p],L[2]),(0,1,0)]
   else:
    l0=L[pow(4,-1,p)];l1=l0+(p-1)//2
    ks=[(L[16%p],l0+l1,l0),(1,-1,0)]
  else:gs=[[[31,0],[0,1]]];word=[1,1];ks=[(0,0,0)]
  R=equiv_relation(gs,word,32)
  for ori,ol,om,o in product(range(1,16,2),range(4),range(4),range(2)):
   zz=[]
   for g,(l,u,a) in zip(gs,ks):
    g16=[[x%16 for x in r] for r in g];q=det(g16);s=g[1][0]//2%2;K=eps(g16);K[1]=(ori*l+(q-1)*ol)%16;K[2]=(ori*u+(q-1)*om)%16;K[6]=(ori*a+q*(om-o)-o if s else ori*a+(q-1)*o)%16
    if any((x-y)%t for x,y,t in zip(K,eps(g16),steps)):break
    zz+=coc(g16,K)
   else:
    count+=1;res=matv(R,zz,32);assert all(x%16==0 for x in res);v=sum(x//16<<i for i,x in enumerate(res));vals.add(v);stats[v]+=1;pre.add(tuple(zz))
 print('p',p,'count',count,'possible cocycles',len(pre),'obstructions',stats)
 return vals
if __name__=='__main__':
 for p in (3,5,7,17,43,0):obstruction(p)

def cols_corr():
 places=(2,3,5,7,17,43,0);rows=[];vars=[]
 for j in range(7):
  for u in U:
   # first two variables d1,d3; then w0,...,w4
   vals=[]
   for p in places:
    h=lambda a:hilp(a,u,p)
    if j==0:v=h(25585)*12
    elif j==1:v=h(1290)*6
    elif j%2==0:v=h(-1)*(1<<(j-2));v^=(h(25585)*2 if j==2 else h(25585)*8+h(1290)*2 if j==4 else h(1290)*8 if j==6 else 0)
    else:v=0
    vals.append(v)
   rows.append(sum(v<<(5*i) for i,v in enumerate(vals)));vars.append((j,u))
 return rows,vars

def solve_bits(cols,b):
 piv={}
 for i,v in enumerate(cols):
  z=1<<i
  while v:
   k=v.bit_length()-1
   if k in piv:v^=piv[k][0];z^=piv[k][1]
   else:piv[k]=(v,z);break
 z=0
 while b:
  k=b.bit_length()-1
  if k not in piv:return None,len(piv),b
  b^=piv[k][0];z^=piv[k][1]
 return z,len(piv),0

def corr_cases():
 cols,vars=cols_corr()
 for a,b in product([0,6],[26,28]):
  oth=[a,12,16,0,b,0];d=0
  for x in oth:d^=x
  rhs=sum(v<<(5*i) for i,v in enumerate([d]+oth));z,rank,rem=solve_bits(cols,rhs)
  print('corr',a,b,'dyad',d,'rank',rank,'rem',rem,'witness',[(j,u) for i,(j,u) in enumerate(vars) if z is not None and (z>>i)&1])
if __name__=='__main__':corr_cases()

def corrected_local(p):
 stats=Counter();L=logs(p)
 a,b=(96,215) if p==3 else (215,96) if p in (5,43) else (119,215)
 t=(a//p)*pow(16*b,-1,p)%p
 def kval(u):
  v,z=vp(u,p);return L[z*pow(t,-v,p)%p],v
 for sw in (1,3):
  B=[[0,1],[1,0]] if p==3 else [[0,1],[1,-1]] if p in (5,43) else eye(2)
  B=mul(B,[[1,0],[0,sw]],256);gs=[mul(mul(inv2(B,256),g,256),B,256) for g in [[[p,0],[0,1]],[[1,2],[0,1]]]];gs=[scale(g,-1,256) if g[1][1]%4==3 else g for g in gs];word=[1,2,-1]+[-2]*p
  if p==3:ks=[(L[pow(16,-1,p)],0,0),(-1,0,0)]
  elif p in (7,17):ks=[(0,L[16%p],L[2]),(0,1,0)]
  else:
   l0=L[pow(4,-1,p)];l1=l0+(p-1)//2;ks=[(L[16%p],l0+l1,l0),(1,-1,0)]
  R=equiv_relation(gs,word,256)
  for ori,ol,om,o in product(range(1,16,2),range(4),range(4),range(2)):
   zz=[]
   for g,(l,u,a) in zip(gs,ks):
    g16=[[x%16 for x in r] for r in g];q=det(g16);s=g[1][0]//2%2;K=eps(g16);K[1]=(ori*l+(q-1)*ol)%16;K[2]=(ori*u+(q-1)*om)%16;K[6]=(ori*a+q*(om-o)-o if s else ori*a+(q-1)*o)%16
    if any((x-y)%t0 for x,y,t0 in zip(K,eps(g16),steps)):break
    zz+=coc(g16,K)
   else:
    res=matv(R,zz,32);assert all(x%16==0 for x in res);v=sum(x//16<<i for i,x in enumerate(res))
    for a,b in product([0,6],[26,28]):
     if p==3 and v!=a or p==43 and v!=b:continue
     D3={(0,26):-14,(0,28):1,(6,26):-1,(6,28):14}[a,b]
     cc=[]
     for j in range(2):
      cc.extend([0,4*(ori*kval(2)[j]%4),0,4*(ori*kval(D3)[j]%4),8*(kval(25585)[j]%2)])
     z=[(x+y)%16 for x,y in zip(zz,cc)]
     # y=z+16u, solvability mod 256 => integral if local H2 exponent divides16.
     A=scale(R,16,256);rhs=[-v%256 for v in matv(R,z,256)]
     ok=kernel(A,rhs,256) is not None
     stats[(a,b,ok)]+=1
 print('corrected',p,stats)
if __name__=='__main__':
 for p in (3,5,7,17,43):corrected_local(p)

def certified_correction():
 cols,_=cols_corr()
 mu=25585
 def sqmask(u):return sum((int(u<0) if p==-1 else vp(u,p)[0]%2)<<i for i,p in enumerate(U))
 for (a,b),d3 in {(0,26):-14,(0,28):1,(6,26):-1,(6,28):14}.items():
  coeff=sqmask(2)|(sqmask(d3)<<7)|(sqmask(mu)<<42)
  local=[a,12,16,0,b,0];d=0
  for x in local:d^=x
  rhs=sum(v<<(5*i) for i,v in enumerate([d]+local));s=0
  for i,v in enumerate(cols):
   if coeff>>i&1:s^=v
  assert s==rhs
  print('certified correction',a,b,d3,mu)
if __name__=='__main__':certified_correction()
