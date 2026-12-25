#!/usr/bin/env python3
"""FN signed equation constants and exact finite floor/generic-slope controls."""
from itertools import product
from math import gcd
from collections import Counter

def build(b,s,full):
 names=['y1','y2','y3'] if full else ['x','x0']
 rows=[]
 def eq(**d):rows.append(d)
 if full:
  for i in range(s):
   w=[f'{l}{i}'for l in 'abcdef'];names.extend(w)
   a,u,c,d,e,f=w
   eq(y1=1,**{a:-1,u:-1,c:-1,e:-1})
   eq(y2=1,**{a:-2,c:-1,d:-1})
   eq(y3=1,**{c:-1,e:-3,f:-1})
  names+=['z','z0','ep']
  eq(z=1,z0=-1)
  eq(e0=1,z=1,ep=-1)
  calls=tuple(names)
  outs=('y1','y2','y3')
 else:
  eq(x=1,x0=-1);calls=['x']
  for i in range(s):
   w=[f'{l}{i}'for l in ('k','kk','l','r')];names.extend(w)
   k,kk,l,r=w;calls.append(k)
   eq(**{k:1,kk:-1})
   eq(x=1,**{k:-1,l:-1,r:-1})
  outs=('x',)
 for var in calls:
  for j in range(b):
   dup=f'g_{var}_{j}';names.append(dup)
   eq(**{var:1,dup:-1})
 for x in outs:eq(**{x:1})
 return [[r.get(x,0)for x in names]for r in rows]

def det(a):
 a=[list(r)for r in a];n=len(a);h=1
 for k in range(n-1):
  v=a[k][k];assert v
  for i in range(k+1,n):
   d=a[i][k]
   for j in range(k+1,n):
    a[i][j],r=divmod(a[i][j]*v-d*a[k][j],h);assert r==0
   a[i][k]=0
  h=v
 return a[-1][-1]
def gram(A):
 return [[int(i==j)+sum(a*b for a,b in zip(u,v))for j,v in enumerate(A)]for i,u in enumerate(A)]

small=whole=0
for s,b in product((3,4),range(5)):
 A=build(b,s,False)
 assert (len(A),len(A[0]))==(2*s+2+b*(s+1),4*s+2+b*(s+1))
 # a=(b+3)/2, denominator 2^{s+1} canceled against equality rows.
 E=3*b+11
 expect=2**(b*(s+1))*E**(s-1)*((b+5)*E+2*s*(b+3))
 assert det(gram(A))==expect
 small+=1
 A=build(b,s,True);v=6*s+6
 assert (len(A),len(A[0]))==(3*s+5+b*v,(b+1)*v)
 assert Counter(sum(a*a for a in x)for x in A)=={5:s,7:s,12:s,2:b*v+1,3:1,1:3}
 assert 0<det(gram(A))<=624**s*12*3**(b*v)*2**3
 whole+=1

def lg(n,p):
 i=0
 while n%p==0:n//=p;i+=1
 assert n==1
 return i
def image(cols,m):
 return {tuple(sum(t*c[j]for t,c in zip(x,cols))%m for j in range(len(cols[0])))
         for x in product(range(m),repeat=len(cols))}
def val(a,p):
 n=0
 while a%p==0:a//=p;n+=1
 return n

cases=0
for p,j,d,c,e in product((2,3,5),(1,2,3),(1,2,6),(1,2,6),(1,3)):
 m=p**j
 # Equation d*x=0 and read c*x+e*y on one full input, with genuine ordinary x=0.
 f={ (c*x+e*y)%m for x in range(m)if (d*x)%m==0 for y in range(m)}
 o={e*y%m for y in range(m)}
 length_f,length_o=lg(len(f),p),lg(len(o),p)
 A={(d*x)%m for x in range(m)}
 AB={(d*x%m,(c*x+e*y)%m)for x,y in product(range(m),repeat=2)}
 gA=j-lg(len(A),p);gAB=2*j-lg(len(AB),p)
 assert length_f==j+gA-gAB
 assert 0<=j-length_o<=gAB and 0<=length_f-length_o<=gA
 cases+=1

directions=0;enlarged=0
for p,j in product((2,3,5),(1,2)):
 m=p**j
 # Same low full neutral M; B is the pair of later coordinates. M is
 # primitive and meets B trivially integrally, but not after reduction.
 M=[(p,1,1)]; B=[(0,1,0),(0,0,1)]
 N=image(M,m)&image(B,m)
 assert len(N)==p
 assert set((0,x,0)for _,x,y in N)!=N  # genuinely joint low neutral
 for a,c in product((1,p),(1,p)):
  V=M+[(0,a,0)];W=M+[(0,0,c)]
  U=image(V,m);Z=image(W,m);S=image(V+W,m)
  d=lg(len(U),p)-lg(len(U&Z),p)
  assert d==lg(len(S),p)-lg(len(Z),p)
  dv=2*j-lg(len(U),p);dw=2*j-lg(len(Z),p);ds=3*j-lg(len(S),p)
  assert dv>=0 and dw>=0 and ds>=0
  assert d-j==dw-ds and max(d-j,0)<=dw
  # The exact nonnested ambient floor can contain ordinary V elements
  # not themselves ambient-zero, because they agree with W after reduction.
  if len(U&Z)>len(image(M,m)):enlarged+=1
  directions+=1
assert enlarged
print('FN fixed signed pp checks: exact detector read determinants',small,'and full three-row Gram bounds',whole)
print('FN finite actual arithmetic identities: projected ordinary primitive-hull debit',cases,'signed directional slopes',directions)
print('FN coupled low neutral and nonnested floors distinguished; no full-prime high-to-low inference.')
