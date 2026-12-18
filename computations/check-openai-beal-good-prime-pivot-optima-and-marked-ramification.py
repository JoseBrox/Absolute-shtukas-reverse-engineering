"""Exact controls for isolated optimization and its genuine E9 labels."""
from fractions import Fraction as F
from itertools import product
from math import prod

import sympy as S


def nth_interval(r, k, den=10**22):
    assert r >= 0
    lo, hi = 0, den
    cmp = lambda n: n**k*r.denominator <= den**k*r.numerator
    while cmp(hi):
        hi *= 2
    while hi-lo > 1:
        n = (lo+hi)//2
        if cmp(n):
            lo = n
        else:
            hi = n
    return F(lo,den), F(hi,den)


def sqrt_bounds(dl, dh):
    return nth_interval(dl,2)[0], nth_interval(dh,2)[1]


def check_pivots():
    count = 0
    for c0, d0, x0 in product(range(1,21), range(-5,24), range(0,29)):
        c,d,x = F(c0,4), F(d0,5), F(x0,3)
        m0 = min(x/2,c-x/2)
        m1 = min(x/2,d-x/2) if x <= c else min(c-x/2,d+x/2-c)
        assert m0+m1 == min(x,d,2*c-x) == min(x,min(d,c),2*c-x)
        count += 1
    return count


def check_optimizer():
    L0 = nth_interval(F(400,3),4)
    L1 = nth_interval(F(1200),4)
    E0 = nth_interval(F(3,4),8)
    E1 = nth_interval(F(1,12),8)
    assert F("3.3980") < L0[0] < L0[1] < F("3.3982")
    assert F("5.8856") < L1[0] < L1[1] < F("5.8858")
    vmin = 1/sqrt_bounds(*L0)[1]
    assert F(10,13)*(2*vmin-F(7,10)) > F(".296121")
    assert F(10,13)*(vmin-F(7,20)) > F(".1480605")
    assert F(40,13*49) < F(".09902")
    assert (E0[0]+E1[0]-1)/6 > F(".1162793")
    assert F(11,13) < L0[0]/4 and L0[1]/4 < F(6,7)  # m=13,14
    assert F(11,12) < 2*L0[0]/(L0[0]+4) < 2*L0[1]/(L0[1]+4) < F(23,25)
    assert F(2,3) < 4/L1[1] < 4/L1[0] < F(5,7)  # m=6,7
    u,L=S.symbols("rho L", positive=True)
    for v, test in (
        (S.sqrt(u/L), lambda v: u/(L*v*v)),
        (2/L, lambda v: 2/(L*v)),
        (2*u/L, lambda v: 2*u/(L*v)),
        (S.sqrt(u*(2-u)/L), lambda v: u*(2-u)/(L*v*v)),
    ):
        assert S.simplify(test(v)) == 1
    count = 0
    for m, eta, j in product(range(3,201), (0,1), (0,1)):
        c,rho = F(m,2), F(m-2*eta,m)
        low, high = (L0,L1)[j]
        if j == 0:
            if rho < low/4:
                region = 0
            elif rho <= 2*low/(low+4):
                assert rho > high/4
                region = 2
            else:
                assert rho > 2*high/(high+4)
                region = 3
        else:
            if rho < 4/high:
                region = 0
            else:
                assert rho > 4/low
                region = 1
        if region == 0:
            vl,vh=sqrt_bounds(rho/high,rho/low)
            assert 0 < vl <= vh < F(1,2)
            assert 2 < 1/vh < 1/vl < 5
            assert 1 < rho/vh < rho/vl < 2
            assert (2-rho)/vh > 2
        elif region == 1:
            vl,vh=2/high,2/low
            assert 0 < vl < vh < F(1,2)
            assert 2 < 1/vh < 1/vl < 5 and rho/vh > 2
        elif region == 2:
            vl,vh=2*rho/high,2*rho/low
            assert F(1,2) < vl < vh
            assert 1 < rho/vh < rho/vl < 2 and (2-rho)/vh > 2
        else:
            vl,vh=sqrt_bounds(rho*(2-rho)/high,rho*(2-rho)/low)
            assert F(1,2) < vl <= vh
            assert 1 < rho/vh < rho/vl < 2
            assert 1 < (2-rho)/vh <= (2-rho)/vl < 2
        elo,ehi=(E0,E1)[j]
        qlo,qhi=nth_interval(F(m*m-eta*eta),2)
        wl,wh=elo*qlo/2,ehi*qhi/2
        assert 0 < wl < wh < F(m,2)
        assert 1 < (m-eta)/wh <= (m+eta)/wl < 4
        count += 1
    return count


def add(P,Q,p=None):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y=P; z,w=Q
    if x==z and (y+w==0 if p is None else (y+w)%p==0):
        return None
    a,b=(3*x*x,2*y) if x==z else (w-y,z-x)
    s=a/b if p is None else a*pow(b%p,-1,p)%p
    xx=s*s-x-z
    yy=s*(x-xx)-y
    return (xx,yy) if p is None else (xx%p,yy%p)


def mul(P,n,p=None):
    R=None
    while n:
        if n&1:
            R=add(R,P,p)
        n//=2
        if n:
            P=add(P,P,p)
    return R


def valuation(a,p):
    def iv(n):
        assert n
        v=0
        while n%p==0:
            n//=p; v+=1
        return v
    return iv(a.numerator)-iv(a.denominator)


def CRT(pairs):
    n=prod(q for a,q in pairs)
    x=sum(a*(n//q)*pow(n//q,-1,q) for a,q in pairs)%n
    assert all(x%q==a%q for a,q in pairs)
    return x,n


def check_slope_and_family():
    u,z=S.symbols("u z")
    slopes=S.rem((z-u)**6+(z**2-u)**6,z*z+z+1,z)
    assert S.expand(slopes-(u*u-2*u-2)*(u*u+4*u+1)*(2*u*u+2*u-1)) == 0
    assert all(slopes.subs(u,w)%19 for w in range(19))
    for p,b in [(73,81),(271,243),(919,972)]:
        counts=[0]*p
        for y in range(p):
            counts[y*y%p]+=1
        assert 1+sum(counts[(x**3-34992)%p] for x in range(p))==b
    Q=(F(73),F(595))
    for p,j,formal_depth in [(13,7,1),(19,7,1),(29,5,2)]:
        Qp=(73%p,595%p)
        assert all(mul(Qp,n,p) is not None for n in range(1,j))
        assert mul(Qp,j,p) is None
        x,y=mul(Q,j)
        assert y*y==x**3-34992
        assert valuation(-x/y,p)==formal_depth
    N0=2**7*3**16*73**4*271**4*919**4
    for L in range(1,42):
        k,modulus=CRT([(pow(7,-1,N0),N0),(13**(L-1),13**L),(1,19)])
        for k0 in (k,k+modulus,k+2*modulus):
            assert (7*k0-1)%N0==0
            assert valuation(F(k0),13)==L-1 and valuation(F(k0),19)==0
    return 41


if __name__ == "__main__":
    print(f"{check_pivots()} exact rational pivot models; {check_optimizer()} optimizer regimes")
    print(f"exact slope factorization (no rational residue at 19), 3 finite-field counts, 3 formal seeds including depth-two anomaly, {check_slope_and_family()} CRT depths")
