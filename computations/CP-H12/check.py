#!/usr/bin/env python3
"""CP-H12 exact local quartic, centered-grid and Hodge polarization checks.
Python standard library and SymPy; finite checks of the displayed formulas only.
"""
from fractions import Fraction as F
from math import comb, gcd, factorial, lcm, prod
from itertools import product
import sympy as sp

def val(n,p):
    n=F(n);assert n
    def v(a):
        a=abs(a);j=0
        while a%p==0:a//=p;j+=1
        return j
    return v(n.numerator)-v(n.denominator)
def ceil(x):return -((-x.numerator)//x.denominator)
X,Y,a,b=sp.symbols('X Y a b');A=b-a
P=3*X**4+4*A*X**3-6*a*b*X**2-a*a*b*b

def val_at_root(P0,G):
    # The reference quartic is irreducible over Q_2 by AHE49.
    # All four conjugate valuations agree; the leading coefficient 3 is a unit.
    if G==0:return None
    res=sp.resultant(P0,G,X)
    if res==0:return None
    return F(val(res,2),4)
def disk_test(P0,F0,lam):
    shifted=sp.Poly(F0.subs(X,Y-X),Y)
    out=[]
    for i in range(1,5):
        v=val_at_root(P0,shifted.nth(4-i));out.append(str(v))
        assert v is None or v>=i*lam
    return out

def check_quartics():
    # Exact decomposition used to exclude depressed binomials and kappa=1 quadratic cancellation.
    assert sp.expand(P-(3*(X*X-a*b)**2+4*A*X**3-4*a*a*b*b))==0
    B=sp.symbols('B');q=sp.Poly(sp.expand(P.subs({b:4*B,X:2*(Y+1)})/16),Y)
    assert q.nth(1)==-12*B*a+24*B-6*a+12
    refs=[(k,aa,bb) for k in (1,2,3) for aa in range(3,8 if k<3 else 16,4) for bb in range(1,8 if k<3 else 16) if val(bb,2)==k]
    for k,aa,bb in refs:
        lam=F(k+2,3);p0=P.subs({a:aa,b:bb});A0=bb-aa
        if k%2:
            beta=1+F(3*k,4);assert beta<k+1 and 2*beta<4*lam
            assert val_at_root(p0,X**2-aa*bb)==beta
            assert val_at_root(p0,X**4-(aa*bb)**2)==2*beta
            if k==1:
                G=X**4+F(4*A0*aa*bb,3)*X-F(7*(aa*bb)**2,3)
                # This sign is in the r variable, not total splitting variable.
                assert val_at_root(p0,G)==F(15,4)
                f0=p0.subs(X,-X)/3
            else:
                f0=X**4-F(4*A0*aa*bb,3)*X-F(7*(aa*bb)**2,3)
        else:
            q0=sp.Poly(sp.expand(p0.subs(X,2*(Y+1))/16),Y)
            assert val(q0.nth(0),2)==1 and val(q0.nth(1),2)==1
            assert all(val(q0.nth(i),2)>=1 for i in (2,3))
            z=X/2-1
            assert val_at_root(p0,z**4+q0.nth(0)/3)==F(5,4)
            f0=(X+2)**4-F(8*q0.nth(1),3)*(X+2)+F(16*q0.nth(0),3)
        f0=sp.Poly(f0,X).as_expr();poly=sp.Poly(f0,X)
        trace=-poly.nth(3);center=trace/4
        centered=sp.Poly(f0.subs(X,X+center),X)
        assert centered.nth(3)==0
        if k==1:assert centered.nth(2)!=0
        else:
            assert centered.nth(2)==0 and val(centered.nth(1),2)==k+2
        v=disk_test(p0,f0,lam)
        print('depth/reference',k,aa,bb,'local polynomial',f0,'centered degrees 2,1',centered.nth(2),centered.nth(1),'disk vals',v)
    print('reference quartic cases',len(refs))

def check_centered_grid():
    # t=-a_1 for monic coefficients; c_i are coefficients of 4^4 F((Y+t)/4).
    t,c2,c3,c4=sp.symbols('t c2 c3 c4');a2,a3,a4=sp.symbols('a2 a3 a4')
    f=X**4-t*X**3+a2*X**2+a3*X+a4
    centered=sp.Poly(sp.expand(4**4*f.subs(X,(Y+t)/4)),Y)
    assert centered.nth(3)==0
    assert all(sp.Poly(centered.nth(i),t,a2,a3,a4).get_domain()==sp.ZZ for i in (0,1,2))
    inv=sp.expand(((4*X-t)**4+c2*(4*X-t)**2+c3*(4*X-t)+c4)/4**4)
    assert sp.expand(inv.subs({c2:centered.nth(2),c3:centered.nth(1),c4:centered.nth(0)})-f)==0
    count=0
    for p in (3,5,7):
        for e in range(1,7):
            for m in range(2,20):
                for j in range(1,m):
                    ds=[ceil(F(ceil(F(i*j,m)),e)) for i in range(5)]
                    assert ds[0]==0 and ds[1]==1 and all(ds[i+1]-ds[i] in (0,1) for i in range(4))
                    for i in range(5):
                        assert all(ds[l]+i-l>=ds[i] for l in range(i+1))
                    count+=1
    print('rational centered-grid translation / conductor checks',count)

def compositions(n,ks):
    if not ks:
        if n==0:yield ()
        return
    for i in range(min(n,ks[0])+1):
        for tail in compositions(n-i,ks[1:]):yield (i,)+tail

def check_multiplication():
    count=0
    for ks in [(1,1,1),(1,1,2),(1,2,3),(2,2,2),(1,3,4)]:
        k=sum(ks)
        for m in range(2,13):
            for j in range(1,m):
                th=F(j,m)
                for i in range(k+1):
                    tuples=list(compositions(i,ks))
                    vals=[sum(ceil(l*th) for l in ix)-ceil(i*th) for ix in tuples]
                    assert min(vals)>=0 and max(vals)<=len(ks)-1
                    # Polarization map: Vandermonde and exact isometry in orthogonal Hodge metric.
                    nums=[prod(comb(q,l) for q,l in zip(ks,ix)) for ix in tuples]
                    assert sum(nums)==comb(k,i)
                    assert sum(F(n,comb(k,i)**2) for n in nums)==F(1,comb(k,i))
                    count+=1
    print('three-site multiplication carry / polarization identity checks',count)
    count=0
    for k in range(1,101):
        # Farhi row-lcm identity: exact denominator test for canonical polarization.
        B=lcm(*(comb(k,i) for i in range(k+1)))
        assert B*(k+1)==lcm(*range(1,k+2))
        for p in (2,3,5,7,11):
            for m in (2,3,5,7):
                for j in range(1,m):
                    th=F(j,m);e=k-ceil(k*th)
                    E=max(i-ceil(i*th)+val(comb(k,i),p) for i in range(k+1))
                    assert e<=E<=e+val(B,p)
                    count+=1
    print('full tensor carry / binomial denominator tests',count)

if __name__=='__main__':check_quartics();check_centered_grid();check_multiplication()
