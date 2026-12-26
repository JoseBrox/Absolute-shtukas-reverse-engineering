#!/usr/bin/env python3
"""Directed AP28S original left-envelope and native route arithmetic."""
import hashlib,json,sys

from fractions import Fraction as Q
D=10**22
def ceil(a,b): return -((-a)//b)
class I:
    def __init__(self,l,h): assert l<=h; self.l=l; self.h=h
    def __neg__(a): return I(-a.h,-a.l)
    def __add__(a,b):
        b=pt(b); return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b): return a+(-pt(b))
    def __rsub__(a,b): return pt(b)+(-a)
    def __mul__(a,b):
        b=pt(b); L=[x*y for x in (a.l,a.h) for y in (b.l,b.h)]
        return I(min(L)//D,ceil(max(L),D))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=pt(b); assert not b.l<=0<=b.h
        if b.h<0: return (-a)/(-b)
        return a*I(D*D//b.h,ceil(D*D,b.l))
    def __rtruediv__(a,b): return pt(b)/a
def pt(x):
    if isinstance(x,I): return x
    x=Q(x); return I(x.numerator*D//x.denominator,ceil(x.numerator*D,x.denominator))
def hull(a,b): return I(min(a.l,b.l),max(a.h,b.h))
# Machin identity for pi and two consecutive exact alternating partial sums.
def atan(x):
    v=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(32))
    return hull(pt(v),pt(v+x**65/65))
pi=16*atan(Q(1,5))-4*atan(Q(1,239))
C=I(39894228040143267793*100,39894228040143267795*100)
assert (2*pi*pt(Q(C.l,D))*pt(Q(C.l,D))).h < D
assert (2*pi*pt(Q(C.h,D))*pt(Q(C.h,D))).l > D
def gaussian(x,integrate):
    # Monotone tails bounded by consecutive alternating sums (0 <= x <= 1.2).
    x=Q(x,D); assert 0<=x<=Q(6,5)
    z=-x*x/2
    v=Q(0); p=Q(1)
    for j in range(20):
        v+=p*(x/(2*j+1) if integrate else 1);p*=z/(j+1)
    nv=v+p*(x/41 if integrate else 1)
    y=hull(pt(v),pt(nv))*C
    return y+Q(1,2) if integrate else y
def phi(x): return hull(gaussian(x.h,False),gaussian(x.l,False))
def mass(x): return hull(gaussian(x.l,True),gaussian(x.h,True))
def quant_bound(k):
    lo=0; hi=6*D//5
    assert gaussian(lo,True).h < k < gaussian(hi,True).l
    # General rational endpoints may lie between fixed-point ulps. A safely
    # bracketed result to 2e-14 is sufficient; strict comparisons only.
    while hi-lo>2*10**8:
        m=(lo+hi)//2; F=gaussian(m,True)
        if F.h < k:lo=m
        elif F.l > k:hi=m
        else:
            e=10**7
            assert gaussian(m-e,True).h<k<gaussian(m+e,True).l
            return I(m-e,m+e)
    return I(lo,hi)
def quant(x): return hull(quant_bound(x.l),quant_bound(x.h))

def inside(a,lo,hi): return pt(lo).h<a.l and a.h<pt(hi).l
def det(a):
    x,y,z=a
    return x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0])
def solve(a,b):
    v=det(a);return [det([[b[i] if j==k else a[i][j] for j in range(3)] for i in range(3)])/v for k in range(3)]
def rhs(v):
    a,b,c=v
    return [(-2*(a-b))/3,(8*(a-c))/3,(-2*(b-c))/3]
def wder(ap,bp,cp):return [[ap,-bp,pt(0)],[-ap,pt(0),cp],[pt(0),bp,-cp]]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
ctr=[pt(Q(2,3)),pt(Q(3,4)),pt(Q(5,6))]
ac,uc,tc=list(map(quant,ctr)); r=pt(Q(1,192000000));t0=tc-Q(1,96000)
abr=ac+hull(-3*r,3*r); ubr=uc+hull(-3*r,3*r); tbr=t0+hull(-r/128,r/128)
M=list(map(mass,(abr,ubr,tbr))); aa,bb,cc=M
W=[[aa,1-bb,pt(0)],[1-aa,pt(0),cc],[pt(0),bb,1-cc]]
h=solve(W,rhs([x-y for x,y in zip(M,ctr)]));v=[ctr[0]+x for x in h]
assert all(inside(a,Q(665,1000),Q(668,1000)) for a in v)
pv=phi(hull(pt(Q(41,100)),pt(Q(45,100))))
assert mass(pt(Q(41,100))).h<min(x.l for x in v)
assert mass(pt(Q(45,100))).l>max(x.h for x in v)
A=(2*aa-1)/3;U0=(2*bb-1)/3-1;T0=(2*cc-1)/3
P=list(map(phi,(abr,ubr,tbr)))
vf=[(2*x-1)/6 for x in v];vf[1]+=hull(pt(Q(33,100)),pt(Q(53,100)))
def df(xi,da,dt):
    u=-((A*da+(T0+xi)*dt)/(U0+2*xi)); m=[P[0]*da,P[1]*u,P[2]*dt]
    b=solve(W,[x-y for x,y in zip(rhs(m),[dot(row,h) for row in wder(*m)])])
    return dot(vf,[z/pv for z in b])
for j in range(24):
    xi=hull(pt(Q(j,480)),pt(Q(j+1,480)))
    fa=df(xi,1,0);ft=df(xi,0,1)
    assert inside(fa,Q(-1,2),Q(-4,25)); assert inside(ft,Q(-3,5),Q(3,5))

src=json.load(sys.stdin)
assert set(src)==set('wnxvhq')
for k,h in [
    ('h','2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92'),
    ('q','9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe')]:
    assert hashlib.sha256(src[k].encode()).hexdigest()==h
for k,h in [('w','4ec4ba21b29038f0eb9bf2f54962922378587d44'),
            ('n','350950db286462504f5e585bf4d2b2e1741fd4e7'),
            ('x','4f78b9b697587add1dd64d147ed4f3983f0226dd'),
            ('v','27245d4e7cb0d6580210e0f23d8c380a095a98f8')]:
    a=src[k].encode(); assert hashlib.sha1(f'blob {len(a)}'.encode()+b'\0'+a).hexdigest()==h
assert inside((pt(1)/3+pt(Q(23,60))/16)/Q(17,30),Q(0),Q(1))
assert 3*129*Q(2,5)<155 and Q(3,2)*155<240
assert 240*Q(2,5)==96
assert Q(-4,25)+Q(3,5)/16==Q(-49,400)
assert 5*Q(-4,25)+Q(3,5)/64 < Q(-49,400)/8
assert (2*pi).h < pt(Q(63,25)*Q(63,25)).l
assert Q(17,480)*Q(63,25)<Q(9,100)
assert Q(9,100)+Q(4,5)+((Q(6,5)**2+Q(1,2)**2)/5)==Q(307,250)
assert (pi/2).h<pt(1/Q(79,100)**2).l
assert Q(79,100)-Q(1,100)==Q(39,50)
low=(Q(121,40)+Q(5,6)-Q(307,250))/Q(79,10)
high=(Q(31,10)+Q(6,5)+Q(9,100)-Q(39,50))/Q(41,6)
assert low-Q(1,4000)>Q(33,100) and high+Q(1,4000)<Q(53,100)
assert Q(1,10)*Q(1,729)>Q(1,10000)
for r in (2,3,7):
    l1,l3,l4=(1,0),(1,1),(1,r)
    assert tuple(r*x-y for x,y in zip(l3,l4))==((r-1)*l1[0],(r-1)*l1[1])
# Each nominal score inside the added band passes the exact end carrier
# cut and fails the exact full cut. Upgrading any chosen low term admits.
ncontrols=0
for N in (2000,4000,8001,16384):
    for cap in (Q(39,50),Q(1),Q(307,250)):
        good=Q(121,40)+Q(5,6); delta=Q(79,10)
        k=int((good-cap)*N/delta+Q(1,2))
        assert abs(N*(good-cap)-delta*k)<=delta/2
        assert Q(33,100)<=Q(k,N)<=Q(53,100) and k<=N-2
        for ell in (Q(1,4),Q(1,2),Q(3,4)):
            h=Q(1,1000*N)
            gap=Q(49,400)*N*h
            a=cap*N+ell*gap
            assert cap*N<a<cap*N+gap<a+6
            ncontrols+=1
print("6 exact pins: original W/EN/EX/FV, AP28H and final AP28Q")
print("24 directed root boxes: N-scaled signed occupancy derivative and actual pair/full gap")
print("36 exact native rounding and cutoff-straddle algebra controls; full e1 identities")
print("Finite algebra checks only; no native joint count or strict least ratio inferred")
