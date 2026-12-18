"""Exact elementary controls for shape bounds and marked elliptic data."""
from fractions import Fraction as F
from math import gcd


Z = F(1, 24)
D = F(".00720")
G = F(".10729")
DELTA = G - F(1, 12)
ALPHA = F(1933, 4680)
GAMMA = F(4362877, 5850000)


def check_lp():
    assert GAMMA == (2*DELTA+(Z-D)*ALPHA)/(2*Z)
    U0 = (2*DELTA-(Z+D)*GAMMA)/(Z-D)
    U1 = 1 - (3*DELTA-(2*Z+D)*GAMMA)/G
    assert U0 == GAMMA-ALPHA == F(1946627, 5850000)
    assert U1 == F(4516445983, 4707348750)
    assert 0 < U0 < F(1,2) < U1 < 1
    assert GAMMA > ALPHA and GAMMA > DELTA / Z
    assert 2*DELTA/(Z+D) < 1 and 3*DELTA/(2*Z+D) < 1
    assert 2*DELTA-(Z-D) > 0
    assert 3*(Z+D)/(2*DELTA) == F(21990,7187)
    assert 3*(Z+D)/(2*DELTA-(Z-D)/4) == F(43980,11789)
    assert (2*Z+D)/DELTA == F(27160,7187)
    us = [F(i,2048) for i in range(2049)] + [U0,U1]
    for u in us:
        K = DELTA-G*(1-u)
        A = (2*DELTA-(Z-D)*u)/(Z+D)
        B = (2*DELTA+K)/(2*Z+D)
        T = max(GAMMA,A,B)
        x = max(F(0), T-2, (2*DELTA-(Z+D)*T)/(Z-D))
        y = (T-x)/2
        assert 0 <= x <= u and 0 <= y <= 1
        assert 2*y >= ALPHA and 2*(Z+D)*y+2*Z*x >= 2*DELTA
        assert 2*Z*y+D*x >= K and x+2*y == T
        # Original asymmetric D inequalities in the symmetric extremizer.
        assert F(".02210")*y+F(".00910")*y >= F(".17311")-F(1,6)
        expected = A if u < U0 else B if u > U1 else GAMMA
        assert T == expected
    return len(us)


def nth_interval(r, k, den=10**24):
    assert r >= 0
    lo, hi = 0, den
    cmp = lambda n: n**k * r.denominator <= r.numerator * den**k
    while cmp(hi):
        hi *= 2
    while hi-lo > 1:
        m = (hi+lo)//2
        if cmp(m):
            lo = m
        else:
            hi = m
    return F(lo,den), F(hi,den)


def log_interval(r, terms=28):
    assert r > 0
    if r < 1:
        lo, hi = log_interval(1/r, terms)
        return -hi, -lo

    def core(t):
        q = (t-1)/(t+1)
        total = 2*sum(q**(2*j+1)/(2*j+1) for j in range(terms))
        return total, total+2*q**(2*terms+1)/((2*terms+1)*(1-q*q))

    k = 0
    while r > 2:
        r /= 2
        k += 1
    clo, chi = core(r)
    l2, h2 = core(F(2))
    return clo+k*l2, chi+k*h2


def nondominant_upper(a):
    vmin, vmax = nth_interval(1-a, 4)
    _, L0 = nth_interval(1+vmax*vmax, 3)
    _, M0 = nth_interval((1+vmax)**2, 3)
    _, M1 = nth_interval((1-vmin)**2, 3)
    _, l = log_interval(2*L0*(M0+M1))
    return l/4


def arch_parameter(a):
    vlo, vhi = nth_interval(1-a, 4)
    hlo, _ = nth_interval((1-vhi)/(1+vhi), 3)
    _, hhi = nth_interval((1-vlo)/(1+vlo), 3)
    return hlo/(1+hlo*hlo), hhi/(1+hhi*hhi)


def largest_upper(a):
    _, hl = nth_interval(a, 2)
    _, hr = nth_interval(1-a, 2)
    q = 2*(hl+hr)
    lo, hi = F(1), F(4)
    assert lo**3-3*lo-q < 0 < hi**3-3*hi-q
    for k in range(84):
        m = (lo+hi)/2
        if m**3-3*m-q > 0:
            hi = m
        else:
            lo = m
    _, l = log_interval(hi)
    return l/2


def check_balanced():
    alo, ahi = arch_parameter(F(1,5))
    blo, bhi = arch_parameter(F(4,5))
    assert 4*ahi*ahi+ahi-1 < 0 < 4*blo*blo+blo-1
    assert nondominant_upper(F(1,5)) < F(".359464")
    assert nondominant_upper(F(4,5)) < F(".362658")
    assert largest_upper(F(1,5)) < F(".364351")
    assert largest_upper(F(1,2)) < F(".368")
    _, upper_env = log_interval((107+51*F("4.123106"))/4)
    assert F("4.123106")**2 > 17 and upper_env/12 < F(".364458")
    source_budget = 3*F(".31050")-F(".0945")
    log2lo, _ = log_interval(F(2))
    checks = [(F(".359464")+F(".362658")+F(".364351"), F(5,36)),
              (2*F(".364458")+F(".368"), F(4,25))]
    for height_arch, min_product in checks:
        lglo, _ = log_interval(min_product)
        assert height_arch+source_budget-G*lglo < 43*3*DELTA*log2lo
    return len(checks)


def valuation(q, p):
    def integ(n):
        n = abs(n)
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v
    return integ(q.numerator)-integ(q.denominator)


def check_curve():
    X, Y = F(73), F(595)
    assert Y*Y == X**3-34992
    x, y = (Y+324)/(6*X), (Y-324)/(6*X)
    assert (x,y) == (F(919,438), F(271,438))
    assert x**3-y**3 == 9
    assert 108/(x-y) == X and 324*(x+y)/(x-y) == Y
    m,n,h = 919,271,438
    assert m**3 == n**3+9*h**3 and gcd(m,n,h) == 1
    for p, expected in [(2,(0,0,1)),(3,(0,0,1)),(73,(0,0,1)),
                        (271,(0,1,0)),(919,(1,0,0)),(5,(0,0,0))]:
        vx, vy = valuation(x,p), valuation(y,p)
        vh = max(0,-vx,-vy)
        assert (vh+vx, vh+vy, vh) == expected
    for j in range(7):
        assert valuation(X,2) == -2*j and Y*Y == X**3-34992
        slope = 3*X*X/(2*Y)
        Xnew = slope*slope-2*X
        Ynew = slope*(X-Xnew)-Y
        X,Y = Xnew,Ynew
    return 7


if __name__ == "__main__":
    print(f"{check_lp()} exact LP extremizers including both transition points")
    print(f"{check_balanced()} exact archimedean interval regions certify M < 2^43 P^(27160/7187)")
    print(f"marked primitive source point with five orders checked; {check_curve()} exact doubling valuations")
