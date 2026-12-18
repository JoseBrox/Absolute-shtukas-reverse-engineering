"""Rational interval verification for the earlier-private three-edge star."""
from fractions import Fraction as F

class I:
    def __init__(self,a,b=None):
        self.l=F(a);self.u=F(a if b is None else b)
        assert self.l<=self.u
    @staticmethod
    def co(x):return x if isinstance(x,I) else I(x)
    def __add__(self,o):
        o=I.co(o);return I(self.l+o.l,self.u+o.u)
    __radd__=__add__
    def __neg__(self):return I(-self.u,-self.l)
    def __sub__(self,o):return self+(-I.co(o))
    def __rsub__(self,o):return I.co(o)+(-self)
    def __mul__(self,o):
        o=I.co(o);v=[x*y for x in [self.l,self.u] for y in [o.l,o.u]]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=I.co(o);assert o.l*o.u>0;return self*I(1/o.u,1/o.l)
    def __rtruediv__(self,o):return I.co(o)/self
    def __pow__(self,n):
        if n==0:return I(1)
        assert n>0 and isinstance(n,int)
        if n%2==0:
            return I(0 if self.l<=0<=self.u else min(abs(self.l),abs(self.u))**n,max(abs(self.l),abs(self.u))**n)
        return I(self.l**n,self.u**n)
    def __repr__(self):return f"[{float(self.l):.10f},{float(self.u):.10f}]"
R=I(F(331,970),F(43,126))
assert 3**306 < 2**485 and 3**53 > 2**84
assert F(14142,10000)**2 <2 <F(14143,10000)**2
q=I(F(14142,254142),F(14143,254143))
r=(4*q-1)/3; ell=(1+r)/2; lmb=1-ell; t=F(73,4000); eta=R+r
M=(1-t)*(1-q)/3;Q=(1-t)*q;D=M+t*lmb;B=M+Q*D/(D+4*Q)
assert B.l>R.u
x2=M*R/B**2; z2=Q*D**2*R/((D+4*Q)**2*B**2); y2=4*Q*z2*M/D**2; u2=1-R/B
Del=(y2+u2)/2
e2=Q*z2/(4*(z2+Del)**2); o2=M*x2/(4*(x2+Del)**2)
assert e2.l>o2.u>0
Pe=Q*Del/(z2+Del);Po=M*Del/(x2+Del)
d=F(1,3)
G=t*ell/(1-d*d); GX=t*ell*(1-2*d*d)/(1-d*d)**2
K=G+Pe+Po; gam2=eta**2/K**2; S=gam2*K
j=gam2*(GX+Pe-Po)-eta;b=2*gam2*Po
pad=ell-S-j; op=1-ell-b
sp=gam2*(Pe+Po)
assert all(x.l>0 for x in (u2,j,b,pad,op))
assert sp.l>(ell-R).u
assert (R+(eta+b)**2).l > ell.u
assert (b/2+(1-ell)/4).u < R.l
assert (ell-b).l > 0
assert (R/ell).l > F(95,100)**2 and R.l>F(1,10)
# Quantitative borrowed-split lower bound:
# require sqrt(sp * v) + sqrt((ell-sp)*(1-v)) >= sqrt(R).
# The left side increases for v < sp/ell; check v=1/5 by rational squaring.
v=F(1,5);A=sp*v;H=(ell-sp)*(1-v);gap=R.l-A.u-H.u
assert v < (sp/ell).l and gap>0 and gap**2>4*A.u*H.u
for name in ['B','e2','o2','Pe','Po','K','S','j','b','pad','op','sp','R','ell']:
    print(name, globals()[name])
print("all exact interval inequalities passed; required borrowed split variance > 1/5")


def root(x):
    from math import isqrt
    scale=10**10
    L=isqrt((x.l*scale*scale).numerator//(x.l*scale*scale).denominator)
    H=isqrt((x.u*scale*scale).numerator//(x.u*scale*scale).denominator)+1
    return I(F(L,scale),F(H,scale))

beta=F(7,2); alpha=(eta-beta*Po)/(G+Pe)
S0=alpha**2*(G+Pe)+beta**2*Po
J0=alpha**2*(GX+Pe)-beta**2*Po-eta
jnew=I(0 if J0.l<=0<=J0.u else min(abs(J0.l),abs(J0.u)),max(abs(J0.l),abs(J0.u)))
bp=2*beta**2*Po; Snew=S0+jnew; crossnew=Snew-bp
assert (ell-Snew).l>0 and (1-ell-bp).l>0
low=(crossnew-root((ell-Snew)*(1-Snew)))/root(ell)
need=-R/root(ell)+root((1-R/ell)*(1-R))
assert low.u < need.l
print("reweighted surviving necessary test:",low,need)
