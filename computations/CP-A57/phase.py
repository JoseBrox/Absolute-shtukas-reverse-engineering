# reproduce A54/IR16 actual marked roots at the split good prime, F_p^2 = F_p[sqrt5]
p0=2857
enc=lambda a,b=0:a%p0+p0*(b%p0)
dec=lambda x:(x%p0,x//p0)
def plus(x,y):
 a,b=dec(x);c,d=dec(y);return enc(a+c,b+d)
def neg(x):
 a,b=dec(x);return enc(-a,-b)
def sub(x,y):return plus(x,neg(y))
def mul(x,y):
 a,b=dec(x);c,d=dec(y);return enc(a*c+5*b*d,a*d+b*c)
def fp(x,n):
 if n<0:return fp(fp(x,p0*p0-2),-n)
 r=1
 while n:
  if n&1:r=mul(r,x)
  x=mul(x,x);n//=2
 return r
def div(x,y):assert y;return mul(x,fp(y,-1))
def prod(*args):
 r=1
 for x in args:r=mul(r,x)
 return r
sq=lambda x:mul(x,x)
lam=div(96,215);mu=sub(1,lam);zeta=1133;ii=896
assert sq(zeta)==ii and sq(ii)==p0-1

def add(P,Q):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u and plus(y,v)==0:return None
 s=div(plus(sub(prod(3,x,x),prod(2,plus(1,lam),x)),lam),prod(2,y)) if x==u else div(sub(v,y),sub(u,x))
 X=sub(sub(plus(sq(s),plus(1,lam)),x),u)
 return X,sub(mul(s,sub(x,X)),y)
A16=(enc(2721,503),enc(505,762));B16=(enc(2112,735),enc(533,2118));dbl=lambda P:add(P,P)
assert dbl(A16)==(231,2726) and dbl(B16)==(262,2508)
def mult(P):
 r=[None]
 for k in range(1,16):r.append(add(r[-1],P))
 assert add(r[-1],P) is None
 return r
aa=mult(A16);bb=mult(B16);point=lambda a,b:add(aa[a%16],bb[b%16])
f0=lambda P:div(sub(sq(P[0]),lam),prod(2,P[1]));f1=lambda P:div(sub(sq(sub(P[0],1)),mu),prod(2,P[1]))
def roots(P,Q,z):
 A=dbl(P);B=dbl(Q);r=dbl(A)[0];s=sub(dbl(B)[0],1);i=sq(z);sqrt2=plus(z,fp(z,-1));x=f0(A);y=f1(B)
 assert sq(r)==lam and sq(s)==mu and sq(sqrt2)==2
 def chain(a8,a16,a1,b1,u):
  assert sq(a8)==b1 and plus(prod(2,a8),a1)==fp(plus(1,u),4)
  v=div(sub(plus(plus(a16,a1),div(b1,a16)),fp(plus(1,u),4)),prod(2,sq(plus(1,u))))
  assert sq(v)==prod(2,u,plus(1,sq(u)))
  return v
 ax=lambda P:div(sq(plus(neg(P[0]),r)),neg(P[0]))
 bx=lambda P:div(sq(sub(sub(P[0],1),s)),sub(P[0],1))
 u=neg(mul(i,x));v=chain(ax(A),ax(P),sub(plus(1,sq(r)),mul(6,r)),neg(prod(4,r,sq(sub(1,r)))),u)
 L=div(prod(fp(z,3),sqrt2,i,f1(A)),v)
 assert div(bx(B),prod(2,plus(1,s)))==y
 w=chain(bx(B),bx(Q),plus(plus(1,sq(s)),mul(6,s)),prod(4,s,sq(plus(1,s))),y)
 M=div(w,mul(sqrt2,f0(B)))
 assert sq(L)==fp(x,-1) and fp(L,8)==fp(lam,-1) and sq(M)==y and fp(M,8)==mu
 return L,M
L0,M0=roots(A16,B16,zeta); logs8={fp(zeta,k):k for k in range(8)}
from itertools import product
phases={}
for a,b,c,d in product(range(1,16,2),range(0,16,2),range(0,16,2),range(1,16,4)):
 g=(a,b,c,d);chi=(a*d-b*c)%8;L,M=roots(point(a,c),point(b,d),fp(zeta,chi));l=logs8[div(L,L0)];m=logs8[div(M,M0)]
 assert (a*b//2-chi*m-4*((a*a-1)//8))%8==0
 phases[g]=(l,m)
print('linked phases',len(phases))
