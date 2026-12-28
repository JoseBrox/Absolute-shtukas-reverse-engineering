"""Supporting verification for CP-117, inequality (9): how far can the constant 24 be pushed?

Standard library only (fractions). Exact rational arithmetic throughout; no floating point in any decision
(floats appear only inside printed diagnostics). Nothing in computations/CP-117/ is imported or modified.

Part A re-implements the certificate of computations/CP-117/check.py::certify with the constant as a parameter K
        (same bounds, same rounding, same bisection), and reports for each K whether it closes.
Part B gives two-sided rational enclosures of C(F(a0), 0) and G(a0) at one rational point a0 and exhibits K* with
        K* G(a0) > C(F(a0), 0) proved, so that (9) with K* in place of 24 is false.

Usage:  python3 sharpness.py            (all parts, exit code 0 only if every control behaves as stated)
"""
import sys
import time
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

ZERO, ONE, HALF = Q(0), Q(1), Q(1, 2)
PHI_LO = Q("0.39894228040")      # below 1/sqrt(2 pi)
PHI_HI = Q("0.39894228041")      # above 1/sqrt(2 pi)


def check_normaliser():
    """2 pi PHI_LO^2 < 1 < 2 pi PHI_HI^2, with pi enclosed by Machin's formula (alternating partial sums)."""
    def atan_inv(q, n):
        return sum(Q((-1) ** i, (2 * i + 1) * q ** (2 * i + 1)) for i in range(n + 1))
    pi_low = 16 * atan_inv(5, 11) - 4 * atan_inv(239, 4)     # 16 atan(1/5) from below, 4 atan(1/239) from above
    pi_high = 16 * atan_inv(5, 12) - 4 * atan_inv(239, 3)
    assert pi_low < pi_high
    assert 2 * pi_high * PHI_LO ** 2 < 1 < 2 * pi_low * PHI_HI ** 2


# ---------------------------------------------------------------- Part A: the certificate of check.py, constant K

@lru_cache(maxsize=None)
def tail_A(x):
    """(lower, upper) bounds of the normal upper tail F(x), as in check.py: Taylor to 55 terms on [0, 4], 7 digits."""
    xx = min(x, Q(4))
    term, integral, il = ONE, ZERO, None
    for i in range(55):
        integral += term * xx / (2 * i + 1)
        if i == 53:
            il = integral
        term *= -xx * xx / (2 * (i + 1))
    assert 0 <= il <= integral
    low, high = HALF - PHI_HI * integral, HALF - PHI_LO * il
    d = 10 ** 7
    return (Q(int(low * d), d) if x <= 4 else ZERO), Q(int(high * d) + 1, d)


@lru_cache(maxsize=None)
def nlog_A(x):
    """Lower bound of -log x on (0, 1]: 22 terms of 2 atanh((1-x)/(1+x)), rounded down to 8 digits."""
    assert 0 < x <= 1
    r = (1 - x) / (1 + x)
    s, total = r, ZERO
    for j in range(22):
        total += s / (2 * j + 1)
        s *= r * r
    return Q(int(2 * total * 10 ** 8), 10 ** 8)


def H_A(x):
    return x * nlog_A(x) + (1 - x) * nlog_A(1 - x) if 0 < x < 1 else ZERO


@lru_cache(maxsize=None)
def price_A(x):
    return 2 * H_A(x) + 2 * nlog_A(HALF) + (1 - x) * H_A(HALF / (1 - x))


class Exhausted(Exception):
    pass


def interval_A(K, x, y):
    ul, uh = tail_A(y)[0], min(HALF, tail_A(x)[1])
    lower = min(price_A(ul), price_A(uh))
    g = min(HALF - ul, uh)
    if x >= Q(1, 10) and y <= 2:
        s = ZERO
        for j in range(2, 42, 2):
            s += 2 * (tail_A(y * j)[0] - tail_A(x * (j + 1))[1])
            g = min(g, uh - s)
            if j * x >= 4:
                break
    if lower >= K * g:
        return 1
    if y - x < Q(1, 10 ** 6):
        raise Exhausted((x, y, lower, g))
    mid = (x + y) / 2
    return interval_A(K, x, mid) + interval_A(K, mid, y)


def certify_A(K):
    """Returns (closed?, intervals or failure record, outer tail ok?)."""
    outer = K * tail_A(Q(2))[1] < 2 * nlog_A(HALF)
    try:
        n = interval_A(K, ZERO, Q(1, 10)) + interval_A(K, Q(1, 10), Q(2))
        return True, n, outer
    except Exhausted as e:
        return False, e.args[0], outer


def exp_lower(K, terms=48):
    """Rational lower bound of e^K: partial sum of the exponential series (all terms positive)."""
    return sum(K ** i / factorial(i) for i in range(terms))


def exp_bounds(K, terms=128):
    """Enclose e^K; successive terms after the first omitted one have ratio at most K/(terms + 1)."""
    assert 0 < K < terms + 1
    lower = exp_lower(K, terms)
    remainder = K ** terms / factorial(terms) / (1 - K / (terms + 1))
    return lower, lower + remainder


# ---------------------------------------------------------------- Part B: two-sided bounds at one point

def tail_B(x):
    """(lower, upper) of F(x) for any rational x >= 0. The Taylor series of int_0^x exp(-t^2/2) dt alternates, and its
    terms decrease in absolute value from index i >= x^2/2 on; so with N odd and N + 1 >= x^2/2 the integral lies
    between the partial sum S_N (last term negative) and S_N + t_(N+1). N is taken near 3 x^2 + 60 so that t_(N+1) is
    negligible; the width actually obtained is printed and tested, not assumed."""
    N = int(3 * x * x) + 60
    if N % 2 == 0:
        N += 1
    assert N + 1 >= x * x / 2
    term, s = ONE, ZERO
    for i in range(N + 1):
        s += term * x / (2 * i + 1)
        term *= -x * x / (2 * (i + 1))
    nxt = term * x / (2 * (N + 1) + 1)
    assert nxt >= 0
    return max(ZERO, HALF - PHI_HI * (s + nxt)), HALF - PHI_LO * s


def nlog_B(x, J=60):
    """(lower, upper) of -log x on (0, 1]: -log x = 2 sum_{j>=0} r^(2j+1)/(2j+1), r = (1-x)/(1+x) in [0, 1); the
    remainder after J terms is at most 2 r^(2J+1) / ((2J+1)(1 - r^2))."""
    assert 0 < x <= 1
    r = (1 - x) / (1 + x)
    s, total = r, ZERO
    for j in range(J):
        total += s / (2 * j + 1)
        s *= r * r
    return 2 * total, 2 * total + 2 * s / ((2 * J + 1) * (1 - r * r))


def H_B(x):
    """(lower, upper) of the binary entropy with natural logarithms, 0 < x < 1."""
    a, b = nlog_B(x), nlog_B(1 - x)
    return x * a[0] + (1 - x) * b[0], x * a[1] + (1 - x) * b[1]


def point_B(a0, J_even=6):
    """Enclosures of u = F(a0), G(a0) and C(u, 0)."""
    ul, uh = tail_B(a0)
    assert 0 < ul <= uh < HALF
    # R = 2 sum_{j>=2} (-1)^j F(j a0): alternating, terms decreasing to 0, first term positive. A partial sum ending on an
    # even index is an upper bound, one ending on an odd index a lower bound.
    r_up = sum(2 * (tail_B(j * a0)[1] if j % 2 == 0 else -tail_B(j * a0)[0]) for j in range(2, J_even + 1))
    r_lo = sum(2 * (tail_B(j * a0)[0] if j % 2 == 0 else -tail_B(j * a0)[1]) for j in range(2, J_even + 2))
    assert r_lo <= r_up
    g_lo = min(HALF - uh, ul - r_up)
    g_up = min(HALF - ul, uh - r_lo)
    # C(u, 0) = 2 H(u) + 2 log 2 + (1 - u) H(v), v = 1/(2(1 - u)). For u in [ul, uh] with uh < 1/2: H(u) increases with u;
    # v lies in (1/2, 1) and increases with u, so H(v) decreases with u; 1 - u decreases with u.
    vl, vh = HALF / (1 - ul), HALF / (1 - uh)
    assert HALF < vl <= vh < 1
    log2 = nlog_B(HALF)
    c_up = 2 * H_B(uh)[1] + 2 * log2[1] + (1 - ul) * H_B(vl)[1]
    c_lo = 2 * H_B(ul)[0] + 2 * log2[0] + (1 - uh) * H_B(vh)[0]
    assert c_lo <= c_up and g_lo <= g_up
    return dict(u=(ul, uh), R=(r_lo, r_up), G=(g_lo, g_up), C=(c_lo, c_up))


def down(q, digits=15):
    d = 10 ** digits
    return Q(q.numerator * d // q.denominator, d)


def up(q, digits=15):
    d = 10 ** digits
    return Q(-((-q.numerator * d) // q.denominator), d)


def dec(q, digits=15):
    q = Q(q)
    s = "-" if q < 0 else ""
    n = abs(q.numerator) * 10 ** digits // q.denominator
    return f"{s}{n // 10 ** digits}.{n % 10 ** digits:0{digits}d}"


# ---------------------------------------------------------------- main

def main():
    ok = True
    print("Python", sys.version.split()[0])
    check_normaliser()
    print("normaliser: 2 pi lo^2 < 1 < 2 pi hi^2 checked with Machin's formula")

    print("\n== Part A. The certificate of check.py with K in place of 24 ==")
    print("K        result   intervals  seconds  detail")
    results = {}
    for k in ("24", "24.1", "24.2", "24.21", "24.22", "24.23", "24.24", "24.25", "24.29", "24.30", "24.31", "30"):
        t = time.perf_counter()
        closed, info, outer = certify_A(Q(k))
        dt = time.perf_counter() - t
        results[k] = (closed and outer, info)
        if closed:
            print(f"{k:<8} {'closes' if outer else 'OUTER TAIL FAILS':<8} {info:<10} {dt:<8.2f}")
        else:
            x, y, lower, g = info
            print(f"{k:<8} {'fails':<8} {'-':<10} {dt:<8.2f} bisection exhausted on [{dec(x, 9)}, {dec(y, 9)}]: "
                  f"lower bound of C {dec(lower, 9)}, upper bound of G {dec(g, 9)}, quotient {dec(lower / g, 6)}")
    expected = {"24": 108, "24.1": 136, "24.2": 281, "24.21": 342, "24.22": 485}
    grid_ok = all(results[k] == (True, n) for k, n in expected.items()) and all(
        not v[0] and isinstance(v[1], tuple) for k, v in results.items() if k not in expected
    )
    best = Q("24.22")
    print(f"pinned grid: K = 24 closes on 108 intervals and K = {dec(best, 2)} on 485; "
          "all other sampled counts and failures match:", "PASS" if grid_ok else "FAIL")
    ok &= grid_ok
    e24 = exp_lower(Q(24))
    assert e24 > 26000000000
    print(f"48 terms of the exponential series: e^24 > {int(e24)}  (the line of check.py asserts > 26000000000)")
    exp_lo, exp_hi = exp_bounds(best)
    floor_exp = 33_007_478_699
    exp_ok = floor_exp < exp_lo <= exp_hi < floor_exp + 1
    print(f"128 terms plus rational remainder: {floor_exp} < e^({best}) < {floor_exp + 1}:",
          "PASS" if exp_ok else "FAIL")
    ok &= exp_ok

    print("\n== Part B. Two-sided bounds at one rational point ==")
    a0 = Q(933, 1000)
    p = point_B(a0)
    print(f"a0 = {a0} = {dec(a0, 3)}")
    widths = {}
    for name in ("u", "R", "G", "C"):
        lo_, hi_ = p[name]
        widths[name] = hi_ - lo_
        label = {"u": "u = F(a0)", "R": "R(a0)", "G": "G(a0)", "C": "C(u, 0)"}[name]
        print(f"{label:<10} in [{dec(down(lo_), 15)}, {dec(up(hi_), 15)}]   width <= {dec(up(hi_ - lo_, 15), 15)}")
    nonvac = all(w < Q(1, 10 ** 6) for w in widths.values())
    print("control (non-vacuity): every width is below 1e-6:", "PASS" if nonvac else "FAIL")
    ok &= nonvac
    g_lo, c_up = down(p["G"][0]), up(p["C"][1])
    g_up, c_lo = up(p["G"][1]), down(p["C"][0])
    assert g_lo <= p["G"][0] and c_up >= p["C"][1] and g_lo > 0
    ratio_lo, ratio_hi = down(c_lo / g_up, 9), up(c_up / g_lo, 9)
    print(f"C(u,0)/G(a0) lies in [{dec(ratio_lo, 9)}, {dec(ratio_hi, 9)}]")
    kstar = Q(-((-c_up / g_lo * 100) // 1), 100)
    if kstar * g_lo <= c_up:
        kstar += Q(1, 100)
    strict = kstar * g_lo > c_up
    print(f"K* = {kstar} = {dec(kstar, 2)}:  K* x (lower bound of G) = {dec(kstar * g_lo, 15)}  >  upper bound of C = {dec(c_up, 15)} :", "PROVED" if strict else "FAIL")
    gi, ci = g_lo * 10 ** 15, c_up * 10 ** 15
    assert gi.denominator == 1 and ci.denominator == 1
    print(f"final comparison in integers (both bounds on the grid 1e-15): {kstar.numerator} x {gi.numerator} > {kstar.denominator} x {ci.numerator} :",
          kstar.numerator * gi.numerator > kstar.denominator * ci.numerator)
    pinned_point = strict and kstar == Q("24.24") and gi == 118307831349829 and ci == 2867779497368334
    print("pinned point: K* = 24.24 and both integers used in Lean match:", "PASS" if pinned_point else "FAIL")
    ok &= pinned_point
    if not results["24.23"][0]:
        info = results["24.23"][1]
        if isinstance(info, tuple):
            x, y, lower, g = info
            q = point_B((x + y) / 2)
            assert q["G"][0] > 0
            mid_lo = down(q["C"][0] / q["G"][1], 6)
            mid_hi = up(q["C"][1] / q["G"][0], 6)
            print(f"\nWhere K = 24.23 stops, near a = {dec((x + y) / 2, 6)}: the certificate's bounds give C/G >= {dec(lower / g, 6)}, "
                  f"while the two-sided bounds of Part B at the midpoint give C/G in [{dec(mid_lo, 6)}, {dec(mid_hi, 6)}].")
            ok &= Q("24.23") < mid_lo
    upper_ok = c_up < Q("24.239980268") * g_lo and ratio_hi == Q("24.239980268")
    ok &= upper_ok
    print(f"\nSummary: inequality (9) holds with K = {dec(best, 2)} in place of 24 and fails with K* = {dec(kstar, 2)} at a0 = {dec(a0, 3)}.")
    print(f"The best constant in (9) therefore lies in [{dec(best, 2)}, {dec(ratio_hi, 9)}).", "PASS" if upper_ok else "FAIL")
    print("ALL CONTROLS AS STATED" if ok else "SOME CONTROL FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
