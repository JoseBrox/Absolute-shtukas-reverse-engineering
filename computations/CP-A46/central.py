"""Order-four mixed lift after adding actual primitive of the binary cup sum.
This tests necessary relations on the augmented group, not surjectivity.
"""
from cups import *
# J = (2,lambda)+(2,mu)+(lambda,3)+(lambda,7)
J=[(1,2),(1,3),(2,4),(2,6)]

def testcentral(M=32,withcups=True,globalzero=True):
 st=np.array([2,8,8,1,1,1]);q=8;NN=N.copy();NC=len(CUPS) if withcups else 0
 nvar=12+NC;E=np.eye(nvar,dtype=np.int64);gg=[(1,0,2,1),(M-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[M//2,2,M//4,M//4,M//2]
 def ep(g):return step_eps(g,3)
 A=[];rhs=[];seen=set()
 def ad(x,v):
  x=np.array(x,dtype=np.int64)%q;v=int(v)%q;key=tuple(x)+(v,)
  if key not in seen:A.append(x);rhs.append(v);seen.add(key)
 if globalzero and withcups:
  for p0 in PS:ad([0]*12+[q//2*hil(U[i],U[j],p0) for i,j in CUPS],0)
 def chars(g,k):return [int(det(g,4)==3)]+list(np.array(k)%2)
 def multi(X,Y):
  g,k,z,x,l=X;h,v,w,y,hv=Y;a=chars(g,k);b=chars(h,v)
  cu=np.array([0]*12+[q//2*a[i]*b[j] for i,j in CUPS] if withcups else [0]*12,dtype=np.int64)
  zz=(z+w+sum(a[i]*b[j] for i,j in J))%2
  return mm(g,h,M),(k+det(g,M)*v)%M,zz,(x+rho(g,128)@y)%NN,(l+hv+cu)%q
 one=((1,0,0,1),np.zeros(6,dtype=np.int64),0,np.zeros(5,dtype=np.int64),np.zeros(nvar,dtype=np.int64))
 cent=(one[0],one[1],1,one[3],E[11]);
 def eq(X,Y):
  assert X[0]==Y[0] and np.all(X[1]==Y[1]) and X[2]==Y[2];x,l=X[3:];y,h=Y[3:];r=(y-x)%NN
  assert not any(r[j] for j in (0,1,2,4)),(r,X,Y)
  assert r[3]%16==0,(r,X,Y)
  ad(l-h,r[3]//16)
 eq(multi(cent,cent),one)
 tt=[]
 for i in range(6):
  v=np.zeros(6,dtype=np.int64);v[i]=st[i];g=one[0];a=[one];h=(g,v,0,beta(g,v)%NN,E[i])
  for _ in range(M//st[i]):a.append(multi(a[-1],h))
  eq(a[-1],cent if a[-1][2] else one);tt.append(a)
 def trans(k):
  k=k%M;assert np.all(k%st==0);X=one
  for i,s in enumerate(k//st):X=multi(X,tt[i][int(s)])
  return X
 def adj(X,z):return multi(X,cent) if X[2]!=z else X
 for i,j in combinations_with_replacement(range(6),2):
  X=multi(tt[i][1],tt[j][1]);Y=multi(tt[j][1],tt[i][1]);eq(X,adj(Y,X[2]))
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,ep(g),0,beta(g,ep(g))%NN,E[6+j]);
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
  Y=normal(X[0]);Z=multi(trans(X[1]-Y[1]),Y);eq(X,adj(Z,X[2]))
 for i in range(6):
  for j,g in enumerate(gg):
   t=tt[i][1];X=multi(pw[j][1],t);Y=multi(trans(det(g,M)*t[1]),pw[j][1]);eq(X,adj(Y,X[2]))
 for j in range(5):rel(pw[j][ords[j]])
 for i in range(1,5):
  for j in range(i):
   for u in range(1,ords[i]):
    for l in range(1,ords[j]):rel(multi(pw[i][u],pw[j][l]))
 ans,info=solve(A,rhs,q)
 print('central M',M,'cups',withcups,'globalzero',globalzero,'rows',len(A),'solution',None if ans is None else (ans[:12],[(U[i],U[j]) for (i,j),u in zip(CUPS,ans[12:]) if u%2]),'info',info if ans is None else info[0],flush=True)
 if ans is not None:
  assert np.all((np.array(A)@ans-rhs)%q==0)
 return ans
if __name__=='__main__':
 for M in (32,64):
  for cups in (False,True):testcentral(M,cups)
