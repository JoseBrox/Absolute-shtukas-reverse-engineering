# Exact controls for the native conditional factors and the abstract comparison

From the repository root with Python 3 (standard library only):

```sh
python3 -I -B computations/original-w-conditional-single-strip-remainder/verify.py | diff -u computations/original-w-conditional-single-strip-remainder/expected-output.txt -
python3 -I -B computations/original-w-conditional-single-strip-remainder/verify-abstract.py | diff -u computations/original-w-conditional-single-strip-remainder/expected-output-abstract.txt -
```

The main article's replay uses synthetic full-head modular gates, eligible relative steps, altered successor witnesses and finite conditional torsion caps. The companion's replay uses its exact abstract affine endpoints, triangular integral columns and right anchor. Neither replay evaluates the physical W transition or proves an all-prime native bound or counterexample.

- [Native conditional telescope](../../research/foundations-rebuild/conditional-single-strip-factors-of-the-original-reverse-remainder.md#2-successor-witness-differences-on-the-actual-native-heads)
- [Abstract obstruction and its limits](../../research/foundations-rebuild/abstract-two-frame-diagonal-reverse-obstruction.md#4-limits-and-replay)
