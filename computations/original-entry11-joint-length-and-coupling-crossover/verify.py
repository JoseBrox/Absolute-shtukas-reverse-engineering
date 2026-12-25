#!/usr/bin/env python3
"""ES: exact rescaled row checks and rational finite crossover certificates."""
from fractions import Fraction as Q
cden=236649560888355213951850171864509
c,u,v=(Q(k,cden) for k in (1260114734766645659185963254899976330737,
                             1260623999069781542988083496836980147313,
                             1269658849726557039215482332307106150402))
q=126

def t(A):return [list(x) for x in zip(*A)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(A,x):return [dot(a,x) for a in A]
def mm(A,B):return [[dot(a,b) for b in t(B)] for a in A]
def inv(M):
 n=len(M)
 A=[list(map(Q,a))+[Q(i==j) for j in range(n)] for i,a in enumerate(M)]
 for i in range(n):
  j=next(j for j in range(i,n) if A[j][i]); A[i],A[j]=A[j],A[i]
  d=A[i][i]; A[i]=[x/d for x in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    d=A[j][i]; A[j]=[x-d*y for x,y in zip(A[j],A[i])]
 return [a[n:] for a in A]
def schur(A,I):
 J=[i for i in range(len(A)) if i not in I]
 out=[[A[i][j] for j in I] for i in I]
 if not J:return out
 E=[[A[i][j] for j in J] for i in I]
 z=mm(mm(E,inv([[A[i][j] for j in J] for i in J])),t(E))
 return [[a-b for a,b in zip(x,y)] for x,y in zip(out,z)]
def add(*a):return [sum(x) for x in zip(*a)]
def scale(k,a):return [k*x for x in a]

def row(p,eps,periodic=False):
 N=p+3-int(periodic)
 unit=[[Q(i==j) for j in range(N)] for i in range(N)]
 o1,o2,A=unit[:3]; B=A if periodic else unit[3]
 z=unit[3+int(not periodic):-1]; d=unit[-1]
 X=[list(scale(0,o1)),A]+z+[B]
 assert len(X)==p+1
 M=[[Q(0) for _ in range(N)]for _ in range(N)]
 def sq(c0,x):
  I=[i for i,t0 in enumerate(x) if t0]
  for i in I:
   for j in I:M[i][j]+=c0*x[i]*x[j]
 for a in X[1:-1]:sq(c,add(o1,a))
 sq(c/(1+eps*eps),add(scale(eps,o1),o2,d))
 for a,b in zip(X,X[1:]):
  sq(u,add(o1,a));sq(u,add(o2,scale(-eps,a)))
  sq(v,add(o1,b));sq(v,add(o2,d,scale(-eps,b)))
 return M

def whole(p,eps,n):
 R=row(p,eps)
 mm0=[[Q(0) for _ in range(2+n*p)]for _ in range(2+n*p)]
 mm0[0][0]=u+v-c;mm0[1][1]=u;mm0[2][2]=v-c
 mm0[0][2]=mm0[2][0]=v-c
 for k in range(n):
  ia=2+p*k; ib=ia+p if k<n-1 else None
  I=[0,1,ia,ib]+list(range(ia+1,ia+p))
  for i,z in enumerate(I):
   for j,w in enumerate(I):
    if z is not None and w is not None:mm0[z][w]+=R[i][j]
 return mm0

def par(p,eps):
 t0=eps*eps
 H=(u+v)*(1+t0)+c; V=v*(1+t0)
 R=p*v+c/(1+t0)-(p-2)*v*v*t0/H
 g=t0*v*v/R; K=H+V-2*g
 assert R>0 and K>2*g>=0
 return H,V,R,g,K

# interval [a,b] with rational endpoints; same object used at both endpoints
class I:
 def __init__(self,a,b=None):self.a=Q(a);self.b=Q(a if b is None else b)
 def __add__(self,x):
  if not isinstance(x,I):x=I(x)
  return I(self.a+x.a,self.b+x.b)
 __radd__=__add__
 def __neg__(self):return I(-self.b,-self.a)
 def __sub__(self,x):return self+-x if isinstance(x,I) else self+-I(x)
 def __rsub__(self,x):return -self+x
 def __mul__(self,x):
  if not isinstance(x,I):x=I(x)
  T=[a*b for a in (self.a,self.b) for b in (x.a,x.b)]
  return I(min(T),max(T))
 __rmul__=__mul__
 def inv(self):
  assert self.a*self.b>0,(self.a,self.b)
  return I(1/self.b,1/self.a)
 def __truediv__(self,x):return self*(x if isinstance(x,I) else I(x)).inv()
 def __rtruediv__(self,x):return self.inv()*x
 def power(self,n):
  assert 0<self.a<=self.b<Q(1,8)
  if n>=100:return I(0,Q(1,2**300))
  return I(self.a**n,self.b**n)

def at_large(p,r,n,prepared):
 eps,Xi,S,J,g,K,H,V,R,lam=prepared
 t0=eps*eps
 a0=I(1)/q
 X=(1-lam.power(n+1))/(q*(1-lam)*(1+lam.power(n)))
 D=(v/R)*(2*X-a0); Z=(p-2)*v*t0/H*D
 b=[(c+u+2*v)*X+(c+u+v)*Z-c/q+(c*t0/(1+t0))*D,
    eps*(v/q-(u+2*v)*X-(u+v)*Z+(p*v+c/(1+t0))*D)]
 f=(1+2*lam*(1-lam.power(n-1))/((1-lam)*(1+lam.power(n))))/(K-2*g)
 Hn=[[n*S[i][j]+Xi[i][j]+f*J[i]*J[j] for j in range(2)]for i in range(2)]
 e=Hn[0][0]*Hn[1][1]-Hn[0][1]*Hn[1][0]
 corr=(Hn[1][1]*b[0]*b[0]+Hn[0][0]*b[1]*b[1]-2*Hn[0][1]*b[0]*b[1])/e
 base=((u+v)*(1+t0)+v-g*(1+lam))/q**2
 gap=(g/q**2)*(1-lam*lam)*lam.power(2*n-1)/(1-lam.power(2*n))
 return base+gap-corr-(u+2*v)/q**2

def prepare(p,r):
 eps=Q(1,p**r); D=schur(row(p,eps),[0,1,2,3])
 H,V,R,g,K=par(p,eps)
 assert D[2][2]==H-g and D[3][3]==V-g and D[2][3]==-g
 A=[d[:2]for d in D[:2]]; J=[a[2]+a[3] for a in D[:2]]
 S=[[A[i][j]-J[i]*J[j]/(K-2*g) for j in range(2)]for i in range(2)]
 assert S==schur(row(p,eps,True),[0,1])
 Z=[[u+v-c,0],[0,u]]
 lo,hi=Q(0),Q(1,8)
 for _ in range(220):
  m=(lo+hi)/2
  if K*m-g*(1+m*m)>0:hi=m
  else:lo=m
 assert K*lo-g*(1+lo*lo)<0<K*hi-g*(1+hi*hi)
 return eps,Z,S,J,g,K,H,V,R,I(lo,hi)

count=0
for p in (2,7):
 for r in (1,3):
  prepare(p,r)
 for e in (Q(0),Q(1,p),Q(1,p**3)):
  red=schur(row(p,e),[0,1,2,3])
  H,V,R,g,K=par(p,e)
  J=[a[2]+a[3] for a in red[:2]]
  S=[[red[i][j]-J[i]*J[j]/(K-2*g) for j in range(2)]for i in range(2)]
  assert S==schur(row(p,e,True),[0,1])
  for n in (1,2,4):
   M=whole(p,e,n)
   keep=[i for i in range(len(M)) if i!=2]
   S_n=schur([[M[i][j] for j in keep] for i in keep],[0,1])
   Kmat=[[K if i==j else -g if abs(i-j)==1 else 0 for j in range(n-1)]for i in range(n-1)]
   d=sum(sum(a)for a in inv(Kmat))
   Z=[[u+v-c,0],[0,u]]
   target=[[n*red[i][j]+Z[i][j]-d*J[i]*J[j]for j in range(2)]for i in range(2)]
   assert S_n==target
   if not e:
    got=schur(M,[2])[0][0]/q**2
    assert got==(u+2*v)/q**2-(u+2*v)**2/(q**2*(n*u+2*u+3*v))
   count+=1
 alpha=((u+v)-v*v/(p*v+c))/q**2
 ell=(u+2*v)**2/(u*q**2)
 gamma=ell/alpha
 lo=(gamma*10**6).numerator//(gamma*10**6).denominator
 print(f'p={p}: crossover ratio in ({lo}/10^6,{lo+1}/10^6)')
 r=3; P=p**r; stock=prepare(p,r)
 pred=(gamma*P**2).numerator//(gamma*P**2).denominator
 lo,hi=pred-20,pred+20
 assert at_large(p,r,lo,stock).b<0<at_large(p,r,hi,stock).a
 while hi-lo>1:
  mid=(lo+hi)//2
  X=at_large(p,r,mid,stock)
  if X.b<0:lo=mid
  elif X.a>0:hi=mid
  else:raise AssertionError((p,r,mid))
 assert at_large(p,r,lo,stock).b<0<at_large(p,r,hi,stock).a
 print(f'p={p}, r=3: C_n below at n={lo}; above at n={hi}')
print(f'ES {count} exact original-row finite/periodic Schur comparisons, including t=0 algebraic extension.')
print('Exact certificates on the inherited stiffnesses; the uniform asymptotics are analytic.')
