"""Exact rational certification for the rank-three late full-sign repair."""
from fractions import Fraction as F

from check_earlier_private_star import I, root


def log_integer(a, n=30):
    """log(a) from log((1+x)/(1-x)), with a positive rational tail bound."""
    x = F(a-1, a+1)
    s = 2*sum((x**(2*k+1)/F(2*k+1) for k in range(n)), F(0))
    return I(s, s+2*x**(2*n+1)/((2*n+1)*(1-x*x)))


p=1-F(3,8)*log_integer(3)/log_integer(2)
R=p/(2*(1-p))
q=root(I(2))/(24+root(I(2)))
r0=(4*q-1)/3
ell=(1+r0)/2
eta=R+r0
t=F(73,4000)
M=(1-t)*(1-q)/3
Q=(1-t)*q
D0=M+t*(1-ell)
M0=M+Q*D0/(D0+4*Q)
x2=M*R/M0**2
z2=Q*D0**2*R/((D0+4*Q)**2*M0**2)
y2=4*Q*z2*M/D0**2
u2=1-R/M0
De=(y2+u2)/2
Ke=Q*De/(z2+De)
Ko=M*De/(x2+De)
d=F(1,3)
G=t*ell/(1-d*d)
Gx=t*ell*(1-2*d*d)/(1-d*d)**2
beta=F(7,2)
alpha=(eta-beta*Ko)/(G+Ke)
J=alpha**2*(Gx+Ke)-beta**2*Ko-eta
assert J.l>0
S=alpha**2*(G+Ke)+beta**2*Ko+J
b=2*beta**2*Ko
c=S-b
L=ell-S
V=1-S
T=r0-c
e=(S+c)/2
o=(S-c)/2
assert min(L.l,V.l,e.l,o.l)>0

w=root(3*(V-L)/2)
s=root(L/2)
u1,u2,u3=w-s,2*s,-w-s
assert u1.l>u2.u and u2.l>u3.u
mu=2*L-V
nu=((u1**2+2*u2*u3)/3-3*V/2)/4
assert mu.u<T.l and T.u<nu.l

m=u3/root(I(2))
g=c+root(L)*m
z=S+m**2
D=ell*z-g**2
assert D.l>0
cost=R*(ell+z+2*g)/D
assert cost.l>F(9910,10**4) and cost.u<F(9913,10**4)
assert mu.l>F(-506,1000) and mu.u<F(-505,1000)
assert T.l>F(-350,1000) and T.u<F(-349,1000)
assert nu.l>F(-341,1000) and nu.u<F(-340,1000)

eta_bit=eta+b
gap=R+eta_bit**2-ell
defect=root(R/ell)-root(1-eta_bit**2/ell)
assert gap.l>F(27,1000) and defect.l>F(39,1000)
for name in ("mu","T","nu","cost","gap","defect"):
    print(name, globals()[name])


# Outgoing local/mixed incompatibility for the entire unmodified family.
a=G+Ke
ac=Gx+Ke
H=(root(ell-R)-eta)/2
Gamma=R-root((ell-R)*(1-R))
assert H.l>0
Smin=eta**2/(a+Ko)
base_lo=Smin-2*H-root((ell-Smin)*(1-Smin))
assert base_lo.l>F(-158,1000)
assert Gamma.l>F(202,1000)
assert (base_lo+Gamma).l>0
print("basic family lower and comparison limit:",base_lo,-Gamma)


def slim(i, scale=10**12):
    """Store a rational outward interval with common small decimal denominator."""
    x=i.l*scale
    y=i.u*scale
    return I(F(x.numerator//x.denominator,scale),
             F(-((-y.numerator)//y.denominator),scale))


def mxi(*args):
    return I(max(I.co(x).l for x in args),max(I.co(x).u for x in args))


def absi(x):
    return I(0 if x.l <= 0 <= x.u else min(abs(x.l),abs(x.u)),
             max(abs(x.l),abs(x.u)))


a,ac,Ko,H,Gamma,eta,ell=map(slim,(a,ac,Ko,H,Gamma,eta,ell))
assert 64*Ko.l>ell.u

# Each checked interval eliminates every amplitude in it. No floating values used.
stack=[(F(-8),F(8),0)]
checked=0
deepest=0
while stack:
    lo,hi,depth=stack.pop()
    beta=I(lo,hi)
    B=beta**2*Ko
    alpha=(eta-beta*Ko)/a
    J0=alpha**2*ac-B-eta
    h=mxi(0,B-H,-J0)
    S=alpha**2*a+B+h+absi(J0+h)
    # Algebraically, c is independent of h whenever h >= -J0.
    c=alpha**2*(a+ac)-eta-2*B
    if S.l>ell.u or ((c+Gamma).l>0 and
                      ((c+Gamma)**2).l>max(F(0),((ell-S)*(1-S)).u)):
        checked+=1
        deepest=max(depth,deepest)
        continue
    assert depth<24, (lo,hi,B,h,S,c)
    md=(lo+hi)/2
    stack.extend(((lo,md,depth+1),(md,hi,depth+1)))
print("antisymmetric odd family eliminated:",checked,"intervals; depth",deepest)
