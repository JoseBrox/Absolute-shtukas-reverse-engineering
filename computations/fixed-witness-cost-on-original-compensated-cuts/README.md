# Fixed witness cost on original compensated cuts

This bundle accompanies [the AP27CL primary article](../../research/foundations-rebuild/fixed-witness-cost-of-adding-original-compensated-cuts.md).
The [companion paid-bar least-real result](../../research/foundations-rebuild/least-real-overlap-cost-on-a-fixed-paid-terminal-bar.md) uses its own explicit score-margin and full-source contraction proof, not a reconstruction from these finite fixtures.

Run from this directory with Python 3 and SymPy (tested with SymPy 1.14.0):

```bash
set -o pipefail
python3 -B verify.py | diff -u output.txt -
```

The exact checker keeps the original six W coefficient tags, computes the actual selected source Grams and projected quotient Grams, and checks raw ambient finite images by Hermite normal form. It also checks the paid quotient index and near-parallel algebraic controls for the constant `(log(12/11))/2`. It does not certify the underlying Gaussian cut law, the actual W Hilbert realization or the global real least-volume bracket in the companion. `output.txt` is verbatim stdout, including its final newline.
