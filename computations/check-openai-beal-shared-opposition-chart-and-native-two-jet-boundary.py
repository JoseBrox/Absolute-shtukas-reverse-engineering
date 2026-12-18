"""Exact controls of shared Beal charts and rational native Witt jet models."""
from fractions import Fraction as F
from itertools import product
from math import comb

import sympy as S
from sympy.matrices.normalforms import smith_normal_form


def vp(n,p):
    if not n:
        return float("inf")
    if isinstance(n,F):
        return vp(n.numerator,p)-vp(n.denominator,p)
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def check_charts():
    T,q=S.symbols("T q", nonzero=True)
    V=T**3/q
    for expr in (T*V-q,V**2-T**2,V**3-q*T,V**4-q*q,(T*T)**2-q*q):
        assert S.rem(S.together(expr).as_numer_denom()[0],T**4-q*q,T)==0
    count=0
    for a,b,r in product(range(-4,5),range(-4,5),[1,2,3,7,15]):
        plus,minus=a+b*r,a-b*r
        assert (plus-minus)%(2*r)==0
        assert (plus+minus)//2==a and (plus-minus)//(2*r)==b
        count += 1
    for p,k in product((2,3,5,7),range(1,10)):
        d=p**k
        # Monic T and V lattices, and their common numerator-scaled intersection.
        A=S.diag(1,1,1,1)
        B=S.diag(1,d,1,S.Rational(1,d))
        I=S.diag(1,d,1,1)
        assert abs((A.inv()*I).det())==d
        assert abs((B.inv()*I).det())==d
        assert all(q.q==1 for q in A.inv()*I) and all(q.q==1 for q in B.inv()*I)
        count += 1
    return count


def check_arch_and_raw_fibre():
    # Actual source signed examples plus both sign regimes.
    ts=[(-23,34992,-35015),(9*438**3,919**3,-271**3),
        (25,9,16),(15,16,-1),(7,2,5),(3,8,-5)]
    T,Z,W=S.symbols("t Z W")
    for A,B,C in ts:
        assert A==B+C and abs(B*C)>0
        eps=1 if B*C<0 else -1
        beta,chi=S.sqrt(abs(B)),S.sqrt(abs(C))
        q=beta*chi*(1 if eps==1 else S.I)
        assert S.simplify(q*q+B*C)==0
        wp,wm=(abs(B)+abs(C)-(1+eps)*R for R in (q,-q))
        assert S.simplify(wp+wm-2*(abs(B)+abs(C)))==0
        assert S.simplify(wp*wm-A*A)==0
        Q0=2*(beta+chi)
        if eps==1:
            assert S.simplify(Q0**2-4*wm)==0
        else:
            assert wp==wm==abs(A)
        normalized_Q=Q0/S.sqrt(max(map(abs,(A,B,C))))
        assert S.simplify(normalized_Q*S.sqrt(max(map(abs,(A,B,C))))-Q0)==0
    # Source cube and Möbius degeneration; characteristic-two i reduces to 1.
    U0,U1,T0,T1=S.symbols("U0 U1 T0 T1")
    raw=(T1-T0)*U0**3-(T1+T0)*U1**3
    assert S.Poly(raw.subs(T0,T1),U0,U1,T1,modulus=2).is_zero
    assert S.Poly(T0**4+T1**4-(T0+T1)**4,T0,T1,modulus=2).is_zero
    assert S.Poly(S.diff(W**3,W),W,modulus=3).is_zero
    return len(ts)


def mul(a,b,u):
    out=[0]*u
    for i,x in enumerate(a):
        for j,y in enumerate(b[:u-i]):
            out[i+j]+=x*y
    return out


def power(a,k,u):
    r=[1]+[0]*(u-1)
    for _ in range(k):
        r=mul(r,a,u)
    return r


def f_coeffs(p,u):
    return [p-p**p]+[(-1)**(j+1)*comb(p,j)*p**(p-j) if j<=p else 0 for j in range(1,u)]


def true_upper_and_mono(p,ell,u):
    f=f_coeffs(p,u)
    E=f[0]
    scale=power(f,ell,u)
    J=[[scale[i-j] if j<=i else 0 for j in range(u)] for i in range(u)]
    g=[0]+f[1:]
    powers=[power(g,k,u) for k in range(u)]
    K=[[powers[j][i] for j in range(u)] for i in range(u)]
    return S.Matrix(J),S.Matrix(K),E


def check_witt():
    for p in (2,3):
        M,K,E=true_upper_and_mono(p,2,2)
        A=smith_normal_form(M,domain=S.ZZ)
        B=smith_normal_form(M*K,domain=S.ZZ)
        assert sorted(vp(int(A[j,j]),p) for j in range(2))==[2,2]
        assert sorted(vp(int(B[j,j]),p) for j in range(2))==[2,p+2]
        # Last native pivot scalar: actual upper first-zero module, integral preimage.
        witness=S.Matrix([0,E*E])
        assert list(M.inv()*witness)==[0,1]
        assert list((M*K).inv()*witness)==[0,S.Rational(1,p**p)]
        assert vp(E,p)==1
        if p==2:
            normalized=F(1,2)/F(3,2)
            assert normalized==F(1,3)
        else:
            normalized=F(1,4)/F(3,2)
            assert normalized==F(1,6)
    count=0
    for p,ell,u in product((2,3,5,7),range(1,8),range(1,7)):
        M,K,E=true_upper_and_mono(p,ell,u)
        assert abs(M.det())==abs(E)**(ell*u)
        assert K.det()==p**(p*u*(u-1)//2)
        assert all(vp(int(M[j,j]),p)==ell for j in range(u))
        D=M*K
        assert all(vp(int(D[j,j]),p)==ell+p*j for j in range(u))
        count+=1
    thresholds=0
    for p,ell in product((2,3,5,7),range(1,13)):
        jnext=min(j for j in range(1,ell+1) if vp(comb(ell,j),p)<j)
        width=p*jnext
        coeff=power(f_coeffs(p,width+1),ell,width+1)
        assert all(vp(a,p)>=ell for a in coeff[:width])
        assert vp(coeff[width],p)<ell
        if ell==2 and p in (2,3):
            assert width==(4 if p==2 else 3)
        thresholds+=1
    return count,thresholds


if __name__=="__main__":
    print(f"{check_charts()} exact opposition-conductor and quartic overlap tests")
    print(f"{check_arch_and_raw_fibre()} arithmetic examples and raw fibre degenerations at 2/3")
    n,t=check_witt()
    print(f"native vs monogenic Smith (2,2) vs (2,p+2); {n} higher jet matrices, {t} sharp scalar thresholds")
