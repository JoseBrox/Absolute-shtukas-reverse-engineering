
# Independent MPFR directed checks on two stressed, complete cut rectangles.
# Uses only libmpfr correctly rounded primitives, not the author's numpy series or generated r data.
from ctypes import *
from fractions import Fraction as Q
import math
mp=CDLL('libmpfr.so.6')
class core(Structure):
 _fields_=[('prec',c_long),('sign',c_int),('exp',c_long),('limbs',c_void_p)]
R=POINTER(core); PREC=96; DN=3; UP=2
def fn(n,ty,ret=c_int):
 f=getattr(mp,'mpfr_'+n);f.argtypes=ty;f.restype=ret;return f
init=fn('init2',[R,c_long],None); clear=fn('clear',[R],None)
setstr=fn('set_str',[R,c_char_p,c_int,c_int]); si=fn('set_si',[R,c_long,c_int]); dbl=fn('get_d',[R,c_int],c_double)
calc={n:fn(n,[R,R,R,c_int]) for n in ('add','sub','mul','div')}
un={n:fn(n,[R,R,c_int]) for n in ('sqrt','exp','erfc','log')}
mpcmp=fn('cmp',[R,R]); pi=fn('const_pi',[R,c_int])
class M:
 __slots__=('a',)
 def __init__(self):
  self.a=core();init(byref(self.a),PREC)
 def __del__(self):clear(byref(self.a))
 def __lt__(self,o):return mpcmp(byref(self.a),byref(o.a))<0
 def __le__(self,o):return mpcmp(byref(self.a),byref(o.a))<=0
 def view(self,k=0):return dbl(byref(self.a),k)
def mk(q):
 a=M();j=int(q)
 if -(1<<62)<j<(1<<62):si(byref(a.a),j,0)
 else:
  assert abs(j).bit_length()<=PREC
  assert setstr(byref(a.a),str(j).encode(),10,0)==0
 return a
def op(n,a,b,k):
 c=M();calc[n](byref(c.a),byref(a.a),byref(b.a),k)
 return c
def uf(n,a,k):
 c=M();un[n](byref(c.a),byref(a.a),k)
 return c
zero=mk(0);one=mk(1);two=mk(2);five=mk(5);six=mk(6)
def val(q):
 q=Q(q);n=mk(q.numerator);m=mk(q.denominator)
 return op('div',n,m,DN),op('div',n,m,UP)
def add(a,b):return op('add',a[0],b[0],DN),op('add',a[1],b[1],UP)
def sub(a,b):return op('sub',a[0],b[1],DN),op('sub',a[1],b[0],UP)
def mulP(a,b):
 assert zero<=a[0] and zero<=b[0]
 return op('mul',a[0],b[0],DN),op('mul',a[1],b[1],UP)
def divP(a,b):
 assert zero<=a[0] and zero<b[0]
 return op('div',a[0],b[1],DN),op('div',a[1],b[0],UP)
def sqrt(a):return uf('sqrt',a[0],DN),uf('sqrt',a[1],UP)
def log(a):return uf('log',a[0],DN),uf('log',a[1],UP)
def neg(a):return sub((zero,zero),a)
def show(i):return (i[0].view(DN),i[1].view(UP))
PI=(M(),M());pi(byref(PI[0].a),DN);pi(byref(PI[1].a),UP)
ONE=(one,one);TWO=(two,two);sqrt2=sqrt(TWO)
C=divP(ONE,sqrt(mulP(TWO,PI)))
rho2=sub(ONE,mulP(val(Q(3,8)),divP(log(val(3)),log(TWO))));rho=sqrt(rho2);tau=sqrt(sub(ONE,rho2))
def T(a):
 assert zero<=a[0]
 d=divP(a,sqrt2)
 return op('div',uf('erfc',d[1],DN),two,DN),op('div',uf('erfc',d[0],UP),two,UP)
def phiP(z):
 x=neg(divP(mulP(z,z),TWO))
 return mulP(C,(uf('exp',x[0],DN),uf('exp',x[1],UP)))
def FQ0(y):
 return sub(ONE,mulP(TWO,T(y)))
def FQ(y):
 a=FQ0(y)
 return mulP(a,a)
def hp(x): # exact pair of normalized positive z
 return phiP(x)

from decimal import Decimal
def Exp(a): return (uf('exp',a[0],DN),uf('exp',a[1],UP))
def H(u,y):
 u,y=val(u),val(y)
 tay=add(mulP(mulP(rho,u),y),mulP(val('.5'),mulP(rho2,mulP(y,y))))
 return divP(Exp(neg(divP(tay,sub(ONE,rho2)))),mulP(val('1.114'),mulP(TWO,T(y))))
def Nfloor(u,d,clip,w):
 u,d,w,clip=val(u),val(d),val(w),val(clip)
 z=divP(add(mulP(val('.638'),d),u),val('.770'))
 valE=sub(mulP(d,d),mulP(z,z))
 E=divP(valE,val(2)) if zero<=valE[0] else neg(divP(neg(valE),val(2)))
 return divP(mulP(mulP(mulP(clip,w),d),Exp(E)),val('3.088'))
for u,y,z in [('.55',3,2),('.55',4,4),('.05',3,Q(118,25)),('.05',4,12)]:
 a=H(u,y); assert mk(int(z))<=a[0] and val(z)[1]<a[0]; print('Gaussian-branch ratio lower',u,y,a[0].view(DN))
for u,d,c,w,z in [('.55',5,'.25','.05','.03'),('.05',5,'.75','.05','1')]:
 a=Nfloor(u,d,c,w);assert val(z)[1]<a[0]; print('Favorable H/Q Y-tail floor ratio',u,d,a[0].view(DN))

# Exact rational reductions for the negative-middle large-D strip.
from fractions import Fraction as F
rl=F(636,1000);ru=F(638,1000);tl=F(770,1000);tu=F(772,1000)
k=(rl+F(1,7))/tu-1; c=(F(1,20)+F(3,28))/tu
assert k>0 and c<F('.204') and c*c/(4*k)<F('1.167')
def a(p): return 7*p+F('.35')
def z0(p,d):return (p+rl*d)/tu
def z1(p,d):return (p+F('.05')+ru*d)/tl
def E(p,d):return (d*d-a(p)**2-z1(p,d)**2+z0(p,d)**2)/2
p0=F(39,70)
assert a(p0)+F('.75')==5 and a(F('.5'))==F('3.85')
b1=ru/tl;b0=rl/tu
dEd=(1-b1*b1+b0*b0)*5+min(F('.5')*(b0/tu-b1/tl),5*(b0/tu-b1/tl))-b1*F('.05')/tl
assert 1-b1*b1+b0*b0>0 and dEd>0
q0=(1+7*rl)/tu;q1=(1+7*ru)/tl
assert q1>q0>0
assert F('5.25')-q1*z1(5,a(5)+F('.75'))+q0*z0(5,a(5)+F('.75'))>0
assert E(p0,5)>3
assert z0(F('.5'),a(F('.5'))+F('.75'))-a(F('.5'))>F('.58') and q0>7
C=(1-ru*ru/(tl*tl))/2; B=ru/(tl*tl)
assert 7*C>B
base=mulP(val(F('3.85')/(2*F('1.114'))),sqrt(mulP(TWO,PI)))
assert mk(4)<base[0]
es=Exp(val('1.167'))
assert es[1]<val('3.22')[0]
assert (F('1.04')/(1-F('.204')/5))*F('3.22')<4*F('.999')**2
E3=Exp(val(3))[0]
assert mk(20)<E3
r=mulP(val(F('.0125')/F('.772')*F('.999')**2*z0(F('.5'),5)),(E3,E3))
assert val('1.5')[1]<r[0]
assert F('1.5')*F('.94')>1
rA=mulP(val(4*F('.999')**2),Exp(val(F('.58')*F('3.85')+F('.58')**2/2)))
assert mk(40)<rA[0]
assert F('.999')*20>19 and 1-F(1,19)>F('.94')
print('negative-middle large D exact reductions',E(p0,5),r[0].view(DN),rA[0].view(DN))

# CP409's lower-the-start-of-the-band audit for the 19 compact exceptions.
four=val(4)
norm=Nfloor('.55',4,'.25','.05')
sigma=sub(ONE,FQ(four));q=FQ0(four)
eta=divP(T(divP(mulP(val('.636'),four),val('.772'))),q)
margin=sub(mulP(val('.014'),sub(val('.045'),val('.00014'))),val('.0006'))
assert val('.014')[1]<norm[0] and sigma[1]<val('.00014')[0] and eta[1]<val('.0006')[0] and zero<margin[0]
print('compact residual analytic bridge at d=4',norm[0].view(DN),sigma[1].view(UP),eta[1].view(UP),margin[0].view(DN))
