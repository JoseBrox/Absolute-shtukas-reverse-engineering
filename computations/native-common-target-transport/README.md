# Exact replay: fixed transports on the native common target

These scripts accompany [Exact common-target optima in one transported form](../../research/foundations-rebuild/exact-common-target-optima-in-one-transported-form.md) and [Unit-diagonal coupling on original sign boxes](../../research/foundations-rebuild/unit-diagonal-coupling-on-original-sign-boxes.md). Both articles keep the same native ordinary common target and its original raw section. Each real comparison uses one fixed form for all its readings.

No external input is required. Run the standard-library Python 3 scripts in Bash from this directory:

```bash
set -o pipefail
{
  printf '%s\n' '=== Exact transported optima ==='
  python3 verify-shear.py &&
  printf '%s\n' '=== Unit-diagonal coupling and placement ===' &&
  python3 verify-correlation.py
} | diff -u output.txt -
```

The first script checks the literal word matrices, integer transport and inverse, and exact Gram determinants. The second checks the actual sign masks, the true always-rejected boxes, and finite weighted Gram determinants. Its pair witness volumes bound the actual pair optima; they are not asserted to be their exact values. The proofs supply the original physical score and primitive sources. The equal-spectrum control is a separate fixed experiment on the same scores and raw target, not a change of metric within a comparison.
