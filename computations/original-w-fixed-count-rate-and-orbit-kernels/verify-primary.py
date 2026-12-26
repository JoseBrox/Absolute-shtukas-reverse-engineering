#!/usr/bin/env python3
"""Exact AP28AA limiting-cutoff and fixed-factor length-rate audit."""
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

import itertools,math
src=json.load(sys.stdin)
pins={
 'w':'23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1',
 'n':'55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c',
 'x':'b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915',
 'g':'bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731',
 'q':'9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe',
 'v':'c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5',
 'y':'92534c8ed873a9f66e4724d1ea73197853206b656e30d298c364360c9cb476c9'
}
assert set(src)==set(pins)
assert all(hashlib.sha256(src[k].encode()).hexdigest()==v for k,v in pins.items())

# The actual held balance has a root for every xi in [0,1/20].
assert Q(1,3)-1+2*Q(1,20)==-Q(17,30)
assert Q(21,24)+Q(23,60*128)<3*Q(17,30)
assert (6+Q(1,128))*Q(30,17)<11
assert (2*pi).h<pt(Q(21,8)**2).l
assert Q(8,7)*Q(21,8)==3
assert 3*129*Q(2,5)*11<1800
assert 1800+Q(3,6)*1800==2700

VV=list(map(quant,v)); PVV=list(map(phi,VV))
def derive(p,dt):
    # xi=0, da=1. dt=0 for the exact L0,R0 cross connector.
    du=-(A+T0*dt)/U0
    mp=[P[0],P[1]*du,P[2]*dt]
    zp=solve(W,[a-b for a,b in zip(rhs(mp),[dot(row,h) for row in wder(*mp)])])
    zp=[z/w for z,w in zip(zp,PVV)]
    co=[(2*x-1)/6 for x in v];co[1]-=p
    return dot(co,zp),zp[1]
for dt in [Q(0),Q(1,16),Q(-1,16)]:
    assert derive(Q(0),dt)[1].h<0
cross,_=derive(-Q(1,5),Q(0))
left,_=derive(-Q(1),Q(1,16))
right,_=derive(-Q(1,5),Q(-1,16))
assert cross.h<pt(-Q(6,100)).l
assert inside(left,-Q(703,1000),-Q(702,1000))
assert inside(right,-Q(69,1000),Q(0))
assert Q(30,100)-Q(703,8*1000)>0
assert Q(69,1000)<Q(702,1000)

# Exact common-copy coefficient dual and genuine high-left1 margin.
q7=[(1,0),(0,1),(1,1),(1,7)]
lam=(Q(1),-Q(8,51))
assert dot(lam,q7[0])==1
assert sum(dot(lam,x)**2 for x in q7)==Q(89,51)
assert [v[0] for v in q7]==[1,0,1,1]
assert sum(x[0]**2 for x in q7)**2==9
b=Q(13,5)
assert 3+Q(5,6)-Q(307,250)>b
t=Q(19,250)*2*b/Q(703,1000)
assert sum(t**j/math.factorial(j) for j in range(5))>Q(89,51)

# Exact budget algebra; measured least forms themselves are not fixtures.
cases=0
for m,c,cp in itertools.product((1,2,13,66,1001),
                     (Q(-1,10),Q(0),Q(1,3)),
                     (Q(1,2),Q(7,6),Q(5,2))):
    delt=(cp-c)/(b-cp)
    k=(delt*m).__ceil__()
    assert m*c+k*b>=(m+k)*cp
    assert (1+delt)*(b-cp)==b-c
    assert delt/(1+delt)==(cp-c)/(b-c)
    cases+=1

# Kronecker determinant normalization, exact at a non-diagonal fixture.
M=[[Q(3),Q(1)],[Q(1),Q(2)]]
Z=[[Q(2),Q(1),Q(0)],[Q(1),Q(3),Q(1)],[Q(0),Q(1),Q(4)]]
def bare_exact(X):
    X=[row[:] for row in X]
    d=Q(1)
    for i in range(len(X)):
        j=next(j for j in range(i,len(X)) if X[j][i])
        if i!=j: X[i],X[j]=X[j],X[i];d=-d
        q=X[i][i];d*=q
        for k in range(i+1,len(X)):
            x=X[k][i]/q
            for z in range(i,len(X)):X[k][z]-=x*X[i][z]
    return d
T=[[M[i//3][j//3]*Z[i%3][j%3] for j in range(6)] for i in range(6)]
assert bare_exact(T)==bare_exact(M)**3*bare_exact(Z)**2

print("7 exact source pins; true root motion and 2700r centered-score budget")
print("fixed-drift worst cutoff is L0 minus Lh at all filler left3: .702h < delta < .703h")
print("original dual 89/51 and two-active squared fan-in 9; strict .076 rate coefficient")
print(f"{cases} exact padding budgets; exact tensor determinant normalization")
print("unrestricted fixed-factor length rate only; no strict lower or length-uniform ratio")
