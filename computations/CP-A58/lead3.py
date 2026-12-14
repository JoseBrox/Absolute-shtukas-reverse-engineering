# exact residue calculation at the lambda cusp p=3, using F_{3^4}=F9[sqrt(H)].
from fractions import Fraction as F

def p3_lead(T,sw,o):
 p=3;N=T.N;assert N==8;H=T.exp[1];ns=2 # nonsquare in F3
 # T.setup uses the first nonsquare 2
 def m2(a,b):x,y=a;u,v=b;return ((x*u+ns*y*v)%p,(x*v+y*u)%p)
 def a2(a,b):return tuple((x+y)%p for x,y in zip(a,b))
 def m(a,b):
  x,y=a[:2],a[2:];u,v=b[:2],b[2:];return a2(m2(x,u),m2(m2(y,v),H))+a2(m2(x,v),m2(y,u))
 def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
 def neg(a):return tuple(-x%p for x in a)
 def sub(a,b):return add(a,neg(b))
 one=(1,0,0,0);om=(0,0,1,0)
 def pw(a,n):
  n%=80;r=one
  while n:
   if n&1:r=m(r,a)
   a=m(a,a);n//=2
  return r
 def div(a,b):assert any(b);return m(a,pw(b,79))
 def rat(x):return (x%3,0,0,0)
 def res(a):assert a[0]==0 and a[1].denominator==1;return T.exp[int(a[1])%8]+(0,0)
 it=pw(om,4);assert pw(it,2)==rat(-1)
 def xy(w,sg):
  x=div(m(rat(-4),w),pw(sub(one,w),2));D=div(m(w,add(one,w)),pw(sub(one,w),3));y=m(m(rat(4*sg),it),D);assert pw(y,2)==m(pw(x,2),sub(x,one));return x,y
 def f0(x,y):return div(pw(x,2),m(rat(2),y))
 def f1(x,y):return div(sub(pw(sub(x,one),2),one),m(rat(2),y))
 w8=pw(om,2*sw);w16=pw(om,sw);x,y=xy(w8,1);sg=1 if f1(x,y)==one else -1;x,y=xy(w8,sg);assert f1(x,y)==one;U=f0(x,y);assert pw(U,2)==rat(2)
 X,Y=xy(w16,sg);M=div(m(res(T.sqrt2(o)),f1(X,Y)),add(rat(2),U));assert pw(M,2)==one and M[2:]==(0,0)
 Mlead=(F(0),F(T.log[M[:2]]));f1A=div(one,m(rat(sg),it));assert f1A[2:]==(0,0)
 Lle=T.div(T.mul(T.mul(T.mul(T.power(T.zeta(8,o),3),T.sqrt2(o)),T.zeta(4,o)),(F(0),F(T.log[f1A[:2]]))),T.mul(T.rational(2),(F(1,8),F(0))))
 assert T.power(Lle,8)==T.rational(F(215,96)) and T.power(Mlead,8)==T.rational(F(119,215))
 return Lle,Mlead
