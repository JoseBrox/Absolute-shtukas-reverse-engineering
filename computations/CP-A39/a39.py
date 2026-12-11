from math import comb
from itertools import product

def mul(A,B,m):return [[sum(x*y for x,y in zip(r,c))%m for c in zip(*B)] for r in A]
def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def add(A,B,m,s=1):return [[(x+s*y)%m for x,y in zip(r,t)] for r,t in zip(A,B)]
def scale(A,s,m):return [[s*x%m for x in r] for r in A]
def dual(g,m):
 a,b=g[0];c,d=g[1];t=pow(a*d-b*c,-1,m);a,b,c,d=[x*t%m for x in (d,-b,-c,a)]
 return [[sum(comb(4-j,i)*comb(j,l)*a**(4-j-i)*c**i*b**(j-l)*d**l for i in range(5-j) for l in range(j+1) if i+l==k)%m for k in range(5)] for j in range(5)]
def inv2(g,m):
 a,b=g[0];c,d=g[1];t=pow(a*d-b*c,-1,m);return [[d*t%m,-b*t%m],[-c*t%m,a*t%m]]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def matv(A,v,m):return [dot(r,v)%m for r in A]
def kernel(A,b,m):
 A=[r[:] for r in A];b=list(b);n=len(A[0]);N=len(A);V=eye(n);digs=[]
 for k in range(min(n,N)):
  v,i,j=min(((x&-x,i,j) for i in range(k,N) for j in range(k,n) if (x:=A[i][j]%m)),default=(m,-1,-1))
  if v==m:break
  A[i],A[k]=A[k],A[i];b[i],b[k]=b[k],b[i]
  for r in A:r[j],r[k]=r[k],r[j]
  for r in V:r[j],r[k]=r[k],r[j]
  u=pow((A[k][k]%m)//v,-1,m//v);A[k]=[x*u%m for x in A[k]];b[k]=b[k]*u%m
  if b[k]%v:return None
  for i in range(k+1,N):
   assert A[i][k]%v==0
   q=A[i][k]//v;A[i]=[(x-q*y)%m for x,y in zip(A[i],A[k])];b[i]=(b[i]-q*b[k])%m
  for j in range(k+1,n):
   assert A[k][j]%v==0
   q=A[k][j]//v
   for i in range(n):V[i][j]=(V[i][j]-q*V[i][k])%m
   A[k][j]=0
  digs.append(v)
 rank=len(digs)
 if any(x%m for x in b[rank:]):return None
 x=matv(V,[b[i]//digs[i] if i<rank else 0 for i in range(n)],m)
 gens=[[V[j][i]*(m//digs[i] if i<rank else 1)%m for j in range(n)] for i in range(n) if i>=rank or digs[i]>1]
 return x,gens,digs

def span(vals):
 s={0}
 for v in vals:s|={x^v for x in s}
 return s

def equiv_relation(gs,word,m):
 n=len(gs);acts=[dual(g,m) for g in gs];iv=[dual(inv2(g,m),m) for g in gs]
 R=[[0]*(5*n) for _ in range(5)];cur=eye(5)
 for h in word:
  i=abs(h)-1
  if h>0:con=cur;cur=mul(cur,acts[i],m)
  else:cur=mul(cur,iv[i],m);con=scale(cur,-1,m)
  for a in range(5):
   for b in range(5):R[a][5*i+b]=(R[a][5*i+b]+con[a][b])%m
 assert cur==eye(5)
 return R
P=[1,4,6,4,1];E=eye(5)
def con(A,b,j,row,bb,dd,n,m):A.append([0]*(5*j)+[a*m//dd%m for a in row]+[0]*(n-5*j-5));b.append(bb*m//dd%m)
def shadow(y,gs,dyadic=False):
 z=0
 for j,g in enumerate(gs):
  v=y[5*j:5*j+5];chi=(g[0][1]//2)%2;r0=(g[0][1]//4+(g[1][1]-1)//4)%2
  if dyadic:
   assert v[0]%4==v[4]%4==dot(v,P)%4==0
   t=(v[0]//4%2)+2*(v[4]//4%2)+4*(v[1]%2)+8*(dot(v,P)//4%2)
  else:
   assert v[0]%8==0 and (v[4]-4*chi)%8==0 and dot(v,P)%8==0 and v[1]%2==0
   t=v[0]//8%2+2*((v[4]-4*chi)//8%2)+4*(v[1]//2%2)+8*((dot(v,P)//8-r0)%2)
  z|=t<<(4*j)
 return z

def odd(p,sw,m):
 B=[[0,1],[1,0]] if p==3 else [[0,1],[1,-1]] if p in (5,43) else eye(2)
 B=mul(B,[[1,0],[0,sw]],m)
 gs=[mul(mul(inv2(B,m),M,m),B,m) for M in [[[p,0],[0,1]],[[1,2],[0,1]]]]
 gs=[scale(g,-1,m) if g[1][1]%4==3 else g for g in gs]
 A=equiv_relation(gs,[1,2,-1]+[-2]*p,m);b=[0]*5
 for j,g in enumerate(gs):
  chi=g[0][1]//2%2
  for i in range(5):con(A,b,j,E[i],chi if i==3 else 0,2,10,m)
  for row,bb in [(E[0],0),(E[4],4*chi),(P,0)]:con(A,b,j,row,bb,8,10,m)
 x,G,d=kernel(A,b,m);z=shadow(x,gs)
 return {z^s for s in span([shadow([(a+b)%m for a,b in zip(x,g)],gs)^z for g in G])}
def real(m):
 gs=[[[m-1,0],[0,1]]];A=equiv_relation(gs,[1,1],m);b=[0]*5
 for i in range(5):con(A,b,0,E[i],0,2,5,m)
 for row in [E[0],E[4],P]:con(A,b,0,row,0,8,5,m)
 x,G,d=kernel(A,b,m);z=shadow(x,gs)
 return {z^s for s in span([shadow([(a+b)%m for a,b in zip(x,g)],gs)^z for g in G])}
U=[-1,2,3,5,7,17,43]
def vp(a,p):
 v=0
 while a%p==0:a//=p;v+=1
 return v,a
def hil(a,b):
 i,u=vp(a,2);j,v=vp(b,2);return ((u-1)//2*((v-1)//2)+i*((v*v-1)//8)+j*((u*u-1)//8))%2
def local(u,p):
 if not p:return [int(u<0)]
 a,b=(96,215) if p==3 else (215,96) if p in (5,43) else (119,215)
 t=(a//p)*pow(16*b,-1,p)%p;v,z=vp(u,p);return [int(pow(z*pow(t,-v,p)%p,(p-1)//2,p)==p-1),v%2]
def parity(x):return x.bit_count()%2
def affine(vals,n):
 a=next(iter(vals));r=[(i,parity(a&i)) for i in range(1,1<<n) if all(parity(v&i)==parity(a&i) for v in vals)]
 return r

def gp_rows(m):
 rows=[]
 for p in (3,5,7,17,43,0):
  vals=odd(p,1,m)|odd(p,3,m) if p else real(m)
  print('odd',m,p,len(vals))
  for mask,bit in affine(vals,8 if p else 4):
   r=sum(1<<(7*j+i) for j in range(4) for i,u in enumerate(U) if parity(sum((local(u,p)[t]<<(4*t+j)) for t in range(2 if p else 1))&mask))
   rows.append(r|(bit<<28))
 return rows

def reduce_rows(rows):
 piv={}
 for row in rows:
  while row&((1<<28)-1):
   i=(row&((1<<28)-1)).bit_length()-1
   if i in piv:row^=piv[i]
   else:piv[i]=row;row=0;break
  assert row==0
 return piv

def solutions(piv):
 free=[i for i in range(28) if i not in piv];out=[]
 for s in range(1<<len(free)):
  x=sum(((s>>j)&1)<<i for j,i in enumerate(free))
  for i in sorted(piv):x|=(parity(piv[i]&x)^((piv[i]>>28)&1))<<i
  out.append(x)
 return out

def dmask(a,j):return sum(hil(u,a)<<(7*j+i) for i,u in enumerate(U))

def dyad(c,m):
 # top-first frame, chi=(-1,1,-1/3), Kummer c=(0,1,c).
 gs=[[[1,0],[0,m-1]],[[1,0],[2,1]],[[1,0],[2*c,-pow(3,-1,m)%m]]]
 A=equiv_relation(gs,[1,1,2,2,2,2,-2,-3,2,3],m);b=[0]*5
 for j in range(3):
  for row in [E[0],E[4],P]:con(A,b,j,row,0,4,15,m)
 x,G,d=kernel(A,b,m);assert shadow(x,gs,True)==0
 return span(shadow(g,gs,True) for g in G),d

def dyad_char(x,c):
 # chi_-1=(1,0,0), chi_2=(0,0,1), chi_5=(0,1,1+c).
 out=0
 for j in range(4):
  mask=(x>>(7*j))&127;d=1
  for i,u in enumerate(U):
   if mask>>i&1:d*=u
  # last local character C=R+chi2
  if j==3:d*=2
  v,u=vp(d,2);s=int(u%4==3);w=int(u%8 in (3,5));
  for t,b in enumerate((s,w,(v+w*(1+c))%2)):out|=b<<(4*t+j)
 return out

if __name__=='__main__':
 for m in (32,64,128):
  rows=gp_rows(m);piv=reduce_rows(rows);sol=solutions(piv);print('rank',len(piv),'solutions',len(sol),'b/d',set((parity(x&(dmask(-10,0)^dmask(10,2)^dmask(-5,3)))^1,parity(x&dmask(2,1))) for x in sol))
  good=set();stats={}
  for c in range(m//2):
   pat,d=dyad(c,m)
   s={x for x in sol if dyad_char(x,c) in pat};good|=s
   key=(c%2,len(pat),tuple(d),len(s),tuple(sorted(set(parity(x&dmask(2,1)) for x in s))))
   stats[key]=stats.get(key,0)+1
  print('dyad',stats,'survivors',len(good),'d',set(parity(x&dmask(2,1)) for x in good))

def hilp(a,b,p):
 if p==0:return int(a<0 and b<0)
 if p==2:return hil(a,b)
 i,u=vp(a,p);j,v=vp(b,p)
 return (i*j*((p-1)//2)+j*int(pow(u%p,(p-1)//2,p)==p-1)+i*int(pow(v%p,(p-1)//2,p)==p-1))%2

def global_bock():
 # A218 base shadow (a,b*,delta,R)=(1,1,1,2*mu).
 # correction z in F3 with pure mod4 zero. w2=As+Bs+Cs+d1+d3.
 base=0
 # mu=7*17*5*43
 for i,u in enumerate(U):
  if u in (2,5,7,17,43):base^=1<<(21+i)
 sol=solutions(reduce_rows(gp_rows(128)));good=[];witness={}
 for x in sol:
  a,b,d,c=[((x^base)>>(7*j))&127 for j in range(4)]
  def prod_mask(t):
   z=1
   for i,u in enumerate(U):
    if t>>i&1:z*=u
   return z
  for e in range(128):
   w=a^b^c^d^e
   D1,D3,W=map(prod_mask,(d,e,w))
   if all(hilp(1290,W*D3,p)==hilp(25585,W*D1,p)==0 and hilp(-1,W,p)==(hilp(25585,D1,p)^hilp(1290,D3,p)) for p in (2,3,5,7,17,43,0)):
    good.append(x);witness[x]=e;break
 print('global Bockstein constraints',len(good),set(parity(x&dmask(2,1)) for x in good))
 return good
if __name__=='__main__':global_bock()
