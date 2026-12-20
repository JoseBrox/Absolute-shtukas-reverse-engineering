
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
# Low-margin box [4.95,5]x[4.975,5] independently via high tail probability floor.
Q5=val(5);Q6=val(6);a=val('4.95');b=FQ(val('4.975'))
R=mulP(mulP(val('.35'),T(divP(sub(Q5,mulP(Q5,rho)),tau))),sub(FQ(Q6),FQ(Q5)))
def ratio(t,yl,yr):
 return divP(T(divP(sub(t,mulP(rho,yr)),tau)),FQ0(yl))
E1=ratio(a,val('.001'),val('.1'));E2=ratio(a,val('.1'),Q5)
assert E1[1]<b[0] and E2[1]<b[0]
L=mulP(mulP(TWO,T(divP(sub(a,mulP(rho,val('.001'))),tau))),FQ0(val('.001')))
assert L[1]<R[0]
print('Weakest reported rectangle: independent analytic MPFR R floor / L ceiling',R[0].view(DN),L[1].view(UP),flush=True)
# Tightest structural zero box [-.4,-.35]x[4.4,4.425].
# Compute one-sided whole cell upper h by same exact native density, but entirely MPFR.
# q_Q increases, rho*y-u positive, density increases in u and decreases in y.
aLo=val('1.113018035411834716796875')
term1=mulP(val('3.2'),C)
pre=[]
for i in range(-500,-35):
 ul,ur=val(Q(i,100)),val(Q(i+1,100))
 pL,pR=neg(ul),neg(ur)
 g1=mulP(aLo,divP(phiP(divP(pL,tau)),tau))[0]
 # B(u)=T(rho*u/tau)=1-T(rho*|u|/tau): minimum on the u-bin at upper endpoint.
 g2=mulP(val('3.2'),mulP(sub(ONE,T(divP(mulP(rho,pR),tau))),phiP(pL)))[0]
 pre.append((pR,min(g1,g2)))
tailF=sub(ONE,FQ(val('4.425')))[0]
hmax=zero;N=0;worst=None
for i in range(352,480):
 yl,yr=val(Q(i,80)),val(Q(i+1,80))
 μ=mulP(rho,yl);qLo=FQ0(yl)[0]
 rLo=mulP(val('.999996'),mulP(TWO,T(yr)))[0]
 acc=zero
 for pR,g0 in pre:
  w=divP(add(μ,pR),tau)
  nHi=divP(phiP(w),tau)[1]
  excess=op('sub',nHi,op('mul',rLo,g0,DN),UP)
  if zero<excess:acc=op('add',acc,excess,UP)
 acc=op('div',acc,mk(100),UP)
 # Native Q_low=alpha*n_y and alpha=1 on y>=4.4.
 low=T(divP(add(Q5,μ),tau))[1]
 h=op('div',op('add',acc,low,UP),qLo,UP)
 if hmax<h:hmax=h;worst=Q(i,80)
 assert h<tailF,('uncertified structural zero',i,h.view(UP),tailF.view(DN))
 N+=1
# Outside-profile y>6 native h monotonic cap.
h6=divP(T(divP(add(mulP(rho,Q6),val('.35')),tau)),FQ0(Q6))
assert h6[1]<tailF
print('Tightest structural-zero rectangle independent MPFR; y bins, worst, h_upper, s_lower, gap',N,str(worst),hmax.view(UP),tailF.view(DN),op('sub',tailF,hmax,DN).view(DN),flush=True)

# Independent true outer multiplier cap. For y>=4,u>=0,
# ∂_y log (n_y(u)/(2T(y))) = rho*u/tau^2 - rho^2*y/tau^2 + phi(y)/T(y)>0.
# It suffices to integrate the normalized cap from u=0 to u=5 at y=4.
def absI(a):
 if zero<=a[0]:return a
 if a[1]<=zero:return neg(a)
 return zero,max(neg(a)[1],a[1])
mu4=mulP(rho,val(4)); qm4=mulP(TWO,T(val(4))); acc=zero
for j in range(5000):
 ul,ur=val(Q(j,1000)),val(Q(j+1,1000))
 nx=[divP(divP(phiP(divP(absI(sub(v,mu4)),tau)),tau),qm4)[0] for v in (ul,ur)]
 g1=mulP(aLo,divP(phiP(divP(ur,tau)),tau))[0]
 g2=mulP(val('3.2'),mulP(T(divP(mulP(rho,ur),tau)),phiP(ur)))[0]
 cap3=op('mul',mk(3),min(g1,g2),DN)
 acc=op('add',acc,min(nx[0],nx[1],cap3),DN)
iv=op('div',acc,mk(1000),DN)
assert one<iv
assert rho2[1]<sub(ONE,rho2)[0]
print('Outer y>=4 native cap3: independent MPFR normalized capacity floor at y=4',iv.view(DN),flush=True)
