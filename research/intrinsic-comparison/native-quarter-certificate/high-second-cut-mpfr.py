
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

# Companion strong t>=-.5 band: CP409's original L>=9 to L>=7.5.
L=val('7.5')
pbound=mulP(val(4),T(L))
def ph_upper(y):return phiP(divP(y,val('.770')))
def gam0(c):
 return mulP(sub(ONE,ex(neg(mulP(L,c)))),sub(ONE,mulP(TWO,T(divP(c,sqrt2)))))
def pdivE(a,b):
 return divP(a,b) if zero<=a[0] else neg(divP(neg(a),b))
def TP(a):return T(a) if zero<=a[0] else sub(ONE,T(neg(a)))
def ze(cut):
 return divP(TP(pdivE(sub(mulP(rho,L),val(cut)),tau)),FQ0(L))
lowd=val('1.2')
H1=T(divP(add(val(5),mulP(val('2.2'),val('.638'))),val('.770')))
jlow=add(val('.55'),mulP(val('.638'),add(L,lowd)))
H3=mulP(val(Q(125,7720)),ph_upper(jlow))
H=(min(H1[0],H3[0]),min(H1[1],H3[1]))
ks=divP(H,pbound); zt=ze('2.05'); gg=sub(gam0(lowd),pbound)
sc=divP(mulP(ks,gg),zt)
assert val('1.059')[1]<sc[0] and ks[1]<one
beta=divP(val('.638'),val('.770'))
dr=sub(mulP(sub(ONE,mulP(beta,beta)),L),mulP(beta,divP(add(mulP(val('.638'),lowd),val('.55')),val('.770'))))
assert zero<dr[0]
print('7.5 low t, normalized bound',sc[0].view(DN),show(H),show(gg),show(zt))
hd=val('1.5'); gam=gam0(hd); zt=ze(5); gg=sub(gam,pbound)
assert zt[1]<gg[0]
z=mulP(val('.823'),val(2))
halob=add(z,divP(z,add(mulP(z,z),TWO)))
Rmin=divP(mulP(sqrt(mulP(TWO,PI)),halob),val('2.4704'))
assert val('2.023')[1]<Rmin[0]
assert val('.01')[1]<sub(ONE,divP(TWO,Rmin))[0]
gn=divP(sub(mulP(mulP(val('.636'),val(2)),val(3)),mulP(val('4.5'),mulP(val('.638'),val('.638')))),val('.595984'))
assert val(3)[1]<gn[0] and val(20)[1]<mulP(Rmin,ex(gn))[0]
H1=mulP(val('31.25'),T(divP(add(val(5),mulP(val('.001'),val('.638'))),val('.770'))))
H2=mulP(val(Q(5,7720)),ph_upper(val('2.05')))
jhigh=sub(mulP(val('.638'),add(L,hd)),val(2))
assert val('.142')[1]<jhigh[0]
H3=mulP(val(Q(75,1544)),ph_upper(jhigh))
assert pbound[1]<min(H1[0],H2[0],H3[0])
assert zero<sub(val(2),mulP(val('.638'),hd))[0]
print('7.5 high t, g-cap vs head mass',show(zt),show(gg),'floors',show(H1),show(H2),show(H3))
