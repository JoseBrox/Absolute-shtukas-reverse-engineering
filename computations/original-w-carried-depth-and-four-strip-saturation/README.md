# Replay: carried-root depth recovery and the four-strip saturation comparison

The two papers are one AP28J result family, on the full original right EX observer:

1. [Higher-depth recovery and adjacent source corrections](../../research/foundations-rebuild/full-carried-quotient-depth-recovery-and-adjacent-source-corrections.md) uses the ordinary connecting obstruction on the whole primitive quotient, and an exact coherent sequence of true adjacent corrections. The weighted error for recovering earlier relative roots at greater depth is bounded independently of the number of cuts. The size of those relative roots is not evaluated.
2. [An equivalent four-strip saturation test](../../research/foundations-rebuild/equivalent-four-strip-saturation-test.md) compares the native complementary carried quotient with the ordinary masked boundary image beyond the selected hull, up to three fixed weighted allowances. It preserves the whole original right read by carrying the original marked zero prefix. It does not prove that the local images or their total sum are primitive.

## Exact commands

With Bash and Python 3 (the checkers use SymPy 1.14.0), run from the repository root:

~~~sh
set -o pipefail
cd computations/original-w-carried-depth-and-four-strip-saturation
python3 -B verify.py | diff -u expected-output.txt -
python3 -B verify-four-strip.py | diff -u expected-output-four-strip.txt -
~~~

The primary checker enumerates exact congruence relations and checks the ordinary adjacent/source obstruction and higher-depth connecting map with integral Smith decompositions. Its sharp delays and its false root after losing the outer read are finite abstract checks. The companion checks 144 synthetic four-mask quotient/control cases, all three algebraically necessary discrepancy types at 2, 3 and 7, and 18 exact stacked Bareiss determinants. These computations use no network or optional original word data. Neither computes the native W conditional rank, torsion, or a real norm.

- [Primary checker](verify.py) and [frozen output](expected-output.txt).
- [Companion checker](verify-four-strip.py) and [frozen output](expected-output-four-strip.txt).
