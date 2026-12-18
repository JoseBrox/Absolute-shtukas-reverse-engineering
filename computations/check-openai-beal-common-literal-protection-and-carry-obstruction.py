"""Exact controls for the common literal root, refinements and carry."""
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm

import sympy as S
from sympy.matrices.normalforms import smith_normal_form


Z=S.symbols("Z")


def vp(n,p):
    n=Fraction(n)
    if not n:
        return float("inf")
    v=0
    a,b=n.numerator,n.denominator
    while a%p==0:
        v+=1; a//=p
    while b%p==0:
        v-=1; b//=p
    return v


def f(p,h):
    return p-(p-Z)**(p**h)


def comp(poly):
    poly=S.Poly(poly,Z).monic()
    n=poly.degree()
    return S.Matrix(n,n,lambda i,j:1 if i==j+1 else -poly.nth(i) if j==n-1 else 0)


def mult(poly,C):
    A=S.zeros(C.rows)
    I=S.eye(C.rows)
    for a in S.Poly(poly,Z).all_coeffs():
        A=A*C+a*I
    return A


def diag(A):
    D=smith_normal_form(A,domain=S.ZZ)
    return [abs(int(D[i,i])) for i in range(min(D.shape))]


def test_basic():
    F,G=f(2,1),f(3,1)
    Q=G**2
    P=F**2*(Z+2)
    assert S.degree(Z**2*P,Z)==7 and S.degree(Z**2*Q,Z)==8
    assert S.degree(Z**2*P*Q,Z)==13
    assert abs(S.resultant(F,G,Z))==34 and abs(G.subs(Z,-2))==122
    assert diag(mult(P,comp(Q)))==[1,1,1,1,68,292500368]
    assert gcd(int(P.subs(Z,0)),int(Q.subs(Z,0)))==8
    assert diag(mult(P,comp(Z**2)))==[4,16]
    assert diag(mult(Q,comp(Z**2)))==[144,2304]


def carry_data(h):
    P=f(2,h)**2 * f(2,h-1)**2 * f(2,h-2)
    Q=f(3,h)**2 * f(3,h-1)**2
    d=f(2,1)-f(3,1)
    assert S.gcd(P,Q)==1
    assert S.degree(P*Q,Z)==2*2**h+2*2**(h-1)+2**(h-2)+2*3**h+2*3**(h-1)
    return P,Q,d


def test_depth2():
    P,Q,d=carry_data(2)
    A=mult(Q,comp(P))
    B=mult(P,comp(Q))
    vector=lambda g,n:S.Matrix([S.Poly(g,Z).nth(j) for j in range(n)])
    u=A.inv()*vector(d,A.rows)
    v=B.inv()*vector(-d,B.rows)
    L=lcm(*(int(z.q) for z in u))
    R=lcm(*(int(z.q) for z in v))
    assert L==R
    U=sum(a*Z**j for j,a in enumerate(u))
    V=sum(a*Z**j for j,a in enumerate(v))
    assert S.rem(Q*U-d,P,Z)==0 and S.rem(P*V+d,Q,Z)==0
    assert vp(L,2)==19 and vp(L,3)==4
    assert vp(Q.subs(Z,0),2)==16 and vp(d.subs(Z,0),2)==1
    D=comp(d)
    A0=mult(P,D).row_join(mult(Q,D))
    assert diag(A0)==[1,1,4624]
    # Determinantal divisors independently from Smith.
    for k,expected in [(1,1),(2,1),(3,4624)]:
        values=[int(A0.extract(rs,cs).det()) for rs in combinations(range(3),k)
                for cs in combinations(range(6),k)]
        assert gcd(*values)==expected


def hensel3(r,k):
    mod=2**k
    x=0
    for j in range(1,k+1):
        m=2**j
        if (3-pow(3-x,3**r,m))%m:
            x+=2**(j-1)
        assert (3-pow(3-x,3**r,m))%m==0
    assert x%8==0 and 0<=x<mod
    return x


def local_high(h,bits=48):
    m=2**bits
    a,b=hensel3(h,bits),hensel3(h-1,bits)
    H=S.Poly((Z-a)**2*(Z-b)**2,Z)
    hc=[int(H.nth(i))%m for i in range(4)]

    def add(x,z):
        return [(a+b)%m for a,b in zip(x,z)]

    def prod(x,z):
        t=[0]*7
        for i,a0 in enumerate(x):
            for j,b0 in enumerate(z):
                t[i+j]=(t[i+j]+a0*b0)%m
        for j in range(6,3,-1):
            for i,c in enumerate(hc):
                t[j-4+i]=(t[j-4+i]-t[j]*c)%m
        return t[:4]

    def power(x,n):
        r=[1,0,0,0]
        while n:
            if n&1:
                r=prod(r,x)
            n//=2
            if n:
                x=prod(x,x)
        return r

    roots=[add([2,0,0,0],[-x for x in power([2,-1,0,0],2**(h-j))])
           for j in (0,1,2)]
    P=prod(prod(power(roots[0],2),power(roots[1],2)),roots[2])
    delta=[22,-23,8,-1]
    mat=lambda x:S.Matrix.hstack(*(S.Matrix(prod(x,[int(i==j) for i in range(4)]))
                                   for j in range(4)))
    A=mat(P)
    assert vp(A.det(),2)<bits
    def ldet(B,k=4):
        return min(min(bits,vp(B.extract(rs,cs).det(),2))
                   for rs in combinations(range(4),k) for cs in combinations(range(B.cols),k))
    length=ldet(A)
    carry_length=ldet(A.row_join(S.Matrix(delta)))
    repaired=ldet(A.row_join(mat(delta)))
    ds=[0]+[ldet(A,k) for k in range(1,5)]
    inv=[ds[i+1]-ds[i] for i in range(4)]
    assert repaired==4
    if h==2:
        assert inv==[4,4,4,20] and length-carry_length==19
    elif h==3:
        assert inv==[4,4,6,6] and length-carry_length==6
    else:
        assert inv==[5,5,5,5] and length-carry_length==5


if __name__=="__main__":
    test_basic()
    print("degree 13 and cross-prime Smith (68,292500368); exact nested-cut quotients")
    test_depth2()
    print("depth-two carry denominator valuations (19,4); carried residual Smith 4624")
    hs=(2,3,4,5,6,7,8,12,24,48)
    for h in hs:
        local_high(h)
    print(f"{len(hs)} exact 2-adic modular certificates, including stable higher refinements")
