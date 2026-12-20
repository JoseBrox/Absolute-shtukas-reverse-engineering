
# MPFR directed checks for the high second-score comparison.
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

def ex(a):return uf('exp',a[0],DN),uf('exp',a[1],UP)
x=val('21.72'); c=val('.07')
zp=divP(add(val(5),mulP(rho,add(x,c))),tau)
zm=divP(sub(mulP(rho,x),val(5)),tau)
ks=divP(T(zp),mulP(val(4),T(x)));zeta=divP(T(zm),FQ0(x))
gap=mulP(sub(ONE,ex(neg(mulP(x,c)))),sub(ONE,mulP(TWO,T(divP(c,sqrt2)))))
gap=sub(gap,mulP(val(4),T(x)))
score=divP(mulP(ks,gap),zeta)
haz=divP(mulP(rho,add(val(10),mulP(rho,c))),sub(ONE,rho2))
assert zero<gap[0] and ks[1]<one and val('1.1062')[1]<score[0]
assert haz[1]<val(11)[0] and val(11)[1]<x[0]
assert gap[0]<gap[1]
print('21.72 partial rejection: k, zeta, gamma−4T(L), score floor, derivative cost')
print(show(ks),show(zeta),show(gap),score[0].view(DN),show(haz))
# Also verify the simpler optional complete rejection proof at 37.52.
x=val('37.52');c=val('.001')
zp=divP(add(val(5),mulP(rho,add(x,c))),tau)
zm=divP(sub(mulP(rho,x),val(5)),tau)
ks=divP(T(zp),mulP(val(4),T(x)));zeta=divP(T(zm),FQ0(x))
gam=mulP(sub(ONE,ex(neg(mulP(x,c)))),sub(ONE,mulP(TWO,T(divP(c,sqrt2)))))
assert one<ks[0] and val('.00002')[1]<gam[0] and zeta[1]<val('.000001')[0] and mulP(val(4),T(x))[1]<val('.00000001')[0]
print('37.52 complete rejection: capacity ratio, gap, zeta',show(ks),show(gam),show(zeta))
