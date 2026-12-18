#!/usr/bin/env python3
"""Exact tests for one rational D fibre, a connected mixed anchor and its link."""
from fractions import Fraction as Q
from itertools import product


def vp(x,p):
    if not x: return float("inf")
    t=0
    while x%p==0:
        t+=1
        x//=p
    return t


def hensel(p,n,a,f):
    assert f(a)%p==0
    for i in range(1,n):
        M=p**i
        sols=[a+j*M for j in range(p) if f(a+j*M)%(M*p)==0]
        assert len(sols)==1
        a=sols[0]
    return a


def ring(zeta, base, M):
    def add(a,b):
        return tuple((x+y)%M for x,y in zip(a,b))
    def neg(a):
        return tuple(-x%M for x in a)
    def mul(a,b):
        x,y=a
        u,v=b
        return ((x*u+base[0]*y*v)%M,(x*v+y*u+base[1]*y*v)%M)
    def inv(a):
        x,y=a
        conjugate=((x+base[1]*y)%M,-y%M)
        n,t=mul(a,conjugate)
        assert not t
        d=pow(n,-1,M)
        return tuple(d*s%M for s in conjugate)
    return zeta,add,neg,mul,inv


B=2**4*3**7
Qabs=B+23
assert (B,Qabs)==(34992,35015) and B%23
assert (B//16)*pow(Qabs,-1,8)%8==5
assert -(B//3**7)*pow(Qabs,-1,3)%3==1

# Exact full-precision local branches of the same source equations.
source_slopes={}
for p,depth in [(2,17),(3,16)]:
    M=p**depth
    if p==2:
        t=(0,1)
        for i in range(1,depth):
            mod=1<<(i+1)
            _,add,neg,mul,inv=ring((0,1),(-1,-1),mod)
            rhs=((B//16-Qabs)//4*pow(Qabs,-1,mod)%mod,0)
            ts=[(t[0]+j*(1<<i),t[1]+k*(1<<i)) for j,k in product(range(2),repeat=2)]
            good=[q for q in ts if add(mul(q,q),q)==rhs]
            assert len(good)==1
            t=good[0]
        z,add,neg,mul,inv=ring((0,1),(-1,-1),M)
        r=(4*(1+2*t[0])%M,8*t[1]%M)
        X=mul(add((1,0),r),inv(add((1,0),neg(r))))
        U=(1,0)
        for i in range(1,depth):
            mod=1<<(i+1)
            _,_,_,f,_=ring(z,(-1,-1),mod)
            us=[(U[0]+j*(1<<i),U[1]+k*(1<<i)) for j,k in product(range(2),repeat=2)]
            good=[u for u in us if f(f(u,u),u)==tuple(x%mod for x in X)]
            assert len(good)==1
            U=good[0]
        s=mul(add((1,0),neg(U)),inv(add(z,neg(mul(mul(z,z),U)))))
        assert s[1]==0 and vp(s[0],2)==3
    else:
        half=pow(2,-1,M)
        z,add,neg,mul,inv=ring((-half%M,half),(-3,0),M)
        v=hensel(3,depth,1,lambda v:Qabs*v*v+16)
        d=hensel(3,depth,0,lambda d:d**3-d-9*v*(1-9*d*d))
        r=(0,27*v%M)
        U=mul((1,-d),inv((1,d)))
        s=(2*d*pow(1-d,-1,M)%M,0)
        den=add(z,neg(mul(mul(z,z),U)))
        assert mul(s,den)==add((1,0),neg(U))
        assert vp(s[0],3)==2
    source_slopes[p]=s[0]
    assert mul(r,r)==(B*pow(Qabs,-1,M)%M,0)
    U3=mul(mul(U,U),U)
    assert add(U3,neg((1,0)))==mul(r,add(U3,(1,0)))
    d=mul(s,inv(add(s,(2,0)))) if p==3 else None
    if d is not None:
        dd=d[0]
        assert d[1]==0 and (35015*dd**6+34946*dd**4+11687*dd**2+1296)%M==0

# Check separability of the degree-six primitive polynomial at 7.
def trim(f):
    while f and not f[-1]%7: f.pop()
    return f


def polyrem(f,g):
    f=trim(f[:])
    while len(f)>=len(g):
        q=f[-1]*pow(g[-1],-1,7)%7
        shift=len(f)-len(g)
        for i,x in enumerate(g):
            f[i+shift]=(f[i+shift]-q*x)%7
        f=trim(f)
    return f


P=[1296,0,11687,0,34946,0,35015]
R=trim([i*P[i]%7 for i in range(1,len(P))])
F=[x%7 for x in P]
assert F[-1]!=0
while R:
    F,R=R,polyrem(F,R)
assert len(F)==1

coeffY=-5200445460
coeff0=-3978072000
beta=8168444
def G(y): return y*y+coeffY*y+coeff0
assert coeffY%7==coeff0%7==0 and vp(coeff0,7)==1
for p,A,B0,deriv,N,M,e in ((2,4,16,-4,10,12,6),(3,3,27,-1,9,10,5)):
    assert (coeffY+A+B0)%p**M==0 and (coeff0-A*B0)%p**M==0
    assert (beta-deriv)%p**N==0
    approximate=[]
    for q in (A,B0):
        roots=[q+p**N*j for j in range(p**(M-N)) if G(q+p**N*j)%p**M==0]
        assert roots
        approximate.append(roots[0])
    E=p-p**p
    lo0,lo1,up=Q(1,A),Q(-deriv,A*A),Q(1,B0)
    for k in (e-1,e):
        vals=[p**k*x for x in (lo0,lo1,up)]
        assert all(v.denominator%p for v in vals)
        diff=vals[2]-vals[0]-E*vals[1]
        assert (vp(diff.numerator,p)-vp(diff.denominator,p)>=2)==(k==e)
    assert N==e+4
    a0,a1=approximate
    delta=(a0-A,beta-deriv,a1-B0)
    assert all(vp(x,p)>=e+4 for x in delta)
    mu=(Q(a0,A),Q(beta,A)-Q(a0*deriv,A*A),Q(a1,B0))
    M2=tuple(v-a for v,a in zip(mu,(1,0,1)))
    assert all(vp(x.numerator,p)-vp(x.denominator,p)>=2 for x in M2)
    diff=M2[2]-M2[0]-E*M2[1]
    assert vp(diff.numerator,p)-vp(diff.denominator,p)>=4
    assert vp(beta,p)-(3 if p==2 else 2)==(-1 if p==2 else -2)

for p,A,B0,deriv,c0,c1,c2 in ((2,4,16,-4,3,14,13),(3,3,27,-1,4,16,Q(11,16))):
    E=p-p**p
    assert A*c0==12 and deriv*c0+A*c1==44
    assert B0*(c0+c1*E+c2*E*E)==432
for p in (2,3):
    M=p*p
    contact=3 if p==2 else 2
    u=(source_slopes[p]//p**contact)%M
    E=p-p**p
    r0=(2*u*(1+E) if p==2 else u*(3+E))%M
    r1=(p*pow(u,-1,M))%M
    L={(-r0*x%M,x) for x in range(M)}
    H={(y,-r1*y%M) for y in range(M)}
    assert len(L)==len(H)==M and L & H=={(0,0)}

print("same D fibre at 2 and 3; mod-7 separability and Eisenstein; four Hensel branch inputs; "
      "four inverse conductor tests; two exact rational gauges and two connected mod-p² gauges; two sharp bilateral link checks")
