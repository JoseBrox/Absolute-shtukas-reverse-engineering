"""Independent Arb re-verification of the chi_4 window certificate (JoseBrox/Absolute-shtukas-reverse-engineering,
manuscript/28, WC4; base commit d430b32). Written without reusing computations/check_chi4_window.py.

Original: SocrateAI Lab / xaviercallens, PR #60, CC BY 4.0.
Maintainer changes: finite/certified bracket guards and criterion-specific mutant check.

Symbol (L <= log 3, no prime terms): S(y) = log(4/pi) + Re psi(3/4 + i y/2)
 = log(4/pi) + (psi(3/4 + i y/2) + psi(3/4 - i y/2))/2, analytic in y.
Mass with beta = 1: A1 = (1/2pi) int (1 - S(y))_+ dy = (1/pi) int_0^{y0} (1 - S(y)) dy, y0 the root of S = 1
(S increases on y >= 0: its derivative is a series of positive terms).
Certificate: Q(f) >= (1 - L A1) ||f||^2 for support length L <= log 3 (Cauchy-Schwarz |f^|^2 <= L ||f||^2)."""
from flint import arb, acb, ctx
import sys
ctx.prec = 200
wrong = "--wrong" in sys.argv
SHIFT = arb(1 if wrong else 3) / 4  # negative control: even shift
COND = arb(4)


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
if not (0 <= y0 < y1 < 5 and S(y0).real < 1 < S(y1).real):
    raise SystemExit("Uncertified root bracket or support")
print("root of S = 1 in [", y0.str(15), ",", y1.str(15), "]  (claimed support within [-5, 5]:", bool(y1 < 5), ")")
# The sign changes at the actual root inside [y0,y1], not at y0.
# The difference between the clipped integral and the signed integral
# to y1 is supported in that bracket and bounded by width times the
# maximum endpoint error, since S is monotone on the real axis.
integral = acb.integral(lambda t, _: 1 - S(t), 0, y1, rel_tol=arb(10) ** -30)
if not integral.is_finite():
    raise SystemExit("Uncertified integral")
I = integral.real
slack = (y1 - y0) * abs(1 - S(acb(y0)).real) + (y1 - y0) * abs(1 - S(acb(y1)).real)
A1 = (I + arb(0, slack.upper())) / arb.pi()
print("A1 =", A1.str(15), "| claimed < 23/20:", bool(A1 < arb(23) / 20))
L = arb(4) / 5
passed = tuple(map(bool, (s0 > arb(-17) / 20, y1 < 5, A1 < arb(23) / 20, 1 - L * A1 > arb(2) / 25)))
print("certificate at L = 4/5: Q >= (1 - L A1) ||f||^2 with 1 - L A1 =", (1 - L * A1).str(12),
      "| claimed > 2/25:", bool(1 - L * A1 > arb(2) / 25))
Lmax = arb(3).log()
print("same method at L = log 3 (last length without prime terms):", (1 - Lmax * A1).str(12),
      "| positive:", bool(1 - Lmax * A1 > 0))
if wrong and passed != (False, True, False, False):
    raise SystemExit(2)  # unexpected control behavior
sys.exit(0 if all(passed) else 1)
