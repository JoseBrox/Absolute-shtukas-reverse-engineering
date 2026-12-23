# Exact replays: ordinary source chaining with unequal prime means

This accompanies the [article](../../research/foundations-rebuild/ordinary-source-chaining-with-unequal-prime-means.md). Run from the repository root with Bash, Python 3 and SymPy (the independent script is standard-library only):

```sh
set -o pipefail
(
  python3 computations/unequal-prime-means-source-chaining/verify.py &&
  python3 computations/unequal-prime-means-source-chaining/verify-price-guard.py
) | diff -u computations/unequal-prime-means-source-chaining/output.txt -
```

- `verify.py` checks the rational six-parameter corner sectors, signed determinants, complete column incidences and original Gram residuals. Its separate finite primitive right-graph model checks ordinary shifted edge quotients with earlier terminal spill and different maximizing endpoints at the three primes. This is not a finite simulation of the physical Gaussian family.
- `verify-price-guard.py` independently checks the corner prime rates by rational elimination and uses an integer determinant to certify the outside-box gap with the baseline's complete price pairing. It does not assert failure for arbitrary choices of pairing or for individually priced readings.

The component concentration, ordinary source inclusion across a whole cell, and actual two-score estimates are proved analytically in the article. The finite controls do not establish square-root actual lower or intrinsic estimates or a physical norm on lifts.
