"""Order-four lift using fourth roots of the three exact norm pairs.
Group law keeps the three target-indexed conjugate norm phases.
The output is a necessary overgroup test unless all generator edges checked.
"""
from cups import *
# J=(2,2)+(2,17)+(645,21) in ordered tensor coordinates.
# 17=(lambda^-1)*mu*2^5*3/7, 84=3*7*2^2.
NPAIR=[(2,2,2,1,1),(2,17,5,2,1),(645,21,27,1,2)]
for a,b,x,y,z in NPAIR:assert x*x-a*y*y==b*z*z

def act(g,k,M):
 chi=det(g,M);a=eps6(g);out=k.copy()
 # chi_2, chi_lambda+chi_2 are permutation characters.
 e2=a[0];el=a[1]%2
 norms=[k[0],5*k[0]+k[1]+k[2]+k[3]-k[5],2*k[0]+k[3]+k[5]]
 for i,s in enumerate([e2,e2,e2^el]):
  if s:out[6+i]=norms[i]-k[6+i]
 return chi*out%np.array([M]*6+[4]*3)

def test(M=32,withcups=True,globalzero=True,cyclo=False):
 st=np.array([2,8,8,1,1,1,1,1,1]);moduli=np.array([M]*6+[4]*3);
 if cyclo:st[6]=2
 q=8;NN=N.copy();NC=len(CUPS) if withcups else 0
 nvar=14+NC;E=np.eye(nvar,dtype=np.int64);gg=[(1,0,2,1),(M-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)];ords=[M//2,2,M//4,M//4,M//2]
 def ep(g):
  e=np.pad(step_eps(g,3),(0,3))
  if cyclo:
   a=det(g,16);b=3 if e[0] else 1
   x=a*b%16;assert x in (1,7,9,15)
   e[6]=int(x in (7,9))
  return e
 A=[];rhs=[];seen=set()
 def ad(x,v):
  x=np.array(x,dtype=np.int64)%q;v=int(v)%q;key=tuple(x)+(v,)
  if key not in seen:A.append(x);rhs.append(v);seen.add(key)
 if globalzero and withcups:
  for p0 in PS:ad([0]*14+[q//2*hil(U[i],U[j],p0) for i,j in CUPS],0)
 def chars(g,k):return [int(det(g,4)==3)]+list(np.array(k[:6])%2)
 def multi(X,Y):
  g,k,x,l=X;h,v,y,hv=Y;a=chars(g,k);b=chars(h,v)
  cu=np.array([0]*14+[q//2*a[i]*b[j] for i,j in CUPS] if withcups else [0]*14,dtype=np.int64)
  return mm(g,h,M),(k+act(g,v,M))%moduli,(x+rho(g,128)@y)%NN,(l+hv+cu)%q
 one=((1,0,0,1),np.zeros(9,dtype=np.int64),np.zeros(5,dtype=np.int64),np.zeros(nvar,dtype=np.int64))
 def eq(X,Y):
  assert X[0]==Y[0] and np.all(X[1]==Y[1]);x,l=X[2:];y,h=Y[2:];r=(y-x)%NN
  assert not any(r[j] for j in (0,1,2,4)),(r,X,Y)
  assert r[3]%16==0,(r,X,Y)
  ad(l-h,r[3]//16)
 tt=[]
 for i in range(9):
  v=np.zeros(9,dtype=np.int64);v[i]=st[i];g=one[0];a=[one];h=(g,v,beta(g,v[:6])%NN,E[i])
  for _ in range(moduli[i]//st[i]):a.append(multi(a[-1],h))
  eq(a[-1],one);tt.append(a)
 def trans(k):
  k=k%moduli;assert np.all(k%st==0);X=one
  for i,s in enumerate(k//st):X=multi(X,tt[i][int(s)])
  return X
 for i,j in combinations_with_replacement(range(9),2):eq(multi(tt[i][1],tt[j][1]),multi(tt[j][1],tt[i][1]))
 pw=[]
 for j,g in enumerate(gg):
  a=[one];h=(g,ep(g),beta(g,ep(g)[:6])%NN,E[9+j]);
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
 for i in range(9):
  for j,g in enumerate(gg):
   t=tt[i][1];eq(multi(pw[j][1],t),multi(trans(act(g,t[1],M)),pw[j][1]))
 for j in range(5):rel(pw[j][ords[j]])
 for i in range(1,5):
  for j in range(i):
   for u in range(1,ords[i]):
    for l in range(1,ords[j]):rel(multi(pw[i][u],pw[j][l]))
 ans,info=solve(A,rhs,q)
 print('norm4 M',M,'cups',withcups,'globalzero',globalzero,'cyclo',cyclo,'rows',len(A),'solution',None if ans is None else (ans[:14],[(U[i],U[j]) for (i,j),u in zip(CUPS,ans[14:]) if u%2]),'info',info if ans is None else info[0],flush=True)
 if ans is not None:
  assert np.all((np.array(A)@ans-rhs)%q==0)
 return ans
if __name__=='__main__':
 for M in (32,64):
  for cups in (False,True):test(M,cups,True,True)
