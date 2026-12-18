"""Independent Arb re-verification of the chi_4 window certificate (JoseBrox/Absolute-shtukas-reverse-engineering,
manuscript/28, WC4; base commit d430b32). Written without reusing computations/check_chi4_window.py.

Symbol (L <= log 3, no prime terms): S(y) = log(4/pi) + Re psi(3/4 + i y/2)
 = log(4/pi) + (psi(3/4 + i y/2) + psi(3/4 - i y/2))/2, analytic in y.
Mass with beta = 1: A1 = (1/2pi) int (1 - S(y))_+ dy = (1/pi) int_0^{y0} (1 - S(y)) dy, y0 the root of S = 1
(S increases on y >= 0: its derivative is a series of positive terms).
Certificate: Q(f) >= (1 - L A1) ||f||^2 for support length L <= log 3 (Cauchy-Schwarz |f^|^2 <= L ||f||^2)."""
from flint import arb, acb, ctx
import sys
ctx.prec = 200
SHIFT = arb(3) / 4 if "--wrong" not in sys.argv else arb(1) / 4      # negative control: even character's shift
COND = arb(4) if "--wrong" not in sys.argv else arb(4)


def S(y):
    y = acb(y)
    a = acb(SHIFT, 0) + acb(0, 1) * y / 2
    b = acb(SHIFT, 0) - acb(0, 1) * y / 2
    return (COND / arb.pi()).log() + (a.digamma() + b.digamma()) / 2


s0 = S(arb(0)).real
print("S(0) =", s0.str(20), "| claimed > -17/20:", bool(s0 > arb(-17) / 20))
# root y0 of S = 1 by bisection on enclosures
lo, hi = arb(0), arb(5)
for _ in range(120):
    mid = (lo + hi) / 2
    v = S(mid).real - 1
    if v < 0:
        lo = mid
    elif v > 0:
        hi = mid
    else:
        break
y0 = arb(lo.mid()); y1 = arb(hi.mid())
assert S(y0).real < 1 and S(y1).real > 1, "the bracket [y0, y1] must be re-certified after taking midpoints"
print("root of S = 1 in [", y0.str(15), ",", y1.str(15), "]  (claimed support within [-5, 5]:", bool(y1 < 5), ")")
# rigorous integral of (1 - S) on [0, y1] (upper bound: the integrand is >= 0 on [0, y0] and (1-S) <= 0 beyond y0,
# so integrating up to y1 >= root adds a non-positive quantity smaller in size than |y1 - y0| * max|1-S|; we bound it)
I = acb.integral(lambda t, _: 1 - S(t), 0, y1, rel_tol=arb(10) ** -30).real
slack = (y1 - y0) * abs(1 - S(acb(y0)).real) + (y1 - y0) * abs(1 - S(acb(y1)).real)
A1 = (I + arb(0, slack.upper())) / arb.pi()
print("A1 =", A1.str(15), "| claimed < 23/20:", bool(A1 < arb(23) / 20))
L = arb(4) / 5
ALL = bool(s0 > arb(-17) / 20) and bool(y1 < 5) and bool(A1 < arb(23) / 20) and bool(1 - L * A1 > arb(2) / 25)
print("certificate at L = 4/5: Q >= (1 - L A1) ||f||^2 with 1 - L A1 =", (1 - L * A1).str(12),
      "| claimed > 2/25:", bool(1 - L * A1 > arb(2) / 25))
Lmax = arb(3).log()
print("same method at L = log 3 (last length without prime terms):", (1 - Lmax * A1).str(12),
      "| positive:", bool(1 - Lmax * A1 > 0))
sys.exit(0 if ALL else 1)      # exit code 1 when any of the four WC4 claims is not certified
