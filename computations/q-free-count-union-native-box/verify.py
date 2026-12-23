#!/usr/bin/env python3
"""Exact native-box surplus, tightening, and signed right lattice checks.

Uses only the Python standard library. The signed-axis check verifies
the same ordinary lattices as the independent Hermite-form control,
without importing a computer algebra system or inverting a 3-block.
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
def inv(a):
 l,b=F(0),F(6,5)
 assert cdf(l)[1]<a<cdf(b)[0]
 for j in range(25):
  m=(l+b)/2; v=cdf(m)
  if v[1]<a:l=m
  elif v[0]>a:b=m
  else:
   # Derivative Phi >= 19/100 on [0,6/5].
   assert phi(F(6,5))[0]>F(19,100)
   e=(v[1]-v[0])*F(100,19)
   return max(l,m-e),min(b,m+e)
 return l,b
def g_point(x):
 assert x>=0
 q=sub(scale(cdf(x),2),(F(1),F(1)))
 return plus(scale(phi(x),2),scale(q,x))
def g(x):return g_point(x[0])[0],g_point(x[1])[1]

x=F(3,4); ktheta=F(9,10); A=F(19,20); V=F(1,2)
assert cdf(x)[0]>F(3,5)
assert cdf(A)[1]<F(5,6)
assert cdf(V)[0]>F(2,3)+F(8,4800)
f=scale(plus(g((A,A)),g((V,V))),F(1,2))
d=summ(scale(phi(x),2*ktheta),scale(cdf(x),A+(2*ktheta-1)*V),
       (-ktheta*V-(1-ktheta)*A,)*2,neg(f))
assert d[0]>F(1,40)
# Uniform coordinate Lipschitz constants (times sigma for physical scores).
b=F(1,4800)
assert F(17,8)*F(13,5)<6
assert F(8,7)*F(13,5)<3
assert F(15,2)+12*b<8 and F(13,2)+12*b<7
# Using every central bound 24 conservatively.
word_L=30;mean_L=F(2*6,3)+F(2*6+3*24,6)
assert word_L+mean_L<=50
print("Normalized uniform surplus > 1/40 at θ=9/10; witness lower bound:")
with localcontext() as ctx:
 ctx.prec=12
 print(Decimal(d[0].numerator)/Decimal(d[0].denominator))
print("A score tightening of 50σ suffices when parameter sup-norm cell diameter is <=1/N.")

def det3(columns):
 a,b,c=columns
 return (a[0]*(b[1]*c[2]-b[2]*c[1])
         -b[0]*(a[1]*c[2]-a[2]*c[1])
         +c[0]*(a[1]*b[2]-a[2]*b[1]))

# Integral right coordinates in the common basis (e1,e2,e2+e3).
def right_coords(v):
 return v[0],v[1]-v[2],v[2]

def check_right_lattice(columns, scales):
 coords=[right_coords(v) for v in columns]
 assert all(z%s == 0 for v in coords for z,s in zip(v,scales))
 normalized=[tuple(z//s for z,s in zip(v,scales)) for v in coords]
 # These divided integer columns give the full primitive coordinate grid.
 assert abs(det3(normalized))==1

e1,e2,e3=(1,0,0),(0,1,0),(0,0,1)
b1,b2,b3=(1,2,0),(1,1,1),(1,0,3)
low,high=(e1,e2,b3),(e1,b2,b3)
assert det3((e1,e2,(0,1,1)))==1
assert [det3(T) for T in ((b1,b2,b3),high,low,(e1,e2,e3))]==[-1,3,3,1]
check_right_lattice(low,(1,1,3))
check_right_lattice(high,(1,3,1))
t1,t2m,t2p,t3=3200,3599,3601,4000
assert F(t3-t1,3*4800)==F(1,18)
assert F(t2p-t2m,3*4800)==F(1,7200)
assert 2*F(t2p-t2m,3*4800)==4*F(1,4800)/3
print("Integral swept-band lattices: diag(1,1,3), diag(1,3,1).")
print("Right p3 clock 1/18; each signed extreme sweep has row mass 1/7200.")
