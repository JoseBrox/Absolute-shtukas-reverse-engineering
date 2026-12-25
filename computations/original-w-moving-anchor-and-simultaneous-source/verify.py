#!/usr/bin/env python3
"""Exact algebra and EX/FG interval/coefficient controls; not a W realization."""
from fractions import Fraction as F
from random import Random
from itertools import product
from math import prod

def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(a):return list(map(list,zip(*a)))
def mul(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def plus(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def minus(a,b):return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def join(a,b):return [r+s for r,s in zip(a,b)]
def scalar(a,c):return [[F(x)*c for x in r] for r in a]
def inverse(a):
 n=len(a);m=join(a,eye(n));m=[list(map(F,r)) for r in m]
 for j in range(n):
  r=next(i for i in range(j,n) if m[i][j]);m[j],m[r]=m[r],m[j]
  m[j]=[x/m[j][j] for x in m[j]]
  for i in range(n):
   if i!=j and m[i][j]:
    c=m[i][j];m[i]=[x-c*y for x,y in zip(m[i],m[j])]
 assert [r[:n] for r in m]==eye(n)
 return [r[n:] for r in m]
def det(a):
 n=len(a);m=[list(map(F,r)) for r in a];d=F(1)
 for j in range(n):
  r=next((i for i in range(j,n) if m[i][j]),None)
  if r is None:return F(0)
  if r!=j:m[j],m[r]=m[r],m[j];d=-d
  q=m[j][j];d*=q
  for i in range(j+1,n):
   if not m[i][j]:continue
   c=m[i][j]/q;m[i]=[x-c*y for x,y in zip(m[i],m[j])]
 return d
def project(b,g):
 if not b[0]:return scalar(g,0)
 a=mul(tr(b),g)
 return mul(mul(b,inverse(mul(a,b))),a)
def gram(b,g):return mul(mul(tr(b),g),b)
def columns(n,ix):return [[F(i==j) for j in ix] for i in range(n)]
def ratio_direct(e,g,common):
 return det(gram(e,mul(g,minus(eye(len(g)),project(common,g)))))/det(gram(e,g))

R=Random(270601)
trials=0;directional=0;strict=0;zero=0;source_check=0
for case in range(72):
 a=2+case%2;b=4+case%3;h=a+b
 i=eye(h);B=columns(h,range(a,h));E0=columns(h,range(a))
 # B is the actual algebraic collar span for this algebra control.
 # The held earlier chart C is oblique to it in this fixed positive form.
 crows=[[R.randrange(-2,3) for _ in range(a)] for _ in range(b)]
 C=plus(E0,mul(B,crows))
 assert det(join(C,B))==1
 seed=[[F(R.randrange(-2,3)) for _ in range(h+1)] for _ in range(h)]
 d=join(i,seed)
 g=inverse(mul(d,tr(d)))  # actual least form for this generic full-source test
 PB=project(B,g)
 # N is one coupled B_L/B_R line, not two copies; G adds one direction.
 NN=plus(columns(h,[a]),columns(h,[h-1]))
 G=join(NN,columns(h,[a+1]))
 projectG=project(G,g);projectN=project(NN,g)
 assert mul(projectN,projectG)==projectN
 ma=plus(C,mul(B,[[R.randrange(-2,3) for _ in range(a)] for _ in range(b)]))
 if case%12==0:
  ma=mul(minus(i,PB),ma)  # special zero anchor-angle control
 M=join(ma,NN)
 common=join(ma,G)
 A=mul(minus(i,PB),ma)
 L=mul(mul(mul(minus(PB,projectN),ma),inverse(gram(A,g))),mul(tr(A),g))
 assert mul(L,A)==mul(minus(PB,projectN),ma)
 Lg=mul(minus(PB,projectG),L)
 Ladj=mul(mul(inverse(g),tr(Lg)),g)
 q=inverse(plus(i,mul(Lg,Ladj)))
 pd=minus(PB,projectG)
 assert mul(mul(pd,minus(i,project(common,g))),pd)==mul(mul(pd,q),pd)
 # One-direction and genuinely joint nonnested controls.
 singles=(columns(h,[a+2]),columns(h,[a+3]),columns(h,[a+2,a+3]))
 for t in singles:
  e=mul(pd,t);pe=project(e,g)
  direct=ratio_direct(e,g,common)
  num=det(plus(i,mul(mul(Ladj,minus(i,pe)),Lg)))
  den=det(plus(i,mul(Ladj,Lg)))
  assert direct==num/den==det(gram(e,mul(g,q)))/det(gram(e,g))
  assert 0<direct<=1
  assert (direct==1)==(mul(pe,Lg)==scalar(i,0))
  directional+=1
  if direct<1:strict+=1
  else:zero+=1
 # Independently solve the inherited full-source quotient for one E direction.
 # In S take perpendicular projection off d^-1(common) via row annihilator.
 e=mul(pd,singles[0])
 # A y lies in common iff (I-P_common)y=0, using any positive-measure
 # projector; retain independent equations using the known t projection.
 Nread=minus(i,project(common,g))
 rows=[]
 for row in mul(Nread,d):
  try:
   rr=rows+[row]
   if det(mul(rr,tr(rr))):rows=rr
  except StopIteration:
   raise AssertionError
 assert rows
 bval=mul(Nread,e)
 min_cut=mul(mul(tr(rows),inverse(mul(rows,tr(rows)))),rows)
 # d^T g e is the full least source of e; orthogonal projection onto the
 # independent row space is the minimum after allowing actual common output.
 direct_lift=mul(mul(tr(d),g),e)
 shortened=mul(min_cut,direct_lift)
 assert mul(Nread,mul(d,shortened))==bval
 assert mul(tr(shortened),shortened)==gram(e,mul(g,minus(i,project(common,g))))
 source_check+=1
 trials+=1
assert min(strict,zero)>0

geom=zero_geom=0
kappa=F(1,16);r=F(1,4000*48000);w=r/16;lam=r/180
a0=F(43,100);term0=F(1)
for n in range(9,53):
 for t in range(1,(n+1)//2):
  for theta in [-lam/256,F(0),lam/256]:
   l=t-1;k=n-t+1
   s=lambda j: j*w/n
   a=lambda j:a0-3*r/2+s(j)-theta
   b=lambda j:a0+3*r/2+s(j)+theta
   f=lambda j:term0-r+kappa*s(j)+theta
   e=lambda j:term0+r-kappa*s(j)-theta
   tau=-r+theta
   assert a(0)==a0-5*r/2-tau  # earliest literal DJ plus cutoff
   assert a(0)<a(t)<b(n-t)<b(n)
   assert a(t)<b(0)<=b(l)<=b(n-t) and a(t)<=a(k)<=a(n)<b(n-t)
   assert f(0)<=f(l)<e(l)<=e(0) and f(k)<=f(n)<e(n)<=e(k)
   gap=w*(t-1)/n
   assert [b(l)-b(0),a(l)-a(0),a(n)-a(k)]==[gap]*3
   assert [f(l)-f(0),e(0)-e(l),f(n)-f(k)]==[kappa*gap]*3
   if t>1:assert f(l)>f(0)
   if t==1:
    assert (a(0),b(l),f(0),e(l))==(a(0),b(0),f(0),e(0))
    assert (a(k),b(n),f(k),e(n))==(a(n),b(n),f(n),e(n))
    zero_geom+=1
   geom+=1

b1=(1,2,0);b2=(1,1,1);e1=(1,0,0);e3=(0,0,1);l1=(1,0)
dot=lambda v,w:sum(x*y for x,y in zip(v,w))
for n in range(20,101):
 assert prod([dot(b1,e1),dot(e3,e3)]+[dot(b2,b2)]*(n-2)+[dot(l1,l1)]*n)==3**(n-2)
print('FP exact EX/FG original endpoints:',geom,'families/grades;',zero_geom,'t=1 coincident guarded cases.')
print('FP exact marked coefficient control: 81 original word lengths; excluded 1+ contraction 3^(N-2).')
print('FP exact rational algebra controls:',trials,'coupled-anchor models,',directional,
      'directional/joint Schur and Jacobi comparisons;',strict,'strict,',zero,'zero.')
print('FP exact full-output double-quotient controls:',str(source_check)+'; no supplied native real metric inferred.')
