# Original W: one summed repair cut and the marked rank

The [primary study](../../research/foundations-rebuild/a-single-summed-cut-and-native-certificate-for-the-original-high-repair.md) reduces the specified five-word correction on the exact original oblique mark to one true summed cut. It proves an earlier cutoff above 1.44465 sigma for the correcting amplitude and gives a finite native kernel certificate. The [companion](../../research/foundations-rebuild/ordinary-rank-of-the-original-marked-summed-repair.md) computes the ordinary rank from actual intersections and isolates the necessary and sufficient marked endpoint comparison for positivity. Neither article evaluates the original high intersection or classifies all possible repairs.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-marked-rank.py | diff -u expected-output-marked-rank.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. They check the original quantile and cutoff bounds, literal integer witness rows and tensor coefficients; they do not measure the missing native kernel or replace it with a projected rank.
