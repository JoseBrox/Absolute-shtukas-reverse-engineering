# Exact replay: fixed-count original row union

This accompanies the [joint original row-union article](../../research/foundations-rebuild/joint-section-on-an-original-fixed-count-row-union.md). From the repository root, run with Python 3 (standard library only):

```sh
python3 computations/fixed-count-original-row-union/verify.py | diff -u computations/fixed-count-original-row-union/output.txt -
```

The replay checks 1,592 count-principal tensor matrices, including 600 with nonzero within-count off-diagonal entries. It independently constructs the original projected 18-row square and checks the signed factorization and a nonfactorized priced Gram residual. It also checks the rank-one collision of the naive assignment and the exact arithmetic inequalities used for the two specified source-selection failures at fraction \(2/5\).

These are coefficient and arithmetic controls. They do not simulate score admission or prove any collapse of the full actual row union.
