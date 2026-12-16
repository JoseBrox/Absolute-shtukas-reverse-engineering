"""CP-119. Python 3.12.16 standard library. Run with assertions enabled."""
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial as fac


def atan(k, n):
    return sum(Q((-1)**i, (2*i+1)*k**(2*i+1)) for i in range(n+1))


pi0 = 16*atan(5, 17)-4*atan(239, 8)
pi1 = 16*atan(5, 18)-4*atan(239, 7)
lo, hi = Q("0.39894228040143"), Q("0.39894228040144")
assert 2*pi1*lo**2 < 1 < 2*pi0*hi**2


def integral(x, n):
    return sum(x*(-x*x/2)**j/((2*j+1)*fac(j)) for j in range(n+1))


def expneg(x, n):
    # Even n upper, odd n lower, for every x >= 0.
    assert x >= 0
    return sum((-x)**j/fac(j) for j in range(n+1))


def log_upper(p):
    t = Q(p-1, p+1)
    return 2*(sum(t**(2*i+1)/(2*i+1) for i in range(25)) +
              t**51/(51*(1-t*t)))


a0, a1 = Q("0.43072729929"), Q("0.43072729930")
assert hi*integral(a0, 20) < Q(1, 6) < lo*integral(a1, 21)


def primary():
    r, d = Q("0.95406"), Q("0.29961")
    assert Q(2, 3)/log_upper(2) > Q("0.98071")**2
    assert 1/log_upper(3) > max(r*r, 1-d*d)
    b = Q("3.05")
    x, t = 3*b, (r*b-a1)/d
    L = lo*expneg(x*x/128, 19)**64*x/(1+x*x)
    U = hi**2*expneg((b*b+t*t)/128, 20)**64/(t*(b+r*t/d))
    assert L-3*U > Q(3, 10**21)
    # Right endpoint upper sums in the angle formula. Values of the
    # exponent larger than 10 are replaced by 10 for the upper bound.
    b, angle, n = Q("0.528"), Q("0.197"), 512
    assert 1-angle**2/2+angle**4/24 < Q("0.98071")
    total = 0
    for j in range(1, n+1):
        t = angle*j/n
        z = (b*(1-t*t/2)-a1)/t
        assert z > 0
        total += expneg(min(10, (b*b+z*z)/2)/8, 14)**8
    L = Q(1, 2)-hi*integral(3*b, 24)
    assert L-3*angle*total/(2*pi0*n) > Q("0.014")
    print("All-depth harmonic lower bounds at 2 and 3 passed")


def interval(a, b, places):
    return (a*10**places).__floor__(), (b*10**places).__ceil__()


@cache
def rect(i, j):
    return Q(3**(i+j+2), (i+1)*(j+1))


@cache
def tri(i, j, side):
    # Integral of x^i y^j (side-x-y)^2 on the lower triangle.
    return Q(2*fac(i)*fac(j)*side**(i+j+4), fac(i+j+4))


def reflected(i, j, side, both):
    return sum(comb(i, u)*comb(j, v)*3**(i+j-u-v)*(-1)**(u+(v if both else 0))
               * tri(u, v, side) for u in range(i+1)
               for v in (range(j+1) if both else [j]))


def area(i, j):
    # Integral of X^i Y^j times XY C_1(X,Y) on [0,3]^2.
    whole = (rect(i+2, j)+rect(i, j+2)+rect(i, j)+2*rect(i+1, j+1)
             -2*rect(i+1, j)-2*rect(i, j+1))
    return rect(i+1, j+1)-Q(3, 8)*(whole-tri(i, j, 1)
            -reflected(i, j, 2, False)-reflected(j, i, 2, False)
            -reflected(i, j, 1, True))


def rational_share():
    lower = upper = 0
    for k in range(25):
        moment = sum(comb(k, j)*area(2*j+1, 2*(k-j)+1) for j in range(k+1))
        assert moment > 0
        if k <= 23:
            lower += moment*(-a1*a1)**k/fac(k)
        upper += moment*(-a0*a0)**k/fac(k)
    lower *= 16*a0**6/pi1
    upper *= 16*a1**6/pi0
    reslo = Q(1, 2)-hi*integral(3*a1, 24)
    reshi = Q(1, 2)-lo*integral(3*a0, 23)
    assert Q("0.0624") < lower < upper < Q("0.0625")
    assert Q("0.0981") < reslo < reshi < Q("0.0983")
    assert Q("0.63") < lower/reshi < upper/reslo < Q("0.64")
    assert reslo-upper > Q("0.0357")
    print("Outward bounds in millionths for rational, binary, difference, share")
    print(interval(lower, upper, 6), interval(reslo, reshi, 6),
          interval(reslo-upper, reshi-lower, 6), interval(lower/reshi, upper/reslo, 6))


def inverse(p, size):
    # Direct triangular inversion using all signed lower digits.
    rows = {}
    totals = [0]*(size+1)
    for n in range(1, size+1):
        q, a, shifts = n, 1, [0]
        while q >= p:
            q, r = divmod(q, p)
            if r:
                shifts = [s+e*r*a for s in shifts for e in (-1, 1)]
            a *= p
        row = {n: 1}
        for s in shifts:
            if q*a+s < n:
                for j, c in rows[q*a+s].items():
                    row[j] = row.get(j, 0)-c
        rows[n] = {j: c for j, c in row.items() if c}
        for j, c in rows[n].items():
            totals[j] += c
            assert totals[j] in (0, 1)


def rank(cols, p):
    pivots = {}
    for v in cols:
        v = list(v)
        for i in range(len(v)):
            if not v[i] % p:
                continue
            if i not in pivots:
                inv = pow(v[i], -1, p)
                pivots[i] = [z*inv % p for z in v[i:]]
                break
            v[i:] = [(z-v[i]*w) % p for z, w in zip(v[i:], pivots[i])]
    return len(pivots)


def sections(d, e, m, p):
    rows = [(i, j) for i in range(d+1) for j in range(e+1)
            if min(2*i+j, 2*(d-i)+e-j) >= m]
    return len(rows)-rank(([comb(i, k)*comb(j, l) for i, j in rows]
            for k in range(d+1) for l in range(e+1) if 2*k+l < m), p)


def controls():
    count = 0
    for p in (3, 5, 101):
        for d in range(10):
            for e in range(10):
                for m in range(1, 10):
                    H = sections(d, e, m, p)
                    if min(3*d+e-3*m, 4*d+3*e-6*m) < 0:
                        assert H == 0
                    elif m > e:
                        assert H == sections(d-3, e, m-2, p)
                    elif m > 2*d:
                        assert H == sections(d, e-3, m-1, p)
                    elif 5*m > 4*d+2*e:
                        assert H == sections(d-3, e-6, m-5, p)
                    elif m % 2 == 0:
                        assert H == (d+1)*(e+1)-3*(m//2)*(m//2+1)
                    else:
                        continue
                    count += 1
    assert sections(1, 2, 2, 2) == 1 and sections(1, 2, 2, 3) == 0
    print("Box checks on forced factors, emptiness and reduced even orders", count)


if __name__ == "__main__":
    assert __debug__
    for p in (2, 3, 5, 7, 11, 17):
        inverse(p, 512)
    print("Character inverse prefix sums at 6 primes through index 512 passed")
    controls()
    primary()
    rational_share()
