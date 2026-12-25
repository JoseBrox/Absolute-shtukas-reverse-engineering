#!/usr/bin/env python3
"""EP exact local stock-word quadratics; certify the coefficient with rational intervals."""
from fractions import Fraction as Q
from math import isqrt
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

def matrix(p,r,n=None,compressed=False):
 """Read the actual per-row U,V,D and alpha terminal cost on its original coordinates."""
 P=p**r
 nvars=(4 if p==2 else 5) if compressed else (p+2 if n is None else n*p+2)
 O=[[Q(i==j) for i in range(nvars)] for j in range(nvars)]
 o1,o2=O[:2]; zero=[Q(0)]*nvars
 Qm=[[Q(0)]*nvars for _ in range(nvars)]
 def sq(c0,x):
  I=[i for i,t0 in enumerate(x) if t0]
  for i in I:
   for j in I:Qm[i][j]+=c0*x[i]*x[j]
 def cell(vals,D):
  for a in vals[1:-1]:sq(c,add(o1,a))
  sq(c/(1+P*P),add(o1,scale(P,o2),D))
  for a,b in zip(vals,vals[1:]):
   sq(u,add(o1,a));sq(u,add(o2,scale(-Q(1,P),a)))
   sq(v,add(o1,b));sq(v,add(o2,scale(Q(1,P),add(D,scale(-1,b)))))
 if n is None:
  a=O[2]; D=O[-1]
  zs=[O[3]]*(p-2) if compressed and p>2 else O[3:-1]
  vals=[zero,a]+zs+[a]
  assert len(vals)==p+1
  cell(vals,D)
 else:
  assert not compressed
  sq(u,o1);sq(u,o2);sq(v-c,add(o1,O[2]))
  for k in range(n):
   i=2+p*k
   a=O[i]; D=O[i+p-1]; end=O[i+p] if k<n-1 else zero
   cell([zero,a]+O[i+1:i+p-1]+[end],D)
 return Qm

def params(p,r):
 P=p**r; d=Q(1,P*P); w=c/(1+P*P)
 B=v*d; H=(u+v)*(1+d)+c; V=v*(1+d)
 R=p*B+w-(p-2)*B*B/H
 g=B*B/R; K=H+V-2*g
 assert R>0 and K>2*g>0
 return P,w,B,H,V,R,g,K

def gradient(p,r,S):
 P,w,B,H,V,R,g,K=params(p,r)
 D=(B/R)*(2*S-Q(1,q)); Z=(p-2)*(B/H)*D
 return [(c+u+2*v)*S+(c+u+v)*Z-c/q+w*D,
         (v/q-(u+2*v)*S-(u+v)*Z+(p*v+P*P*w)*D)/P]

def finite_S(p,r,n):
 """Grounded sum of A0,...,A_{n−1} using the actual tridiagonal equations."""
 P,w,B,H,V,R,g,K=params(p,r)
 J=[[K if i==j else -g if abs(i-j)==1 else Q(0)
     for j in range(n-1)] for i in range(n-1)]
 tail=mv(inv(J),[g/q]+[Q(0)]*(n-2)) if n>1 else []
 return Q(1,q)+sum(tail)

def bounded_S(p,r):
 P,w,B,H,V,R,g,K=params(p,r)
 D=K*K-4*g*g
 E=10**100
 f=isqrt((D.numerator*E*E)//D.denominator)
 d0,d1=Q(f,E),Q(f+1,E)
 assert d0*d0<=D<d1*d1
 e0,e1=2*g/(K+d1),2*g/(K+d0)
 assert 0<e0<=e1<1
 return Q(1,q)/(1-e0),Q(1,q)/(1-e1)

def coefficient_interval(p,r,Sbulk):
 us=inv(Sbulk)
 s0,s1=bounded_S(p,r)
 b0,b1=gradient(p,r,s0),gradient(p,r,s1)
 assert min(b0[0],b1[0])>=v/q
 df=[y-x for x,y in zip(b0,b1)]
 evaluate=lambda z:dot(z,mv(us,z))
 out=[evaluate(b0),evaluate(b1)]
 if df!=[0,0]:
  w=-dot(b0,mv(us,df))/dot(df,mv(us,df))
  if 0<w<1:out.append(evaluate(add(b0,scale(w,df))))
 return min(out),max(out),[mv(us,b0),mv(us,b1)]

def rounded_interval(a,b,k=1000):
 return Q((a*k).numerator//(a*k).denominator,k),Q(-((-b*k).numerator//(-b*k).denominator),k)

checks=0
for p,r in ((2,1),(2,3),(7,1),(7,3)):
 Sbulk=schur(matrix(p,r),[0,1])
 Tbulk=schur(matrix(p,r,compressed=True),[0,1])
 assert Sbulk==Tbulk
 P=p**r
 eps=Q(1,P*P)
 h={a:c+(u+a*v)*(1+eps) for a in (1,2)}
 zz=(p-1)*u*eps-eps**2*u*u*((p-2)/h[1]+1/h[2])
 yy=p*v*eps+c/(1+P*P)-eps**2*v*v*((p-2)/h[1]+4/h[2])
 zy=eps**2*u*v*((p-2)/h[1]+2/h[2])
 xi=zz-zy*zy/yy
 assert xi>0 and Sbulk==[[u+xi,P*xi],[P*xi,u+P*P*xi]]
 for n in (1,2,4):
  P=schur(matrix(p,r,n),[0,1,2])
  b_n=[P[i][2]/q for i in (0,1)]
  assert b_n==gradient(p,r,finite_S(p,r,n))
  Cbar=P[2][2]/(q*q)
  S_n=[[P[i][j] for j in (0,1)] for i in (0,1)]
  H=schur(matrix(p,r,n),[2])[0][0]/(q*q)
  assert Cbar-H==dot(b_n,mv(inv(S_n),b_n))>0
  checks+=1
 lo,hi,dirs=coefficient_interval(p,r,Sbulk)
 a,b=rounded_interval(lo,hi)
 print(f'p={p}, r={r}: leading coefficient in ({a}, {b})')
 assert 0<a<lo<=hi<b and b-a==Q(1,1000)
 print('  limit origin vector signs at m>0:', tuple('+' if max(z[k] for z in dirs)<0 else '-' if min(z[k] for z in dirs)>0 else '?' for k in (0,1)))
print(f'EP exact original-row finite Schur and gradient comparisons: {checks}; periodic reductions: 4')
print('Intervals use rational endpoints of sqrt; limits follow from the analytic boundary argument, not extrapolation.')
