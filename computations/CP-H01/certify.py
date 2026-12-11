#!/usr/bin/env python3
"""CP-H01: stdlib-only exact rational interval certificate (Python >=3.10)."""
from fractions import Fraction as F
from math import isqrt, gcd
D=10**36

def floor(x): return x.numerator//x.denominator
class I:
    def __init__(self,a,b=None):
        a=F(a); b=a if b is None else F(b)
        assert a<=b
        self.a=F(floor(a*D),D); self.b=F(-floor(-b*D),D)
    def __add__(x,y):
        y=iv(y);return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return I(-x.b,-x.a)
    def __sub__(x,y):return x+-iv(y)
    def __rsub__(x,y):return iv(y)+-x
    def __mul__(x,y):
        y=iv(y); z=[a*b for a in (x.a,x.b) for b in (y.a,y.b)];return I(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=iv(y);assert y.a*y.b>0;return x*I(1/y.b,1/y.a)
    def __rtruediv__(x,y):return iv(y)/x
    def __pow__(x,n):
        assert n>=0; r=I(1)
        for _ in range(n):r=r*x
        return r
    def sqrt(x):
        assert x.a>=0
        return I(F(isqrt(floor(x.a*D*D)),D),F(isqrt(floor(x.b*D*D))+1,D))
    def abs(x):
        return I(0,max(-x.a,x.b)) if x.a<=0<=x.b else (-x if x.b<0 else x)
    def sign(x):return 1 if x.a>0 else -1 if x.b<0 else 0
    def log(x):
        assert x.a>0; a=logpoint(x.a);b=logpoint(x.b);return I(a.a,b.b)
    def report(x,k=12):
        p=10**k;lo=floor(x.a*p);hi=-floor(-x.b*p)
        def fmt(n):return ('-' if n<0 else '')+str(abs(n)//p)+'.'+str(abs(n)%p).zfill(k)
        return '['+fmt(lo)+', '+fmt(hi)+']'
def iv(x):return x if isinstance(x,I) else I(x)

def atanh_log(z):
    assert 0<=z<=F(1,3)
    s=2*sum((z**(2*k+1)/ (2*k+1) for k in range(80)),F(0))
    t=2*z**161/(161*(1-z*z))
    return I(s,s+t)
LN2=atanh_log(F(1,3))
def logpoint(x):
    n=0
    while x<1:x*=2;n-=1
    while x>2:x/=2;n+=1
    return atanh_log((x-1)/(x+1))+n*LN2

def atan(z):
    s=sum(((-1)**k*z**(2*k+1)/(2*k+1) for k in range(60)),F(0))
    return I(s,s+z**121/121)
PI=16*atan(F(1,5))-4*atan(F(1,239))

def eisen(q,k):
    q=iv(q);rho=max(abs(q.a),abs(q.b));assert rho<F(1,1000)
    d=k-1; M=18
    S=I(0)
    for n in range(1,M+1):
        z=q**n; S+=n**d*z/(1-z)
    t=(M+1)**d*rho**(M+1)/((1-rho)*(1-2**d*rho))
    return 1+{2:-24,4:240,6:-504}[k]*(S+I(-t,t))

def check(a,p,depth,bracket):
    a1,a2,a3,a4,a6=a
    b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6
    b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4-216*b6
    disc=-b2*b2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    assert abs(disc)==p**depth and gcd(c4,p)==1
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert c4**3-c6*c6==1728*disc
    nodes=[(x,y) for x in range(p) for y in range(p)
        if (y*y+a1*x*y+a3*y-x**3-a2*x*x-a4*x-a6)%p==0
        and (a1*y-3*x*x-2*a2*x-a4)%p==0 and (2*y+a1*x+a3)%p==0]
    assert len(nodes)==1
    x,y=nodes[0];r=-x%p
    tang=[z for z in range(p) if (z*z+a1*z-3*x-a2)%p==0]
    assert (12*r-b2)*c4%p==c6%p
    J=F(c4**3,disc)
    lo,hi=map(F,bracket)
    def f(q):return (J-1728)*eisen(q,4)**3-J*eisen(q,6)**2
    assert f(lo).sign()*f(hi).sign()==-1
    q=I(lo,hi);e2,e4,e6=(eisen(q,k) for k in (2,4,6));assert e4.sign()==1 and e6.sign()!=0
    ytau=-q.abs().log()/(2*PI)
    om2=4*PI**2*(e4/c4).sqrt();A=om2*ytau;u=A.sqrt();vB=PI/u
    alpha=-(1 if c6>0 else -1)*e6.sign()*PI**2/(3*om2)*(e2-3/(PI*ytau))-F(b2,12)
    # certify a unique closest integer, rather than relying on floats
    js=[j for j in range(-10,11) if (alpha+r+p*j).abs().b < F(p,2)]
    assert len(js)==1
    m=r+p*js[0];dist=(alpha+m).abs();assert dist.a>0
    S=A/PI*dist
    print('a=',a,'b2,c4,c6,Delta=',(b2,c4,c6,disc),'I_n=',depth,'p=',p,'node=',nodes,'tangent slopes=',tang,'r=',r,'m=',m)
    for name,val in [('q',q),('Im tau',ytau),('A',A),('u',u),('v_B',vB),('alpha',alpha),('distance',dist),('exp(s)',S),('s',S.log())]:
        print(name,val.report())

if __name__=='__main__':
    check((0,-1,1,-10,-20),11,5,('-0.000730463694878565107','-0.000730463694878565105'))
    check((0,0,1,-1,0),37,1,('0.000465420392294374040','0.000465420392294374043'))
