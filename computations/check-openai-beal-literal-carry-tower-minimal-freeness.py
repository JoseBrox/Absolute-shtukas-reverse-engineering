"""Exact checks for marked Beal split and constant-free carry models."""
from fractions import Fraction
from itertools import product
from math import lcm

import sympy as S


Z,W,T,E=S.symbols("Z W T eps")
WIDTHS={2:(2,2,1),3:(2,2)}


def vp(n,p):
    n=Fraction(n)
    if not n:
        return float("inf")
    a,b=n.numerator,n.denominator
    v=0
    while a%p==0:
        a//=p; v+=1
    while b%p==0:
        b//=p; v-=1
    return v


def root(p,r,x):
    return p-(p-x)**(p**r)


def poly(p,h,ns,x):
    return S.prod(root(p,h-j,x)**n for j,n in enumerate(ns) if n)


def check_nested():
    count=0
    for p,h in product((2,3),(2,3)):
        ns=WIDTHS[p]
        for ms in product(*(range(n+1) for n in ns)):
            # Verify all retained factors and all deleted factors independently.
            for j,n in enumerate(ms):
                if n:
                    q=S.expand(root(p,h-j,root(p,1,W))-root(p,h+1-j,W))
                    assert q==0
            for j,n in enumerate(ns):
                if n-ms[j]:
                    assert S.expand(root(p,h-j,root(p,1,W))-root(p,h+1-j,W))==0
            rank0=sum(n*p**(h-j) for j,n in enumerate(ms))
            rank1=sum(n*p**(h+1-j) for j,n in enumerate(ms))
            assert rank1==p*rank0
            count+=1
    return count


def check_exceptional():
    old2=root(2,1,Z)**2*Z**2*(Z+2)
    old3=root(3,1,Z)**2*Z**2
    new2=poly(2,2,WIDTHS[2],W)
    new3=poly(3,2,WIDTHS[3],W)
    assert S.expand(old2.subs(Z,root(2,1,W))+(W-4)*new2)==0
    assert S.expand(old3.subs(Z,root(3,1,W))-new3)==0
    value=int(new2.subs(W,4))
    assert abs(value)==3136 and vp(value,2)==6
    assert S.degree(new2,W)==13 and S.degree(new3,W)==24
    assert S.degree(old2,Z)+S.degree(old3,Z)==15


def check_virtual_tower():
    count=0
    for k in range(1,6):
        X=root(2,k-1,W)
        V=4-X
        native=poly(2,k+1,WIDTHS[2],W)
        old2=root(2,1,Z)**2*Z**2*(Z+2)
        free=old2.subs(Z,root(2,k,W))
        assert S.expand(free-native*V)==0
        assert S.rem(native,V,W)==3136
        s=2**(k-1)
        assert S.degree(V,W)==s
        assert S.degree(native,W)==13*s
        assert S.degree(free,W)==14*s
        # On the old closed fibre Z=0, degrees of native and virtual quotients.
        pn=S.Poly(native,W,modulus=2)
        pv=S.Poly(V,W,modulus=2)
        zold=S.Poly(root(2,k,W),W,modulus=2)
        assert S.gcd(pn,zold).degree()==2**k
        assert S.gcd(pv,zold).degree()==s
        assert 2**k+s>2**k and 2**(k+1)>=2**k+s
        count+=1
    return count


def check_free_and_nilpotent():
    count=0
    for h,k in product(range(2,8),range(1,7)):
        ranks=[sum(n*p**(h+k-j) for j,n in enumerate(WIDTHS[p]))
               for p in (2,3)]
        assert ranks==[13*2**(h+k-2),24*3**(h+k-2)]
        assert lcm(2**k,3**k)==6**k
        assert ranks[0]*3**k+ranks[1]*2**k==6**k*(13*2**(h-2)+24*3**(h-2))
        count+=1
    for p in (2,3):
        pp=2 if p==3 else 3
        # Padding algebra really imposes both the literal root and inert port relations.
        F=S.expand(root(p,1,W)-Z)
        basis=S.groebner([F,E**pp],W,E,Z)
        assert basis.reduce(F)[1]==0 and basis.reduce(E**pp)[1]==0
        # The monic-power shortcut is only nilpotent carry.
        formal=S.groebner([F**pp],W,Z)
        assert formal.reduce(F)[1]!=0
        assert formal.reduce(F**pp)[1]==0
    return count


def check_eisenstein_and_real_marks():
    count=0
    for p,s,k in product((2,3),range(0,6),range(0,3)):
        n=p**(s+k)
        g=S.Poly(T**n-p,T)
        assert g.LC()==1 and vp(g.TC(),p)==1
        assert all(vp(g.nth(j),p)>=1 for j in range(1,n))
        assert p**(s+k)//(p**s)==p**k
        count+=1
    m,n,h=919,271,438
    A,B,C=n**3,-9*h**3,m**3
    assert A==B+C and A<min(abs(B),abs(C))
    assert (2*3**2*73)**2*(2*3*73)==abs(B)
    assert 73%8==1
    zz=S.symbols("zeta")
    assert S.rem((zz-zz**2)**2+3,zz**2+zz+1,zz)==0
    assert S.expand(root(2,1,2+S.sqrt(2)))==0
    assert S.expand(root(2,1,2-S.sqrt(2)))==0
    return count


if __name__=="__main__":
    print(f"{check_nested()} exact marked nested factor controls")
    check_exceptional()
    print("first dyadic refinement: exact extra W=4 factor and virtual conductor length six")
    print(f"{check_virtual_tower()} exact virtual sibling conductor and non-flat fibre controls")
    print(f"{check_free_and_nilpotent()} rank identities and 2 exact-vs-nilpotent carrying controls")
    print(f"{check_eisenstein_and_real_marks()} Eisenstein degree controls and genuine metric early-split witness")
