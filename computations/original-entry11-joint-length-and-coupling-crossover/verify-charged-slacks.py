#!/usr/bin/env python3
"""ES exact original-row plateau/optional-slack controls (EL/EP frozen stock)."""
from fractions import Fraction as F
from itertools import product
q=126
den=236649560888355213951850171864509
c,u,v=(F(a,den) for a in (1260114734766645659185963254899976330737,
                         1260623999069781542988083496836980147313,
                         1269658849726557039215482332307106150402))
WF=tuple(F(x,124) for x in (0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-22,0,-35,0,22,0,0,62,40,124,89,-62,-40,0,0,0,-9,0,0,0,9,0,0,0,-9,0,0,0,9,0,0,0,-13,0,-35,0,13,0,0,8,-5,16,-19,-8,5))
assert WF[28]-WF[12]-WF[20]==1 and sum(x*x for x in WF)==F(315,124)
assert v-c==q*q*F(315,124)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def tr(A):return list(zip(*A))
def mm(A,B):return [[dot(a,b) for b in tr(B)] for a in A]
def mv(A,b):return [dot(a,b) for a in A]
def inv(M):
 n=len(M)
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
 B=mm(mm(pick(M,I,J),inv(pick(M,J,J))),pick(M,J,I))
 return [[x-y for x,y in zip(a,b)]for a,b in zip(A,B)]
def plus(a,b):return [x+y for x,y in zip(a,b)]
def scale(k,a):return [k*x for x in a]
def diff(a,b):return plus(a,scale(-1,b))

def rows(p,n,omega,eps=None):
 # eps=None means the exact first three coefficients in eps; otherwise evaluate.
 N=p*n+2
 def e(i=None):return [F(j==i) for j in range(N)]
 def end(k):return e(p*k) if k<n else e()
 W=[[[F(0)]*N for _ in range(N)]for _ in range(3 if eps is None else 1)]
 def charge(a,x0,x1=None,b=0): # (a+b eps^2) × (x0+eps x1)^2 truncated if eps=None
  if x1 is None:x1=e()
  if eps is not None:
   a=a/(1+eps**2) if b == -a and b!=0 else a+b*eps**2
   x0=plus(x0,scale(eps,x1)); x1=e(); coeffs=[a]
  else:coeffs=[a,0,b]
  for i,C in enumerate(coeffs):
   if not C: continue
   for j,x in enumerate((x0,x1)):
    for k,y in enumerate((x0,x1)):
     if i+j+k>=len(W):continue
     for I,z in enumerate(x):
      if z:
       for J,w in enumerate(y):
        if w:W[i+j+k][I][J]+=C*z*w
 o1,o2=e(N-2),e(N-1)
 charge(u,o1);charge(u,o2)
 for k in range(n):
  a=[e(),end(k)]+[e(p*k+j-1) for j in range(2,p)]+[end(k+1)]
  d=e(p*k+p-1)
  for j,x in enumerate(a[1:-1]):charge(v if (k,j)==(0,0) else c,plus(o1,x))
  charge(c,plus(o2,d),o1,b=-c)
  for j in range(p):
   charge(u,plus(o1,a[j]));charge(u,o2,scale(-1,a[j]))
   charge(v,plus(o1,a[j+1]));charge(v,plus(o2,d),scale(-1,a[j+1]))
   delta=diff(a[j+1],a[j])
   gamma=omega*F(q*q,p**(2*k))
   charge(0,delta,b=gamma);charge(0,d,scale(-1,delta),b=gamma)
 return W if eps is None else W[0]

def native_row(p,r):
 # At the epsilon=0 relative profile, evaluate the actual two-tag raw rows at
 # the genuine finite P, with exact compulsory tag-2 gauges (d=D=0).
 s=p**r
 a=[F(0),F(1,q)]+[F(0)]*(p-1)
 def raw(g,q0):return [[q0*t*z for z in WF] for t in g]
 def alpha(u):return u[0]
 def beta(u):return plus(u[0],scale(s,u[1]))
 def switch(G,H,K,Q):
  a,b,c0,d=raw(G,126),raw(H,-98),raw(K,126),raw(Q,-98)
  return [diff(alpha(a),alpha(c0)),diff(alpha(b),alpha(d)),
          diff(scale(-98,beta(a)),scale(126,beta(d))),
          diff(scale(126,beta(b)),scale(-98,beta(c0)))]
 f=lambda u:q*u*(WF[28]-WF[12]-WF[20])
 active=[]
 for x,y in zip(a,a[1:]):
  U,V=(x,-x/s),(y,-y/s)
  for G,H in [(U,(x,F(0))),(V,(y,F(0)))]:
   assert not any(z for row in switch(G,H,H,G) for z in row)
   assert not any(z for row in switch(G,(0,0),G,(0,0)) for z in row)
  actual=[(f(b)-18*(7*a0))/s for a0,b in zip(U,V)]
  assert actual==[q*(y-x)/s,-q*(y-x)/s**2]
  active.append(dot(actual,actual))
 assert sum(x>0 for x in active)==2 and sum(active)==2*F(1,s*s)*(1+F(1,s*s))

def main():
 cs,bc=(u+2*v)/q**2,(u+2*v)/q
 L=bc**2/u
 cases=native=0
 for p,omega,n in product((2,7),(F(0),F(1),F(7,3)),(1,2,5)):
  N=p*n+2;o=[N-2,N-1];free=list(range(1,N-2))
  M0,M1,M2=rows(p,n,omega)
  T=schur(M0,[0]+o,free)
  U0=u*n+2*u+3*v
  assert T==[[cs*q*q,bc*q,0],[bc*q,U0,0],[0,0,u*(p*n+1)]]
  assert schur(M0,[0],list(range(1,N)))[0][0]/q**2==cs-bc**2/U0
  g1=[M1[i][0]/q for i in free]
  assert g1==[(-v/q if i==p-1 else F(0)) for i in free]
  assert M2[0][0]/q**2==(u+v)/q**2+2*omega
  h=(M2[0][0]/q**2)-dot(g1,mv(inv(pick(M0,free,free)),g1))
  assert h==((u+v)-v*v/(p*v+c))/q**2+2*omega
  for r in (2,4):
   eps=F(1,p**r)
   A=rows(p,n,omega,eps)
   B=rows(p,n,omega,-eps)
   aa=schur(A,[0]+o,free)
   bb=schur(B,[0]+o,free)
   assert bb==[[x*((-1) if (i==2)^(j==2) else 1) for j,x in enumerate(row)]for i,row in enumerate(aa)]
   if omega:
    C0=schur(rows(p,n,0,eps),[0],free+o)[0][0]/q**2
    C1=schur(A,[0],free+o)[0][0]/q**2
    assert C1>=C0
    G0=schur(rows(p,n,0,eps),[0],free)[0][0]/q**2
    G1=aa[0][0]/q**2
    assert abs((G1-G0)/(eps*eps)-2*omega)<=50*omega*eps**2
  cases+=1
 for p,r in product((2,7),(1,3,5)):
  native_row(p,r);native+=4*p
  a=((u+v)-v*v/(p*v+c))/q**2
  assert a>0 and L/(a+2)<L/a
 print(f'ES {cases} exact native-row jet and finite plateau comparisons; {native} literal 64-coordinate switch uses.')
 print('ES exact two original charged differences, parity and fixed weighted optional slack checks passed.')
 print('ES fixed weights: the positive observer slack changes volume only; EJ measurement and prime clocks are unchanged.')
if __name__=='__main__':main()
