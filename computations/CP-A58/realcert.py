# Outward-rounded exact dyadic interval arithmetic for real marked basis and Weil pairing.
from math import isqrt
from fractions import Fraction
D=1<<144
class I:
 def __init__(self,x=0,hi=None):
  if isinstance(x,I):self.lo=x.lo;self.hi=x.hi;return
  if hi is not None:self.lo=int(x);self.hi=int(hi);assert self.lo<=self.hi;return
  f=Fraction(x)*D;self.lo=f.numerator//f.denominator;self.hi=-((-f.numerator)//f.denominator)
 def __add__(a,b):b=I(b);return I(a.lo+b.lo,a.hi+b.hi)
 __radd__=__add__
 def __neg__(a):return I(-a.hi,-a.lo)
 def __sub__(a,b):return a+-I(b)
 def __rsub__(a,b):return I(b)+-a
 def __mul__(a,b):
  b=I(b);r=[x*y for x in (a.lo,a.hi) for y in (b.lo,b.hi)];return I(min(r)//D,-((-max(r))//D))
 __rmul__=__mul__
 def inv(a):assert a.lo*a.hi>0;return I(D*D//a.hi,-((-D*D)//a.lo))
 def __truediv__(a,b):return a*I(b).inv()
 def sqrt(a):assert a.lo>=0;l=isqrt(a.lo*D);u=isqrt(a.hi*D);return I(l,u+int(u*u<a.hi*D))
 def sign(a):assert a.lo>0 or a.hi<0;return 1 if a.lo>0 else -1
 def includes0(a):return a.lo<=0<=a.hi
 def overlaps(a,b):return max(a.lo,b.lo)<=min(a.hi,b.hi)
 def __repr__(a):return f'[{a.lo/D:.12g},{a.hi/D:.12g}]'
class C:
 def __init__(self,x=0,y=0):
  if isinstance(x,C):self.x=x.x;self.y=x.y;return
  self.x=I(x);self.y=I(y)
 def __add__(a,b):b=C(b);return C(a.x+b.x,a.y+b.y)
 __radd__=__add__
 def __neg__(a):return C(-a.x,-a.y)
 def __sub__(a,b):return a+-C(b)
 def __rsub__(a,b):return C(b)+-a
 def __mul__(a,b):b=C(b);return C(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x)
 __rmul__=__mul__
 def inv(a):n=a.x*a.x+a.y*a.y;return C(a.x/n,-a.y/n)
 def __truediv__(a,b):return a*C(b).inv()
 def __pow__(a,n):
  if n<0:return a.inv()**(-n)
  r=C(1)
  while n:
   if n&1:r=r*a
   a=a*a;n//=2
  return r
 def overlaps(a,b):b=C(b);return a.x.overlaps(b.x) and a.y.overlaps(b.y)
 def __repr__(a):return f'{a.x}+i{a.y}'
lam=I(Fraction(96,215));mu=1-lam;i=C(0,1);s2=I(2).sqrt();z=C(s2/2,s2/2)
r=-lam.sqrt();s=mu.sqrt();A4=(C(r),C(0,r*(1-r)));B4=(C(1+s),C(s*(1+s)))
# For chosen sign triples, product is exactly -y: its square is y^2, sign test decides.
def half(P,ss,typ):
 x,y=P;assert x.y.includes0();roots=[]
 for e,sg in zip([I(0),I(1),lam],ss):
  d=x.x-e
  roots.append(C(0,sg*(-d).sqrt()) if typ=='A' else C(sg*d.sqrt()))
 a,b,c=roots;pr=a*b*c
 assert pr.overlaps(-y) and not pr.overlaps(y)
 q=a*b+a*c+b*c;X=x+q;Y=-y-(a+b+c)*q
 assert X.x.sign()==(-1 if typ=='A' else 1);assert typ=='A' or (X.x-1).sign()==1
 assert X.y.includes0();assert (Y.x if typ=='A' else Y.y).includes0()
 # Real/imaginary purity follows algebraically from the sign choice.
 return C(X.x),C(0,Y.y) if typ=='A' else C(Y.x)
A8=half(A4,(-1,1,1),'A');A16=half(A8,(1,1,1),'A')
Bopts=[((1,-1,1),(1,1,1)),((-1,-1,-1),(1,-1,1))]
# Pairing formula from divisor definition, with translated Q by S.
def add(P,Q):
 x,y=P;u,v=Q;t=(v-y)/(u-x);X=t*t+C(1+lam)-x-u;return X,t*(x-X)-y
def dbl(P):
 x,y=P;t=(3*x*x-2*C(1+lam)*x+C(lam))/(2*y);X=t*t+C(1+lam)-2*x;return X,t*(x-X)-y
def mill(P,P4,R):
 Q=P;f=C(1)
 for j in range(3):
  x,y=Q;X,Y=R
  if j==2:val=X-x # Q is nonidentity order 2, its tangent is vertical
  else:
   t=(3*x*x-2*C(1+lam)*x+C(lam))/(2*y);Q2=P4 if j==0 else dbl(Q);val=(Y-y-t*(X-x))/(X-Q2[0]);Q=Q2
  f=f*f*val
 return f
# P4 argument actually denotes 2P (order 4), known exact.
S=(C(2),C((I(2)*(2-lam)).sqrt()));Sn=(S[0],-S[1])
for j,(b8s,b16s) in enumerate(Bopts):
 B8=half(B4,b8s,'B');B16=half(B8,b16s,'B')
 val=mill(A8,A4,add(B8,S))*mill(B8,B4,Sn)/(mill(A8,A4,S)*mill(B8,B4,add(A8,Sn)))
 poss=[k for k in range(8) if val.overlaps(z**k)];assert len(poss)==1
 print('B branch',j,'Weil pairing exponent',poss[0],val)
 if poss[0]!=1:continue
 f0=lambda P:(P[0]**2-C(lam))/(2*P[1]);f1=lambda P:((P[0]-1)**2-C(mu))/(2*P[1]);fl=lambda P:((P[0]-C(lam))**2-C(lam*(lam-1)))/(2*P[1])
 ax=lambda P:(-P[0]+C(r))**2/(-P[0]);a1=1+r*r-6*r;b1=-4*r*(1-r)**2 if False else -4*r*(1-r)*(1-r);u=-i*f0(A8)
 v=(ax(A16)+C(a1)+C(b1)/ax(A16)-(1+u)**4)/(2*(1+u)**2);L=z**3*C(s2)*i*f1(A8)/v
 bx=lambda P:(P[0]-1-C(s))**2/(P[0]-1);a1=1+s*s+6*s;b1=4*s*(1+s)*(1+s);w=f1(B8)
 V=(bx(B16)+C(a1)+C(b1)/bx(B16)-(1+w)**4)/(2*(1+w)**2);M=V/(C(s2)*f0(B8))
 # L is known eighth root of lambda^-1, M known eighth root of mu. Signs identify phases.
 assert L.x.sign()==-L.y.sign();offL=3 if L.x.sign()<0 else 7
 offM=0 if M.x.sign()>0 else 4
 print('actual real marked basis branch',j,'offsets',offL,offM,'real obstruction',1^(offL//4)^(offM//4),'L',L,'M',M)
