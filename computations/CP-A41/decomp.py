from scalar import *
from itertools import combinations_with_replacement
U=[-1,2,1290,25585,3,5,7]
C=list(combinations_with_replacement(range(7),2))

def vp(a,p):
 i=0
 while a%p==0:a//=p;i+=1
 return i,a

def hil(a,b,p):
 if p==0:return int(a<0 and b<0)
 i,u=vp(a,p);j,v=vp(b,p)
 if p==2:return ((u-1)//2*((v-1)//2)+i*((v*v-1)//8)+j*((u*u-1)//8))%2
 return (i*j*((p-1)//2)+j*int(pow(u%p,(p-1)//2,p)==p-1)+i*int(pow(v%p,(p-1)//2,p)==p-1))%2

def systems2(case,ng=6,M=64,force_hilbert=True):
 st=np.array([2,4,4,1,1,1,2,2,4][:ng],dtype=np.int64)
 n=ng+5+len(C);m=32;E=np.eye(n,dtype=np.int64);AV=np.zeros((ng,5),dtype=np.int64);AV[:6]=2*np.array(W[case][:30]).reshape(6,5)%32
 BV=2*np.array(W[case][30:]).reshape(5,5)[[4,0,1,2,3]]%32
 gg=[(1,0,2,1),(M-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[M//2,2,M//4,M//4,M//2]
 rows=[];rhs=[];seen=set()
 def ad(r,b):
  r=np.asarray(r,dtype=np.int64)%m;b=int(b)%m;key=r.tobytes()+bytes([b])
  if key not in seen:seen.add(key);rows.append(r);rhs.append(b)
 def tx(k):
  k=k%M;assert np.all(k%st==0);return (k//st)@AV%32
 def chars(g,k):return [int(det(g,4)==3)]+list(k[:6]%2)
 def cup(g,k,h,v):
  a=chars(g,k);b=chars(h,v)
  return 16*np.pad(np.array([a[i]*b[j] for i,j in C],dtype=np.int64),(ng+5,0))
 # Translations themselves can have nontrivial cup term. Define ordered translation section.
 def multi(X,Y):
  g,k,x,l,f=X;h,v,y,ll,ff=Y
  return mm(g,h,M),(k+act(g,v,M))%M,(x+rho(g,32)@y)%32,(l+ll+cup(g,k,h,v))%m,(f+ff+trow(g)@y)%m
 one=((1,0,0,1),np.zeros(ng,dtype=np.int64),np.zeros(5,dtype=np.int64),np.zeros(n,dtype=np.int64),0)
 tr=[]
 for i in range(ng):
  k=np.zeros(ng,dtype=np.int64);k[i]=st[i];X=(one[0],k,AV[i],E[i],0)
  a=[one]
  for _ in range(M//st[i]):a.append(multi(a[-1],X))
  ad(a[-1][3],-a[-1][4]);tr.append(a)
 def trans(k):
  k=k%M;assert np.all(k%st==0);X=one
  for i,s in enumerate(k//st):X=multi(X,tr[i][s])
  assert np.array_equal(X[2],tx(k));return X
 for i in range(ng):
  for j in range(i):
   X=multi(tr[i][1],tr[j][1]);Y=multi(tr[j][1],tr[i][1]);ad(X[3]-Y[3],Y[4]-X[4])
 for j,g in enumerate(gg):
  G=(g,eps(g,ng),BV[j],E[ng+j],0)
  for i in range(ng):
   X=multi(G,tr[i][1]);Y=multi(trans(act(g,tr[i][1][1],M)),G);assert np.array_equal(X[1],Y[1]) and np.array_equal(X[2],Y[2]);ad(X[3]-Y[3],Y[4]-X[4])
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,eps(g,ng),BV[j],E[ng+j],0)
  for _ in range(ords[j]):a.append(multi(a[-1],h))
  pw.append(a)
 logs={pow(5,i,M):i for i in range(M//4)}
 @lru_cache(None)
 def normal(g):
  a,b,c,d=g;ai=pow(a,-1,M);s=int(a%4==3);i=c*ai%M//2;j=b*ai%M//2;u=logs[(-a if s else a)%M];v=logs[det(g,M)*ai%M];Z=one
  for t,l in enumerate([i,s,u,v,j]):Z=multi(Z,pw[t][l])
  assert Z[0]==g
  return Z
 def rel(X):
  Y=normal(X[0]);k=(X[1]-Y[1])%M;Y=multi(trans(k),Y)
  assert np.array_equal(X[2],Y[2])
  ad(X[3]-Y[3],Y[4]-X[4])
 for j in range(5):rel(pw[j][ords[j]])
 for i in range(1,5):
  for j in range(i):
   for u in range(1,ords[i]):
    for l in range(1,ords[j]):rel(multi(pw[i][u],pw[j][l]))
 if force_hilbert:
  for p in (2,3,5,7,17,43,0):ad(16*np.pad([hil(U[i],U[j],p) for i,j in C],(ng+5,0)),0)
 y,err=solve(rows,rhs,m)
 if y is not None:assert np.all((np.array(rows)@y-rhs)%m==0)
 print('decomp',case,ng,M,force_hilbert,'rows',len(rows),'result',None if y is None else y[:ng+5],'cups',None if y is None else [(U[i],U[j]) for (i,j),v in zip(C,y[ng+5:]) if v%2],'err',err,flush=True)
 return y,err

if __name__=='__main__':
 for case in range(4):systems2(case,6,64,True)
 for case in (2,3):systems2(case,9,64,True)
