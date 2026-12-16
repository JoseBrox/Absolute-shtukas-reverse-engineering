"""CP-115 exact certificate. Python 3.12.16 standard library, assertions enabled."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import factorial

zero = Q(0)
one = Q(1)
half = Q(1, 2)
K = Q(39, 2)
C = Q(9, 4)
lo = Q("0.39894228040")
hi = Q("0.39894228041")


def normalizer():
    def atan(q, n):
        return sum(Q((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n+1))
    # Machin's identity, alternating bounds
    pi0 = 16*atan(5, 11)-4*atan(239, 4)
    pi1 = 16*atan(5, 12)-4*atan(239, 3)
    assert 2*pi1*lo**2 < 1 < 2*pi0*hi**2


@cache
def gaussian(x):
    """Enclose the upper tail and density by Taylor's signed remainders."""
    assert isinstance(x, Q) and 0 <= x <= 4
    term = one
    integral = density = zero
    for i in range(55):
        integral += term*x/(2*i+1)
        density += term
        if i == 53:
            il, dl = integral, density
        term *= -x*x/(2*(i+1))
    assert 0 < dl <= density and 0 <= il <= integral
    return half-hi*integral, half-lo*il, lo*dl, hi*density


@cache
def quantile(u):
    assert 0 < u <= half
    if u == half:
        return zero, zero
    a, b = zero, Q(4)
    assert gaussian(b)[1] < u
    for _ in range(24):
        x = (a+b)/2
        l, h = gaussian(x)[:2]
        if h < u:
            b = x
        elif l > u:
            a = x
        else:
            assert gaussian(x-Q(1, 10**6))[0] > u > gaussian(x+Q(1, 10**6))[1]
            return x-Q(1, 10**6), x+Q(1, 10**6)
    return a, b


@cache
def neglog(p):
    assert 0 < p <= 1
    r = (1-p)/(1+p)
    # Positive series in r with a geometric tail.
    n = 110
    a = 2*sum(r**(2*i+1)/(2*i+1) for i in range(n))
    return a, a+2*r**(2*n+1)/((2*n+1)*(1-r*r))


def H(p):
    return [p*a+(1-p)*b for a, b in zip(neglog(p), neglog(1-p))]


def central():
    x, y = quantile(Q(1, 3))
    assert Q(".43072") < x < y < Q(".43074")
    l2, h2 = neglog(half)
    l0, h0 = H(Q(1, 3))
    pl, ph = gaussian(y)[2], gaussian(x)[3]
    dl, dh = l2-C/pl, h2-C/ph
    assert C*x*Q(2, 9) > ph**2
    assert h0+dh/6+C*y < l2
    assert Q("-5.50") < dl <= dh < Q("-5.49")
    f0, f1 = gaussian(3*y)[0], gaussian(3*x)[1]
    assert f1 < Q(".1") and 10*H(Q(".1"))[0] > Q("3.25")
    assert Q("19.45")*f1 < 3*l0 and 3*h0 < K*f0
    assert 3*l0-K*f1 > -Q(".0044")
    assert gaussian(half)[1]-3*gaussian(Q(1, 6))[0]+1 < Q(".008")
    assert gaussian(half)[0] > Q(".30") and 3*H(Q(".30"))[0] > K*Q(".008")
    assert 6*l2*gaussian(Q(".6"))[0] > K*gaussian(Q("1.8"))[1]
    def margin(s):
        return 3*l0-C*(s-3*x)-K*gaussian(s)[1]
    assert min(margin(Q("1.32")), margin(Q("1.8"))) > 0
    assert C+(K+dl)*pl-K*gaussian(half)[3] > Q(".45")
    assert Q(".45")*(3*x-Q("1.26")) > Q(".0044")
    assert 2*gaussian(Q(".25"))[0]+gaussian(Q(".82"))[0] > Q("1.008")
    assert margin(Q("1.26")) > -Q(".05") and K*gaussian(Q("1.32"))[2] > C
    assert (K+dl)*Q(".008") > Q(".05")
    print("central inequalities and tangent certified, old ratio in (19.45,19.5)")


def outer():
    assert 8*H(Q(".2"))[0] > K*Q(".2")
    assert 4*neglog(half)[0] > K*Q(".15")*Q(".85")
    ratios = []
    for i in range(4, 10):
        for j in range(3, 10):
            p, y = Q(i, 20), Q(j, 20)
            q, z = Q(i+1, 20), Q(j+1, 20)
            s = quantile(q*z)[0]+quantile(q*(1-z))[0]-quantile(q)[1]
            den = gaussian(s)[1]
            num = H(p)[0]+H(p*y)[0]+H(p*(1-y))[0]
            assert num > K*den
            ratios.append(num/den)
    print(len(ratios), "outer rectangles, minimum ratio bounded below by",
          int(min(ratios)*100), "/ 100")


def improvements():
    # lambda = 2 sqrt(2)-8/3 and v = (4-lambda)/3.
    a, b = Q("1.41421"), Q("1.41422")
    assert a*a < 2 < b*b
    assert Q(".16") < 2*a-Q(8, 3) < 2*b-Q(8, 3) < Q(".17")
    assert (4-Q(".16"))/3 == Q("1.28")
    assert Q("1.32")**2 < Q("1.33")**2*(1-Q(".17")*Q(".02"))
    assert Q("1.28")*Q(".02") == Q(".16")**2
    gain = Q("1.26")*Q(".16")*Q(".02")*gaussian(Q("1.33"))[2]/2
    assert Q(".989")**2 < Q(".98")
    err = 3*Q(".16")*gaussian(Q("3.125"))[3]*hi/(Q("3.125")**2*Q(".989"))
    assert gain > Q(".00033") and err < Q(".000061")
    assert K*(gain-err) > Q(".0044")
    assert 3**2 > Q("3.059")**2*(1-Q(".16")*Q(".24"))
    assert Q("1.28")*Q(".24") < Q(".555")**2 and Q("3.6")*Q(".555") < 2
    assert Q(".87")**2 < Q(".76")
    cost = gaussian(Q("3.059"))[1]+3*Q(".555")*gaussian(Q("3.6"))[3]*hi/(Q("3.6")**2*Q(".87"))
    assert gaussian(Q(3))[0] > Q(".00134")
    assert cost < Q(".00116") < 3*Q(".437")/1130
    assert gaussian(one)[0] > Q(".1586") and H(Q(".1586"))[0] > Q(".437")
    assert Q(".00116")*282*Q(4, 3) < Q(".437")
    for x, bound in [(K, 294000000), (Q("3.25"), 25)]:
        assert sum(x**i/factorial(i) for i in range(100)) > bound
    print("strict correction and price ranges certified, including log M = 1130 and 282")


def det(A):
    if not A:
        return 1
    return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in A[1:]])
               for i, v in enumerate(A[0]) if v)


def integral_rank(columns):
    # Every detected rank has a unit minor, including in characteristic two.
    for k in range(min(4, len(columns)), 0, -1):
        for cols in combinations(columns, k):
            for rows in combinations(range(4), k):
                d = det([[col[r] for col in cols] for r in rows])
                if d:
                    assert abs(d) == 1
                    return k
    return 0


def score_tests():
    eye = [[int(i == j) for j in range(4)] for i in range(4)]
    D = [eye[0], eye[3], [0, 1, 1, 0], eye[1]]
    third = [[1]*4, [0, 1, 0, 1], [0, 0, 1, 1], eye[3]]
    data = []
    for mark in [eye, eye[::-1], third]:
        table = [[i+j-integral_rank(D[:i]+mark[:j]) for j in range(5)] for i in range(5)]
        data.append([next(j for j in range(1, 5) if table[i][j] > table[i-1][j])
                     for i in range(1, 5)])
    assert data == [[1, 4, 3, 2], [4, 1, 3, 2], [4, 3, 1, 2]]
    for A in range(2, 23):
        for B in range(1, A):
            values = [A+B, A-B, B-A, -A-B]
            sums = [sum(values[i-1] for i in row) for row in zip(*data)]
            assert sum(sums) == 0
            assert sum(t*t for t in sums) == 4*(A*A+B*B-2*(A-B)*(2*B-A))
    print("three simultaneous quotient tables certified by unit minors and 231 variance checks")


if __name__ == "__main__":
    assert __debug__
    score_tests()
    normalizer()
    central()
    outer()
    improvements()
