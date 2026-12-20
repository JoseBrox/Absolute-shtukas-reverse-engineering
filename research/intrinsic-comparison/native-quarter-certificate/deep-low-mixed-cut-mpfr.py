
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

three=mulP(val(Q(4,3)),T(val(Q(28,5))))
four_low=mulP(val(Q(4,3)),T(val(6)))
q4=T(val(4)); four_d=mulP(TWO,mulP(q4,q4)); four=add(four_low,four_d)
lim=val('.0000000165')
assert three[1]<lim[0] and four[1]<lim[0]
print('three penalty',three[1].view(UP),'four U penalty',four_low[1].view(UP),'four D penalty',four_d[1].view(UP),'four sum',four[1].view(UP))

q5=T(val(5));q9=T(val(9)); e5=mulP(TWO,mulP(q5,q5)); e9=mulP(TWO,mulP(q9,q9))
e4=mulP(TWO,mulP(q4,q4))
S5=sub(ONE,FQ(val(5)))
bridge=mulP(S5,val('.00002804'))
structural=mulP(FQ(val('.01')),T(divP(add(val(5),mulP(val(5),val('.638'))),val('.770'))))
assert e4[1]<val('.0000000167')[0] and e5[1]<bridge[0] and e9[1]<structural[0]
print('all mixed s reserve bounds: e4, e5, bridge, e9, structural',e4[1].view(UP),e5[1].view(UP),bridge[0].view(DN),e9[1].view(UP),structural[0].view(DN))

def lowh(d):return T(divP(add(val(5),mulP(val(d),val('.638'))),val('.770')))
rlo=[mulP(FQ(val(x)),lowh(y)) for x,y in [('.01','.5'),('.5','1.5'),('1.5','2.2'),('2.2','2.2')]]
for x,t in zip([.01,.5,1.5,2.2],rlo):print(x,t[0].view(DN))
ev=T(val('5.8')); ecost=mulP(TWO,mulP(ev,ev))
assert all(ecost[1]<v[0] for v in rlo)
print('uniform structural e=−5.8 cost',ecost[1].view(UP))

endL=mulP(FQ(val('.01')),lowh('.01'))
endR=mulP(FQ(val('2.2')),lowh('2.2'))
t575=T(val('5.75')); a575=mulP(TWO,mulP(t575,t575))
assert a575[1]<endL[0] and a575[1]<endR[0]
print('log-concave endpoint guards at .01,2.2, e=-5.75',
      endL[0].view(DN),endR[0].view(DN),a575[1].view(UP))
