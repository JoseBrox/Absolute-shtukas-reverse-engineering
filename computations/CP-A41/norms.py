"""Search actual S-unit norms in the degree-16 field (finite search only)."""
from fractions import Fraction as Q
from itertools import product,combinations
from functools import lru_cache
mu=Q(119,215);lam=1-mu
Z=(Q(0),)*4;O=(Q(1),Q(0),Q(0),Q(0));u=(Q(0),Q(1),Q(0),Q(0));v2=(Q(0),Q(2),Q(0),Q(2))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def sc(a,c):return tuple(c*x for x in a)
def mul(a,b):
 c=[Q(0)]*4
 for i,x in enumerate(a):
  if not x:continue
  for j,y in enumerate(b):
   if y:c[(i+j)%4]+=x*y*(mu if i+j>=4 else 1)
 return tuple(c)
def square(a):return mul(a,a)
def norm4(a):
 x,y,z,t=a
 A=x*x+mu*z*z-2*mu*y*t;B=2*x*z-y*y-mu*t*t
 return A*A-mu*B*B

def norm(A,B,C,D):
 P=sub(add(square(A),mul(v2,square(B))),sc(add(square(C),mul(v2,square(D))),lam))
 R=sc(sub(mul(A,B),sc(mul(C,D),lam)),2)
 return norm4(sub(square(P),mul(v2,square(R))))

def mulF(a,b):
 out=[Z]*4
 for i,x in enumerate(a):
  for j,y in enumerate(b):
   z=mul(x,y)
   if i&j&1:z=mul(z,v2)
   if i&j&2:z=sc(z,lam)
   out[i^j]=add(out[i^j],z)
 return tuple(out)
def addF(a,b):return tuple(add(x,y) for x,y in zip(a,b))
def scF(a,c):return tuple(sc(x,c) for x in a)
I=(O,Z,Z,Z);U=(u,Z,Z,Z);V=(Z,O,Z,Z);R=(Z,Z,O,Z)
inv=(1/lam,0,-1/lam,0) # 1/(1+u^2)
AA=(Z,Z,inv,Z);BB=(Z,inv,Z,Z)
assert mulF(mulF(mulF(AA,AA),AA),AA)[0]==sub(O,mulF(mulF(mulF(BB,BB),BB),BB)[0])
S=[2,3,5,7,17,43]
def fac(n):
 if not n:return None
 ans=[];sign=n<0;n=abs(n)
 for p in S:
  a=0
  while n.numerator%p==0:n/=p;a+=1
  while n.denominator%p==0:n*=p;a-=1
  ans.append(a)
 if n!=1:return None
 return (int(sign),*ans)

def search():
 mons={}
 for base,syms in [((U,V,R),('u','v','r')),((AA,BB,U),('a','b','u'))]:
  for i,j,k in product(range(4),range(2),range(2)):
   x=I
   for y,n in zip(base,(i,j,k)):
    for _ in range(n):x=mulF(x,y)
   name=''.join(s+(str(n) if n>1 else '') for s,n in zip(syms,(i,j,k)) if n) or '1'
   mons.setdefault(x,name)
 vals=list(mons);names=list(mons.values());ans={};N=0
 def chk(x,name):
  nonlocal N
  N+=1;f=fac(norm(*x))
  if f and f not in ans:
   ans[f]=name
   if f[4]%2 or f[5]%2: print('ODD NORM',name,f,flush=True)
 for i,x in enumerate(vals):chk(x,names[i])
 for i,j in combinations(range(len(vals)),2):
  for c in (-3,-2,-1,1,2,3):chk(addF(vals[i],scF(vals[j],c)),f'{names[i]}+{c}*{names[j]}')
 for i,j,k in combinations(range(len(vals)),3):
  for c,d in product((-1,1),repeat=2):chk(addF(addF(vals[i],scF(vals[j],c)),scF(vals[k],d)),f'{names[i]}+{c}*{names[j]}+{d}*{names[k]}')
 print('cases',N,'S norm vectors',len(ans));print(ans)
 return ans
if __name__=='__main__':search()
