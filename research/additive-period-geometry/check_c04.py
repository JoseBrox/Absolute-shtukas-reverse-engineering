#!/usr/bin/env python3
"""CP-C04: exact algebraic tests, not regulator evaluations or proof checks."""
from fractions import Fraction as Q
from math import gcd, factorial
import sympy as S

z,x=S.symbols('z x'); P=z*(z-1)*(z-x); D=x*(1-x)
R=-z*(z-1)/(x*(x-1))
assert S.cancel(1/(2*(z-x)) - (-1/(2*(x-1))+z/(2*x*(x-1))) - (S.diff(R,z)-R*S.diff(P,z)/(2*P)))==0
assert S.cancel(D*(-1/(2*(x-1))))==x/2
assert S.cancel(D/(2*x*(x-1)))==-S.Rational(1,2)
e,w,v,T=S.symbols('e w v T')
counts={'determinants':0,'ranks':0,'metric':0,'residues':0}
for m in range(1,9):
    basis=[(i,j,m-i-j) for i in range(m+1) for j in range(m-i+1)]
    cols=[]
    for r in range(m//2+1):
        # exp(TN)(e)=e+k*w*T+k*l*v*T^2/2; invariant I=k*w^2-2*l*e*v.
        pp=S.Poly((w*w-2*e*v)**r*(e+w*T+v*T*T/2)**(m-2*r),e,w,v,T)
        cols.extend([[pp.coeff_monomial(e**i*w**j*v**k*T**d) for i,j,k in basis] for d in range(2*m-4*r+1)])
    B=S.Matrix(cols).T
    det=B.det(); assert det!=0
    Rm=len(basis); E=2*m*Rm//3-sum(r*(2*m-4*r+1) for r in range(m//2+1))
    F=m*Rm//3
    assert E*2>=m*Rm
    for p in (19,23):
        assert det.p%p and det.q%p
    counts['ranks']+=1
    for k,l in ((2,3),(3,-1),(Q(1,3),Q(1,2))):
        k,l=S.Rational(k),S.Rational(l)
        cols=[]
        for r in range(m//2+1):
            pp=S.Poly((k*w*w-2*l*e*v)**r*(e+k*w*T+k*l*v*T*T/2)**(m-2*r),e,w,v,T)
            cols.extend([[pp.coeff_monomial(e**i*w**j*v**k0*T**d) for i,j,k0 in basis] for d in range(2*m-4*r+1)])
        assert S.Matrix(cols).T.det()==det*k**E*l**F
        counts['determinants']+=1

def val(n,p):
    assert n; k=0
    while n%p==0: n//=p; k+=1
    return k
def vp(a,p):
    a=Q(a); return val(a.numerator,p)-val(a.denominator,p)
for a in range(1,36):
    for b in range(1,36):
        if gcd(a,b)!=1: continue
        c=a+b; xx=Q(a,c); j=256*(1-xx+xx*xx)**3/(xx*xx*(1-xx)**2); delta=xx*xx*(1-xx)**2/256
        for p in S.factorint(abc:=a*b*c):
            p=int(p); Dst=max(0,-vp(j,p)); lam=Q(Dst-vp(delta,p),12)
            expected=Q(max(0,vp(Q(c),p)),2)
            if p==2: expected+=Q(max(0,8-2*val(abc,p)),12)
            assert lam==expected
            counts['metric']+=1

# Hensel computation of square roots of local units, precision N.
def modq(a,mod):
    a=Q(a); return a.numerator*pow(a.denominator,-1,mod)%mod
def sqrt_unit(a,p,N):
    root=next((r for r in range(1,p) if r*r%p==modq(a,p)),None)
    if root is None: return None
    mod=p
    for _ in range(1,N):
        root+=mod*((modq(a,mod*p)-root*root)//mod*pow(2*root,-1,p)%p); mod*=p
    assert (root*root-modq(a,mod))%mod==0
    return root

def tame(f,g,p):
    f,g=Q(f),Q(g); a,b=vp(f,p),vp(g,p)
    uf=modq(f/Q(p)**a,p); ug=modq(g/Q(p)**b,p)
    return ((-1)**((a*b)%2)*pow(uf,b,p)*pow(ug,-a,p))%p

for p in (5,13,17):
    for d in range(1,7):
        # At x=1, split node XY=(s/x)^2. Compute at generic unit residues.
        s=Q(p**d); xx=1-s; lam=s/xx
        for i in range(1,2*d):
            ratios=[]
            for r in range(1,p):
                X=Q(p**i*r); Y=lam*lam/X
                t=(X+Y-2*lam)/4; W=(X-Y)/4
                if not t or vp(t,p)!=min(i,2*d-i,d): continue
                if not W or vp(W,p)!=min(i,2*d-i,d): continue
                if vp(s*(1-2*t)-xx*t*t,p)!=min(d,2*vp(t,p)): continue
                root=sqrt_unit(xx*(1-t),p,8*d+12); assert root is not None
                vv=root*W
                if root%p!=1: vv=-vv
                if vv==t or vv==-t: continue
                f=(vv+t)/(vv-t); g=-t*t/((1-t)**2*s)
                res=tame(f,g,p)**2%p
                ratios.append(res*pow(r,-2*d,p)%p)
                counts['residues']+=1
            assert len(set(ratios))<=1
        # At x=0: split node XY=x^2. At x=infinity use lambda=x^-1 and even depth.
        for inverse in (False,True):
            if inverse and d%2: continue
            lam=Q(p**d); xx=1/lam if inverse else lam
            for i in range(1,2*d):
                for r in range(1,p):
                    X=Q(p**i*r); Y=lam*lam/X
                    u=(X+Y+2*lam)/4; w0=(X-Y)/4
                    if not u or not w0 or vp(u,p)!=min(i,2*d-i,d) or vp(w0,p)!=min(i,2*d-i,d): continue
                    root=sqrt_unit(u-1,p,8*d+12); assert root is not None
                    y=root*w0
                    if inverse:
                        y/=p**(d//2); A=1-u; g=A*A/(u*u*(xx-1))
                    else:
                        A=u*u-u; g=(u-1)**2/(xx-1)
                    if y==A or y==-A: continue
                    if vp(y+A,p)!=min(vp(y,p),vp(A,p)) or vp(y-A,p)!=min(vp(y,p),vp(A,p)): continue
                    assert tame((y+A)/(y-A),g,p)**2%p==1
                    counts['residues']+=1
print(counts)
