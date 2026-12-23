#!/usr/bin/env python3
"""Rational surplus and score-cover constants for the moving-terminal union.

Uses only the Python standard library. The predecessor replays check
the fixed-terminal count selection and the native signed terminal graph.
This file does not simulate Gaussian admission or any physical norm.
"""

from fractions import Fraction as F
from math import factorial
from decimal import Decimal, localcontext
def plus(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def sub(a,b): return plus(a,neg(b))
def scale(a,k): return (a[0]*k,a[1]*k) if k>=0 else (a[1]*k,a[0]*k)
def summ(*items):
 out=(F(0),F(0))
 for a in items:out=plus(out,a)
 return out
def mulpos(a,b):
 assert a[0]>=0 and b[0]>=0
 return a[0]*b[0],a[1]*b[1]
def alt(terms,n=22):
 s=sum((terms(i) for i in range(n)),F(0));t=s+terms(n)
 return min(s,t),max(s,t)
at=lambda x:alt(lambda i:(-1)**i*x**(2*i+1)/F(2*i+1))
pi=sub(scale(at(F(1,5)),16),scale(at(F(1,239)),4))
norm=(F(2506628274,10**9),F(2506628275,10**9))
assert norm[0]**2 < 2*pi[0] and norm[1]**2>2*pi[1]
k=(1/norm[1],1/norm[0])
def phi(x):return mulpos(k,alt(lambda i:(-1)**i*(x*x/2)**i/factorial(i)))
def cdf(x):
 assert 0<=x<=F(6,5)
 y=mulpos(k,alt(lambda i:(-1)**i*x**(2*i+1)/(2**i*factorial(i)*(2*i+1))))
 return plus((F(1,2),F(1,2)),y)
def g_point(x):
 assert x>=0
 q=sub(scale(cdf(x),2),(F(1),F(1)))
 return plus(scale(phi(x),2),scale(q,x))
def g(x):return g_point(x[0])[0],g_point(x[1])[1]


x=F(3,4); ktheta=F(9,10); A=F(19,20); V=F(1,2)
assert cdf(A)[1]<F(5,6)
assert cdf(x)[0]>F(3,5)
assert cdf(V)[0]>F(2,3)+F(8,4800)
f=scale(plus(g((A,A)),g((V,V))),F(1,2))
d=summ(scale(phi(x),2*ktheta),scale(cdf(x),A+(2*ktheta-1)*V),
       (-ktheta*V-(1-ktheta)*A,)*2,neg(f))
assert d[0]>F(1,40)
b=F(1,4800)
assert F(17,8)*F(13,5)<6
assert F(8,7)*F(13,5)<3
assert 8+4+F(7,2)+6*b+6*b/32+12*b < 16
assert 8+4+F(5,2)+6*b+6*b/32+12*b < 15
assert max(2*6,48+6)+(F(2*6,3)+F(2*6+3*(16+1+15),6)) ==76 <80
for s in (-b/32,F(0)):
 for u in (-b,b):
  a1,a2,a3=F(2,3)+s,F(3,4)+u,F(5,6)+s
  assert max(a1,a2,a3,1-a1,1-a2,1-a3)==a3<=F(5,6)
  assert (a3-a1)/3==F(1,18)
  for y in (-b,b):
   v=F(2,3)
   central=(v+8*s-4*u-(F(7,2)+6*u+6*s)*y,
            v+y,v-8*s+4*u+(F(5,2)+6*u+6*s)*y)
   # These polynomials are affine in each box variable separately.
   assert all(F(1,2)<z<v+8*b for z in central)
print('AP27S terminal box: left mean surplus > 1/40 at theta=9/10;')
print('word shifts + mean shifts bounded by 76 sigma, tighten by 80 sigma;')
print('native right marginal p3 mean 1/18, right capacity incidence <=5/6.')
