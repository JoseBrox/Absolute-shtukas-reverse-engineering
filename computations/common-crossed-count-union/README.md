# Exact replay: the common crossed count-union witness

This accompanies the [common crossed count-union article](../../research/foundations-rebuild/one-original-source-section-for-a-crossed-count-row-union.md). From the repository root, run with Python 3 (standard library only):

```sh
python3 computations/common-crossed-count-union/verify.py | diff -u computations/common-crossed-count-union/output.txt -
```

The replay gives exact rational reserves for first-row fractions \(2/3\) and \(501/1000\), and verifies the signed right determinants and original coefficient charges used in the detector at \(2,7\). The [fixed-count replay](../fixed-count-original-row-union/README.md) checks the selected original coefficient squares.

Neither replay simulates Gaussian admission, replaces the physical graph proof, or computes the actual crossed ordinary intersection. For the depth-one outside offer the article uses an original word admitted before taking either image, not a fresh intersection of two reductions.
