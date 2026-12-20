"""Integer bounds for the Gaussian volume obstruction in AP-006.9.

The scale is S. Functions ending in _lower give downward bounds. The
computation needs only a one-sided estimate of the entropy integral.
Run with python3 computations/check_ordinary_volume_obstruction.py.
"""
from fractions import Fraction
from itertools import combinations, permutations
from math import ceil, factorial, isqrt


S = 10**50
GRID = 4096


def atan_pair(q):
    """Bounds in rationals for arctan(1/q) by alternating sums."""
    low = sum(Fraction((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(40))
    return low, low + Fraction(1, 81*q**81)


a, b = atan_pair(5)
c, d = atan_pair(239)
PI_HI = 16*b - 4*c
assert 3 < 16*a - 4*d < PI_HI < Fraction(22, 7)
BASE = isqrt(S*S*PI_HI.denominator // (2*PI_HI.numerator))


def tail_upper(i):
    """Q(i/GRID) times S, upward, through the odd Taylor term 115."""
    # The degree-115 Taylor polynomial for exp(-u), u>=0, is below
    # exp(-u). Integrate termwise with u=x^2/2. Odd terms use a
    # positive magnitude rounded up; even terms are rounded down.
    lo = hi = S
    total = S
    for j in range(1, 116):
        den = 2*GRID*GRID*j
        lo = (lo*i*i)//den
        hi = (hi*i*i+den-1)//den
        if j % 2:
            total -= (hi+2*j)//(2*j+1)
        else:
            total += lo//(2*j+1)
    assert total >= 0
    return S//2 - (BASE*total*i)//(GRID*S)


def log_lower(num, den):
    """Lower bound on S log(num/den), 1 <= num/den <= 2."""
    assert den <= num <= 2*den
    z = ((num-den)*S)//(num+den)
    term = z
    out = 0
    for j in range(1, 42, 2):
        out += term//j
        term = (term*z*z)//(S*S)
    return 2*out


# With 0 <= z <= 1/3, the tail from z^43 is bounded by the geometric
# tail after dropping all denominators. Use a much looser allowance.
assert 2*10**19 < 3**43
# Add a full fixed-point rounding allowance as well. If a rounded-down
# term has error <= j/S, multiplying by z^2 and flooring gives error
# at most (j+2)/S. Division and summation cost < 200/S.
LOG2_HI = log_lower(2, 1) + S//10**18 + 200


def neg_log_upper(x):
    """Upper bound on -S log(x/S), 0 < x <= S."""
    assert 0 < x <= S
    m = 0
    while x < S:
        x *= 2
        m += 1
    return m*LOG2_HI - log_lower(x, S)


def entropy_upper(x):
    return (x*neg_log_upper(x)+(S-x)*neg_log_upper(S-x)+S-1)//S


def determinant(columns):
    n = len(columns)
    result = 0
    for p in permutations(range(n)):
        term = 1
        for j in range(n):
            term *= columns[j][p[j]]
            for i in range(j):
                if p[i] > p[j]:
                    term = -term
        result += term
    return result


def check_matrix():
    # The repeated line, the raw index six and the mixed full columns.
    e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    v = (1, 0, 1)
    columns = [e1, e2, e3, v, e2, e3]
    assert abs(determinant([e1, e2, v])) == 1
    assert abs(determinant([(0, 0, 6), v, e2])) == 6
    bases = []
    for selection in combinations(range(6), 3):
        value = abs(determinant([columns[i] for i in selection]))
        if value and 3 in selection and 5 not in selection:
            assert value == 1
            bases.append(selection)
    assert len(bases) == 4
    assert [sum(i in b for b in bases) for i in range(6)] == [2, 2, 2, 4, 2, 0]

    def product(a, b):
        return tuple(x*y for x in a for y in b)

    line = (1, 0)
    unit = (0, 1)
    chosen = [product(e1, line), product(e2, line), product(e3, (1, 6)),
              product(v, line), product(v, unit), product(e2, unit)]
    assert abs(determinant(chosen)) == 6
    print("Ordered example: index 6, four contributing unit minors")


def check():
    check_matrix()
    # The integrand H(Q(t)) is decreasing on the positive half-line.
    # For t>=6 use Q(t)<=exp(-t^2/2) and H(u)<=u(1-log u).
    # Thus the tail is <= (6/2+3/(2*6)) exp(-18) < 10^-7.
    assert sum(Fraction(18**i, 1) / factorial(i) for i in range(35)) > 32500000
    total = 0
    previous = S
    for i in range(6*GRID):
        x = tail_upper(i)
        assert 0 < x <= S//2 and x < previous
        previous = x
        total += entropy_upper(x)
    integral_hi = Fraction(total, GRID*S) + Fraction(1, 10**7)
    assert integral_hi < Fraction(9034, 10000)
    print("C upper, rounded up to 10^-8:", ceil(integral_hi*10**8), "/ 10^8")
    for m, signed, positive, matrices in [(3, 248, 496, 1445), (5, 93, 186, 542),
                                          (9, 62, 124, 362)]:
        cost_lo = Fraction(log_lower(2*(m-1), m), 2*S)
        threshold_hi = 2*PI_HI*integral_hi**2/cost_lo**2
        assert threshold_hi < signed
        assert 2*threshold_hi < positive
        # (1+sqrt(2))^2 = 3+2sqrt(2) < 3+2*141422/100000.
        assert 141422**2 > 2*100000**2
        assert (3+2*Fraction(141422, 100000))*threshold_hi < matrices
        print(m, "directions: sufficient blocks", signed, "signed,", positive,
              "positive,", matrices, "positive ordered matrix")


if __name__ == "__main__":
    check()
