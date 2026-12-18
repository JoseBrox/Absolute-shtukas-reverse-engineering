"""Rational certificates for the repaired graph-borrower family and escape.

This file deliberately imports no checks for the withdrawn complement formulas.
"""
from fractions import Fraction as F
from math import isqrt


class I:
    def __init__(self, l, u=None):
        self.l, self.u = F(l), F(l if u is None else u)
        assert self.l <= self.u

    @staticmethod
    def co(x):
        return x if isinstance(x, I) else I(x)

    def __add__(self, x):
        x=I.co(x)
        return I(self.l+x.l,self.u+x.u)

    __radd__=__add__

    def __neg__(self):
        return I(-self.u,-self.l)

    def __sub__(self,x):
        return self+-I.co(x)

    def __rsub__(self,x):
        return I.co(x)+-self

    def __mul__(self,x):
        x=I.co(x)
        vals=(self.l*x.l,self.l*x.u,self.u*x.l,self.u*x.u)
        return I(min(vals),max(vals))

    __rmul__=__mul__

    def __truediv__(self,x):
        x=I.co(x)
        assert x.l*x.u>0
        return self*I(1/x.u,1/x.l)

    def __rtruediv__(self,x):
        return I.co(x)/self

    def __pow__(self,n):
        assert n==2
        return absolute(self).square_nonnegative()

    def square_nonnegative(self):
        assert self.l>=0
        return I(self.l*self.l,self.u*self.u)

    def __repr__(self):
        return f"[{float(self.l):.10f},{float(self.u):.10f}]"


def absolute(x):
    return I(0 if x.l<=0<=x.u else min(abs(x.l),abs(x.u)),
             max(abs(x.l),abs(x.u)))


def min_i(*args):
    return I(min(I.co(x).l for x in args),min(I.co(x).u for x in args))


def max_i(*args):
    return I(max(I.co(x).l for x in args),max(I.co(x).u for x in args))


def floor(x):
    return x.numerator//x.denominator


def narrow(i, scale=10**12):
    return I(F(floor(i.l*scale),scale),F(-floor(-i.u*scale),scale))


def root(x, scale=10**12):
    assert x.l >= 0
    return I(F(isqrt(floor(x.l*scale*scale)),scale),
             F(isqrt(floor(x.u*scale*scale))+1,scale))


def log_integer(n, terms=30):
    x=F(n-1,n+1)
    s=2*sum((x**(2*k+1)/(2*k+1) for k in range(terms)),F(0))
    return I(s,s+2*x**(2*terms+1)/((2*terms+1)*(1-x*x)))


p=1-F(3,8)*log_integer(3)/log_integer(2)
R=p/(2*(1-p))
q=root(I(2))/(24+root(I(2)))
r0=(4*q-1)/3
ell=(1+r0)/2
eta=r0+R
d=F(1,3)
aa=d*d/(1-ell)
chi=1-aa
N=1+d*d/chi
cap=root(ell-R)
H=(cap-eta)/2
Gamma=R-root((ell-R)*(1-R))
assert Gamma.l>F(2025,10000)


def constants(t, q=q, ell=ell):
    aa=d*d/(1-ell)
    chi=1-aa
    N=1+d*d/chi
    M=(1-t)*(1-q)/3
    Q=(1-t)*q
    D=M+t*(1-ell)
    B0=M+Q*D/(D+4*Q)
    assert B0.l>R.u
    x2=M*R/B0**2
    z2=Q*D**2*R/((D+4*Q)**2*B0**2)
    y2=4*Q*z2*M/D**2
    u2=1-R/B0
    Del=(y2+u2)/2
    e2=Q*z2/(4*(z2+Del)**2)
    o2=M*x2/(4*(x2+Del)**2)
    assert e2.l>o2.u
    Ke=Q*Del/(z2+Del)
    Ko=M*Del/(x2+Del)
    G=t*ell/N
    Gx=t*ell*(1-d*d*aa/chi**2)/N**2
    return (G+Ke,Gx+Ke,Ko,root(e2),root(o2))


def fixed_family(t, margin):
    A,AX,Ko,_,_=constants(t)
    assert A.l>AX.u>0
    Smin=eta**2/(A+Ko)
    base_lo=Smin-2*H-root((ell-Smin)*(1-Smin))
    assert (base_lo+Gamma).l>0
    print("t",t,"basic family lower bound:",base_lo)

    # Slight outward rounding avoids arithmetic with large denominators.
    A,AX,Ko,H0,eta0,ell0=map(narrow,(A,AX,Ko,H,eta,ell))
    assert 64*Ko.l>ell0.u
    stack=[(F(-8),F(8),0)]
    covered=0
    deepest=0
    while stack:
        lo,hi,depth=stack.pop()
        beta=I(lo,hi)
        B=beta**2*Ko
        alpha=(eta0-beta*Ko)/A
        J0=alpha**2*AX-B-eta0
        s=min_i(J0,H0-B)
        h=absolute(s)
        e=max_i(0,J0-s)
        S=alpha**2*A+B+h+e
        c=alpha**2*A-B-h+e
        if S.l>ell0.u or ((c+margin).l>0 and
                         ((c+margin)**2).l>max(F(0),((ell0-S)*(1-S)).u)):
            covered+=1
            deepest=max(depth,deepest)
            continue
        assert depth<24, (lo,hi,B,s,S,c)
        md=(lo+hi)/2
        stack.extend(((lo,md,depth+1),(md,hi,depth+1)))
    print("scalar extra family lower >", -margin,":",covered,"intervals; depth",deepest)


fixed_family(F(73,4000),F(94,1000))
fixed_family(F(7,500),F(167,1000))

# Escaping star at smaller t, with genuinely conserved primitive scalar axes.
q=I(F(87,2000))
r0=(4*q-1)/3
ell=(1+r0)/2
eta=r0+R
cap=root(ell-R)
t=F(1,1000)
A,AX,Ko,le,lo=constants(t,q,ell)
beta=F(1697,500)
h=F(939,20000)
Va=F(327,500)
alpha=(eta-beta*Ko)/A
spare=alpha*le-beta*lo
assert spare.l>F(57,100000)
B=beta**2*Ko
J=alpha**2*AX-B-eta+h
S=alpha**2*A+B+h+J
c=S-2*(B+h)
L=ell-S
V=1-S
T=r0-c
assert J.l>0 and L.l>0 and (V-Va).l>0
w=root(3*(Va-L)/2)
v=root(L/2)
u1,u2,u3=w-v,2*v,-w-v
assert u1.l>u2.u and u2.l>u3.u
mu=2*L-Va
nu=((u1**2+2*u2*u3)/3-3*Va/2)/4
assert mu.u<T.l and T.u<nu.l
m=u3/root(I(2))
tail=(u2-u1)/root(I(6))
assert (m**2+tail**2-Va).l<0<(m**2+tail**2-Va).u
g=c+root(L)*m
D=ell-g**2
cost=R*(ell+1+2*g)/D
assert D.l>0 and cost.u<F(996,1000)
same=eta+2*(B-h)
assert same.l>0 and same.u<cap.l
x=root(R)*(1+g)/D
y=-root(R)*(ell+g)/D
bweight=x*root(L)+y*m
tt=y*tail
assert bweight.l>0 and tt.l>0 and tt.u<(root(I(3))*bweight).l
assert y.u<0
print("escape: spare sign",spare,"; J,mu,T,nu",J,mu,T,nu)
print("escape: local cost",cost,"; same-bit and cap",same,cap)
print("escape: rank-three flag cone weights",bweight,tt)
