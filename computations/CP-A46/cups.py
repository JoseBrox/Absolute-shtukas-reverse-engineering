"""Try to express AP189's mixed-lift defect by rational binary cups.
The necessary group relations are exact on the indicated overgroup.
"""
from mixed import *
from itertools import combinations_with_replacement
U=[-1,2,1290,25585,3,5,7]
CUPS=list(combinations_with_replacement(range(7),2))
PS=[2,3,5,7,17,43,0]
def vp(x,p):
 v=0
 while x%p==0:x//=p;v+=1
 return v,x
def hil(a,b,p):
 if not p:return int(a<0 and b<0)
 v,x=vp(a,p);w,y=vp(b,p)
 if p==2:return ((x-1)//2*((y-1)//2)+v*(y*y-1)//8+w*(x*x-1)//8)%2
 return (v*w*((p-1)//2)+w*int(pow(x%p,(p-1)//2,p)==p-1)+v*int(pow(y%p,(p-1)//2,p)==p-1))%2

def testcup(mode,M=32,q=4,globalzero=True):
 st=STEP.copy();NN=N.copy();NN[3]=16*q
 if mode&1:st[1]=8
 if mode&2:st[2]=8
 nvar=11+len(CUPS);E=np.eye(nvar,dtype=np.int64);gg=[(1,0,2,1),(M-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[M//2,2,M//4,M//4,M//2]
 def ep(g):return step_eps(g,mode)
 A=[];rhs=[];seen=set()
 def ad(x,v):
  x=np.array(x,dtype=np.int64)%q;v=int(v)%q;key=tuple(x)+(v,)
  if key not in seen:A.append(x);rhs.append(v);seen.add(key)
 if globalzero:
  for p0 in PS:ad([0]*11+[q//2*hil(U[i],U[j],p0) for i,j in CUPS],0)
 def chars(g,k):return [int(det(g,4)==3)]+list(np.array(k)%2)
 def multi(X,Y):
  g,k,x,l=X;h,v,y,hv=Y;a=chars(g,k);b=chars(h,v)
  cu=np.array([0]*11+[q//2*a[i]*b[j] for i,j in CUPS],dtype=np.int64)
  return mm(g,h,M),(k+det(g,M)*v)%M,(x+rho(g,128)@y)%NN,(l+hv+cu)%q
 one=((1,0,0,1),np.zeros(6,dtype=np.int64),np.zeros(5,dtype=np.int64),np.zeros(nvar,dtype=np.int64))
 def eq(X,Y):
  assert X[0]==Y[0] and np.all(X[1]==Y[1]);x,l=X[2:];y,h=Y[2:];r=(y-x)%NN
  assert not any(r[j] for j in (0,1,2,4)),(r,X,Y)
  assert r[3]%16==0,(r,X,Y)
  ad(l-h,r[3]//16)
 tt=[]
 for i in range(6):
  v=np.zeros(6,dtype=np.int64);v[i]=st[i];g=one[0];a=[one];h=(g,v,beta(g,v)%NN,E[i])
  for _ in range(M//st[i]):a.append(multi(a[-1],h))
  eq(a[-1],one);tt.append(a)
 def trans(k):
  k=k%M;assert np.all(k%st==0);X=one
  for i,s in enumerate(k//st):X=multi(X,tt[i][int(s)])
  return X
 # translation commutativity necessary
 for i,j in combinations_with_replacement(range(6),2):eq(multi(tt[i][1],tt[j][1]),multi(tt[j][1],tt[i][1]))
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,ep(g),beta(g,ep(g))%NN,E[6+j]);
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
  Y=normal(X[0]);Z=multi(trans(X[1]-Y[1]),Y);eq(X,Z)
 for i in range(6):
  for j,g in enumerate(gg):
   t=tt[i][1];eq(multi(pw[j][1],t),multi(trans(det(g,M)*t[1]),pw[j][1]))
 for j in range(5):rel(pw[j][ords[j]])
 for i in range(1,5):
  for j in range(i):
   for u in range(1,ords[i]):
    for l in range(1,ords[j]):rel(multi(pw[i][u],pw[j][l]))
 ans,info=solve(A,rhs,q)
 print('mode',mode,'M',M,'q',q,'globalzero',globalzero,'rows',len(A),'solution',None if ans is None else (ans[:11],[(U[i],U[j]) for (i,j),u in zip(CUPS,ans[11:]) if u%2]),'info',info if ans is None else info[0],flush=True)
 if ans is not None:
  assert np.all((np.array(A)@ans-rhs)%q==0)
  if M==32:
   for g in product(range(M),repeat=4):
    if not(g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1):continue
    X=normal(g)
    for j in range(5):rel(multi(X,pw[j][1]))
   assert np.all((np.array(A)@ans-rhs)%q==0)
   print('all section edges verified',32768*5,flush=True)
 return ans
if __name__=='__main__':
 for z in (True,False):
  for mode in (0,3):testcup(mode,32,4,z)
