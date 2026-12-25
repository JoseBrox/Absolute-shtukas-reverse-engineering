#!/usr/bin/env python3
"""EP exact controls, from the frozen EL signed physical stiffnesses."""
from fractions import Fraction as F

q=126
den=236649560888355213951850171864509
c,u,v=(F(a,den) for a in (1260114734766645659185963254899976330737,
                         1260623999069781542988083496836980147313,
                         1269658849726557039215482332307106150402))
assert v-c==F(q*q*315,124)
WF=tuple(F(x,124) for x in (0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-22,0,-35,0,22,0,0,62,40,124,89,-62,-40,0,0,0,-9,0,0,0,9,0,0,0,-9,0,0,0,9,0,0,0,-13,0,-35,0,13,0,0,8,-5,16,-19,-8,5))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def tr(A):return list(zip(*A))
def mm(A,B):return [[dot(a,b) for b in tr(B)] for a in A]
def mv(A,b):return [dot(a,b) for a in A]
def sub(A,B):return [[x-y for x,y in zip(a,b)]for a,b in zip(A,B)]
def inv(M):
 n=len(M)
 if not n:return []
 A=[list(map(F,r))+[int(i==j) for j in range(n)] for i,r in enumerate(M)]
 for i in range(n):
  j=next(j for j in range(i,n) if A[j][i]); A[i],A[j]=A[j],A[i]
  g=A[i][i]; A[i]=[x/g for x in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    g=A[j][i]; A[j]=[x-g*y for x,y in zip(A[j],A[i])]
 return [row[n:] for row in A]
def pick(M,I,J):return [[M[i][j] for j in J] for i in I]
def schur(M,I,J):
 A=pick(M,I,I)
 if not J:return A
 return sub(A,mm(mm(pick(M,I,J),inv(pick(M,J,J))),pick(M,J,I)))
def plus(a,b):return [x+y for x,y in zip(a,b)]
def scale(k,a):return [k*x for x in a]
def diff(a,b):return plus(a,scale(-1,b))
def psd(A):
 return A[0][1]==A[1][0] and A[0][0]>=0 and A[1][1]>=0 and A[0][0]*A[1][1]>=A[0][1]**2

def physical(p,r,n,omega=0,periodic=False):
 s=p**r
 N=p*n+2
 def e(i=None):return [int(i==j) for j in range(N)]
 def L(a,b):return a,scale(F(1,s),diff(b,a))
 def end(k):
  if periodic:return e(0)
  return e(p*k) if k<n else e()
 M=[[F(0)]*N for _ in range(N)]
 def charge(k,l):
  ii=[i for i,t in enumerate(l) if t]
  for i in ii:
   for j in ii:M[i][j]+=k*l[i]*l[j]
 def word(k,l,h):charge(k,l);charge(k,h)
 o,h=e(N-2),e(N-1)
 if not periodic:word(u,o,h)           # the one true measurement copy of O
 for k in range(n):
  a=[e(),end(k)]+[e(p*k+j-1) for j in range(2,p)]+[end(k+1)]
  d=e(p*k+p-1)
  for j,x in enumerate(a[1:-1]):charge(v if (k,j)==(0,0) and not periodic else c,plus(o,x))
  charge(c/(1+s*s),plus(plus(o,scale(s,h)),d))
  for j in range(p):
   U,V=L(a[j],e()),L(a[j+1],d)
   word(u,plus(o,U[0]),plus(h,U[1]))
   word(v,plus(o,V[0]),plus(h,V[1]))
   word(omega*F(q*q,p**(2*(k+r))),diff(V[0],U[0]),diff(V[1],U[1]))
 return M

def ground(p,r,n):
 s=p**r;t=F(1,s*s); K=1+t;w=c/(1+s*s)
 ell=(u+v)*K+c;W=p*v*t+w-(p-2)*(v*t)**2/ell
 g=(v*t)**2/W;g0=v*t/W; j=v*t/ell
 h=(u+2*v)*K+c-2*g
 assert h>2*g>0 and W>2*v*t
 if n>1:
  A=[[h if a==b else -g if abs(a-b)==1 else 0 for b in range(n-1)]for a in range(n-1)]
  ends=[F(1,q)]+mv(inv(A),[g/q]+[0]*(n-2))+[F(0)]
 else:ends=[F(1,q),F(0)]
 ds=[g0*(a+b) for a,b in zip(ends,ends[1:])]
 Z=[z for a,d in zip(ends,ds) for z in [a]+[j*d]*(p-2)+[d]]
 S=sum(ends[:-1]); D=sum(ds); Q=(p-2)*j*D
 beta=boundary(S,D,Q,s,p)
 C=((u+v)*K+v-g-g*q*ends[1])/q**2
 return Z,beta,C,(h,g,g0,j)

def boundary(S,D,Q,s,p):
 w=c/(1+s*s)
 return [(c+u+2*v)*S+(c+u+v)*Q-c/q+w*D,
         (v/q-(u+2*v)*S-(u+v)*Q+(p*v+s*s*w)*D)/s]
def optrow(p,r,k,a,d,omega):
 s=p**r; t=F(1,s*s); gamma=omega*F(q*q,p**(2*(k+r)))
 delta=[b-A for A,b in zip(a,a[1:])]
 left=sum(x*x+t*(d-x)**2 for x in delta)
 right=(1+t)*sum(x*x for x in delta)+p*t*d*d-2*t*d*a[-1]
 assert a[0]==0 and left==right
 return gamma*right

def rate_bracket(p,r,h,g,kappa,j,T):
 # h λ - g(1+λ²) strictly increasing on [0,1] and root is in (0,1).
 lo,hi=F(0),F(1)
 for z in range(200):
  mid=(lo+hi)/2
  if h*mid>=g*(1+mid*mid):hi=mid
  else:lo=mid
 def limiting(lam):
  S=1/(q*(1-lam)); D=kappa*(2*S-F(1,q)); Q=(p-2)*j*D
  return boundary(S,D,Q,p**r,p)
 ab=list(zip(limiting(lo),limiting(hi)))
 b=[(min(x),max(x)) for x in ab]
 A=inv(T)
 P=[]
 for i in range(2):
  for j0 in range(2):
   x=[A[i][j0]*s*t for s in b[i] for t in b[j0]]
   P.append((min(x),max(x)))
 a,b0=sum(x for x,y in P),sum(y for x,y in P)
 lower=(v/q)**2/(2*c+p*(u+v))
 assert lower<=a<b0 and b0-a<F(1,10**18)
 cuts=10**6
 L=int(a*cuts)
 assert b0*cuts<L+1
 return L

def raw_switch(G,H,K,Q,s):
 def raw(g,q0):return [[q0*t*z for z in WF] for t in g]
 def alpha(u):return u[0]
 def beta(u):return [a+s*b for a,b in zip(*u)]
 def cross(a,b,k=1,l=1):return [k*x-l*y for x,y in zip(a,b)]
 a,b,c0,d=raw(G,126),raw(H,-98),raw(K,126),raw(Q,-98)
 return (cross(alpha(a),alpha(c0)),cross(alpha(b),alpha(d)),
         cross(beta(a),beta(d),-98,126),cross(beta(b),beta(c0),126,-98))
def raw_read_control(p,r,n,Z,o):
 s=p**r
 def L(a,d):return (o[0]+a,o[1]+F(d-a)/s)
 assert WF[28]-WF[12]-WF[20]==1
 assert sum(x*x for x in WF)==F(315,124)
 for k in range(n):
  z=Z[p*k:p*(k+1)]
  A=Z[p*(k+1)] if k+1<n else F(0)
  a=[0]+z[:-1]+[A]; d=z[-1]
  assert len(a)==p+1
  for x,y in zip(a,a[1:]):
   U=L(x,0); V=L(y,d)
   beta=o[0]+s*o[1]+d
   B=(beta/(1+s*s),s*beta/(1+s*s))
   for X,Y,alpha in ((U,(o[0]+x,0),True),(V,(o[0]+y,0),True),(U,o,False),(V,B,False)):
    rows=raw_switch(X,Y,Y,X,s) if alpha else raw_switch(X,Y,X,Y,s)
    assert all(not e for r0 in rows for e in r0)
   f=lambda a:q*a*(WF[28]-WF[12]-WF[20])
   actual=[f(b)-18*(7*a) for a,b in zip(U,V)]
   assert actual==[q*(b-a) for a,b in zip(U,V)]
   t=[x/p**(k+r) for x in actual]
   assert [p**(k+r)*x for x in t]==actual

def main():
 cases=rawcases=0
 for p,r,nmax in ((2,1,6),(2,3,5),(7,1,4),(7,3,3)):
  s=p**r
  T=schur(physical(p,r,1,periodic=True),[p,p+1],list(range(p)))
  assert psd(sub(T,[[u,0],[0,u]]))
  _,_,_,(h,g,kappa,j)=ground(p,r,1)
  rate=rate_bracket(p,r,h,g,kappa,j,T)
  print(f'EP p={p} r={r}: word-only leading coefficient in ({rate}/10^6,{rate+1}/10^6).')
  for n in range(1,nmax+1):
   M=physical(p,r,n)
   idx=list(range(1,n*p))
   o=[n*p,n*p+1]
   G=pick(M,idx,idx)
   standard=schur(M,[0]+o,idx)
   Z,beta,C,_=ground(p,r,n)
   assert Z[1:]==mv(inv(G),[-M[i][0]/q for i in idx])
   assert beta==[standard[j][0]/q for j in (1,2)]
   assert C==standard[0][0]/q**2
   S=pick(standard,[1,2],[1,2])
   assert psd(sub(S,[[n*u,0],[0,n*u]]))
   W=physical(p,r,n,omega=1)
   P=schur(W,[0]+o,idx)
   S1=pick(P,[1,2],[1,2])
   assert psd(sub(S1,S))
   # Upper using the actual m=0 word-only minimizer as a weighted competitor.
   F0=mm(inv(G),[[-M[i][j] for j in o] for i in idx])
   H=[[0,0]]+F0+[[1,0],[0,1]]
   assert psd(sub(plus_matrix(S,mm(mm(tr(H),sub(W,M)),H)),S1))
   assert all(W[i][j]<=0 for i in range(n*p) for j in range(n*p) if i!=j)
   assert P[1][0]/q>=v/q
   raw_read_control(p,r,n,Z,(F(1,9),-F(2,7)))
   for k in range(n):
    z=Z[p*k:p*(k+1)]; end=Z[p*(k+1)] if k+1<n else 0
    assert optrow(p,r,k,[0]+z[:-1]+[end],z[-1],1)>=0
   cases+=1;rawcases+=4*p*n
  if r>=3:
   b=1 if p==2 else 2
   for n in range(1,nmax+1):
    e=n+2*r-1+b
    fresh=lambda H:min(H,1+max(0,min(H,r)-1,min(max(0,H-1-b),r),min(max(0,H-1-b),n+2*r-2)-n))
    raw=lambda H:min(H,2*r-1)
    assert fresh(r+1)<raw(r+1) and fresh(e-1)<raw(e-1) and fresh(e)==raw(e)
 print(f'EP {cases} exact native boundary/physical Gram comparisons; {rawcases} literal switch occurrences.')
 print('EP weighted-row telescoping, m=0 origin upper/lower Schur tests and retained EJ clocks passed.')

def plus_matrix(A,B):return [plus(a,b) for a,b in zip(A,B)]
if __name__=='__main__':main()
