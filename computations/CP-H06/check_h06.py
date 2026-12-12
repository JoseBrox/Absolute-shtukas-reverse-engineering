#!/usr/bin/env python3
"""CP-H06: exact finite checks supporting the proved arithmetic identities.
No computation of actual large Galois closures or of arbitrary CM lattices.
"""
from fractions import Fraction as F
from math import gcd, comb, prod
import sympy as s


def val(n,p):
    n=abs(int(n)); assert n
    v=0
    while n%p==0: n//=p; v+=1
    return v


def crt_append(x,m,r,p):
    assert gcd(m,p)==1
    return x+m*((r-x)*pow(m,-1,p)%p), m*p


def small_root_polynomial(residues,R):
    N=prod(residues); assert N%2 and R>1
    B=2*N; k=1
    while F(B)*R**(-k)/(1-1/R)>=1: k+=1
    powers={}
    for p in residues:
        q=p
        while q<k:q*=p
        powers[p]=q
    d=prod(powers.values()); assert d>=k
    coeff=[1]
    for j in range(1,d+1):
        x=2 if j==d else 0; m=4
        for p,r in residues.items():
            q=powers[p]
            c=comb(d//q,j//q)*pow(-r,j//q,p)%p if j%q==0 else 0
            x,m=crt_append(x,m,c,p)
        assert m==4*N
        x=(x+2*N)%(4*N)-2*N
        if j<k:assert x==0
        coeff.append(x)
    assert all(c%2==0 for c in coeff[1:]) and coeff[-1]%4==2
    for p,r in residues.items():
        q=powers[p]
        # All coefficients are (X-r)^d mod p by Frobenius.
        for j,c in enumerate(coeff):
            target=comb(d//q,j//q)*pow(-r,j//q,p)%p if j%q==0 else 0
            assert c%p==target
    assert sum(F(abs(c))*R**(-j) for j,c in enumerate(coeff[1:],1))<1
    print('small-root construction',residues,'R',R,'gap',k,'degree',d,'nonleading nonzero terms',sum(c!=0 for c in coeff[1:]))
    if len(residues)==1 and R==2: print('nonleading terms',[(d-j,c) for j,c in enumerate(coeff[1:],1) if c])


def cm_checks():
    x,z=s.symbols('x z')
    # D=-16: quotient of y^2=x^3-x by x=1.
    a,b=3,2
    X=(x-1)+a+b/(x-1)
    assert s.cancel(X*(X*X-6*X+1)-(x**3-x)*s.diff(X,x)**2)==0
    c4=16*(a*a+12*b);delta=256*b*(a*a-4*b)**2
    assert F(c4**3,delta)==287496 and val(delta,2)==9
    p3=s.Poly(3*(z+1)**4-24*(z+1)**3+6*(z+1)**2-1,z)
    assert p3.as_expr()==3*z**4-12*z**3-48*z*z-48*z-16
    v=[(i,val(p3.nth(i),2)) for i in range(5)]
    assert all(j>=4-i for i,j in v) and v[0]==(0,4) and v[-1]==(4,0)
    print('CM -16 j, Delta, shifted 3-division valuations',287496,delta,v,'minimal lift denominator v2',F(1)-F(9,6))
    # D=-27: quotient of y^2=x^3-2 by the pair at x=2.
    X=x+24/(x-2)+24/(x-2)**2
    G=lambda X:X**3-120*X-506
    assert s.cancel(G(X)-(x**3-2)*s.diff(X,x)**2)==0
    delta=-16*(4*(-120)**3+27*(-506)**2);c4=5760
    assert F(c4**3,delta)==-12288000 and val(delta,3)==5
    p2=s.Poly(G(z-4),z)
    assert p2.as_expr()==z**3-12*z*z-72*z-90
    v=[(i,val(p2.nth(i),3)) for i in range(4)]
    assert all(F(j)>=2-F(2*i,3) for i,j in v)
    print('CM -27 j, Delta, shifted 2-division valuations',-12288000,delta,v,'minimal lift denominator v3',F(2,3)-F(5,6))
    # Additional compact CM shapes: exact affine relations.
    r=s.sqrt(3);t3=(2-r)/4;f3=s.Rational(1,2)-r/6
    assert s.simplify(16*t3*t3-16*t3+1)==0 and s.simplify(6*f3-4*t3-1)==0
    assert s.simplify((2+2*r)/(4*r)-(1-f3))==0
    A=-3;B=3;c4=16*(A*A+12*B);delta=256*B*(A*A-4*B)**2
    assert F(c4**3,delta)==54000
    t4=17-12*s.sqrt(2);f4=3-2*s.sqrt(2)
    assert s.simplify(t4*t4-34*t4+1)==0 and s.simplify(6*f4-1-t4)==0
    r=(-7+s.sqrt(-7))/2;A=3*r;B=3*r*r-35
    G=s.expand((x+2*r)*((x+2*r)**2-2*A*(x+2*r)+A*A-4*B))
    u2=(-3+s.sqrt(-7))/2
    assert s.simplify(G-(x**3-35*u2*u2*x-98*u2**3))==0
    assert s.simplify(-r/(u2-2))==-1
    t7=s.Rational(1,2)-3*s.sqrt(7)/16;f7=s.Rational(1,2)-s.sqrt(7)/7
    assert s.simplify(256*t7*t7-256*t7+1)==0 and s.simplify(42*f7-32*t7-5)==0
    assert s.simplify((5-(21-8*s.sqrt(7)))/(16*s.sqrt(7))-f7)==0
    A=21;B=112;c4=16*(A*A+12*B);delta=256*B*(A*A-4*B)**2
    assert F(c4**3,delta)==16581375
    print('CM exact affine targets D=-12,-16,-28 verified by symbolic identities')


def grid_checks(X=4096):
    rad=[1]*(X+1)
    for p in range(2,X+1):
        if rad[p]==1:
            for i in range(p,X+1,p):rad[i]*=p
    def eff(n):return rad[n] if n%2 else (0 if n%16 else rad[n]*(2 if n%32 else 4))
    d=[0]+[eff(n) for n in range(1,X+1)]
    count=0
    for H in range(2,X+1):
        if not d[H]:continue
        D=H//d[H]
        if D<2:continue
        for L in range(1,H//2+1):
            R=H-L
            if gcd(L,H)!=1 or not(d[L] and d[R]) or d[L]+d[R]>D:continue
            j=d[L]*(D*pow(d[L],-1,d[R])%d[R]) if d[R]>1 else 0
            for j in range(j or d[L]*d[R],D,d[L]*d[R]):
                u=d[H]*j;M=d[L]*d[R]*d[H]
                K=16*L*L-16*L*H+H*H;J=6*u-4*L-H
                g=gcd(L,u)*gcd(R,H-u)*gcd(H,u)
                assert g%M==0 and 4*g<=H*H
                assert (J*J-K)%(12*g)==0
                assert J*J-K==12*(3*u*u-4*L*u-H*u+2*L*H)
                assert g==gcd((L-u)*(H-u),gcd((L-u)*u,(H-u)*u))
                assert (J*J-K)%M==0 and M<=H*H
                if u>2*L:assert J*J!=K
                # Additional two quadratic CM congruence pairs.
                K=L*L-34*L*H+H*H;J=6*u-L-H
                assert (J*J-K)%(d[L]*d[H])==0 and (2*J*J+K)%d[R]==0
                K=256*L*L-256*L*H+H*H;J=42*u-32*L-5*H
                assert (J*J-25*K)%(d[L]*d[R])==0 and (J*J-4*K)%d[H]==0
                count+=1
    print('actual interior grid checks H<=',X,'lifts',count)
    # Equality parameterization: all tested primitive rational parameters with a>2b.
    def odd_rad(n):
        while n%2==0:n//=2
        return prod(s.factorint(n).keys())
    cases=0
    for b in range(1,151):
        for a in range(2*b+1,401):
            if gcd(a,b)!=1:continue
            dd=gcd(a-2*b,a*(3*a-4*b));assert 4%dd==0
            L=b*(a-2*b)//dd;H=a*(3*a-4*b)//dd;u=a*(a-2*b)//dd;R=H-L
            if gcd(L,H)!=1:continue
            assert (6*u-4*L-H)**2==16*L*L-16*L*H+H*H
            assert not (u%odd_rad(L*H)==0 and (H-u)%odd_rad(R)==0)
            cases+=1
    print('primitive equality-branch parameters tested',cases,'admissible',0)
    # Pell family: order of 2+sqrt(3) modulo 64 suffices for L divisible by 16.
    X0,Y0=1,0;n=0
    while True:
        X0,Y0=(2*X0+3*Y0)%64,(X0+2*Y0)%64;n+=1
        if (X0,Y0)==(1,0):break
    print('Pell unit return period modulo 64',n)
    X0,Y0=1,0
    for i in range(1,3*n+1):
        X0,Y0=2*X0+3*Y0,X0+2*Y0
        if i%n==0:
            L=Y0//4;H=X0+2*Y0;R=H-L
            assert Y0%64==0 and L%16==0 and gcd(L,H)==1
            assert 16*L*L-16*L*H+H*H==1
            print('Pell index',i,'H digits',len(str(H)),'K',1)


if __name__=='__main__':
    small_root_polynomial({11:6},F(2));small_root_polynomial({37:32},F(2));small_root_polynomial({5:2,7:3},F(3,2))
    cm_checks();grid_checks()
