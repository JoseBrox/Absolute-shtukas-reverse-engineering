# Exact controls for the common integral section and reverse arithmetic remainder

Use Python 3 (standard library only). From the repository root:

```sh
python3 -I -B computations/original-w-common-integral-section/verify.py | diff -u computations/original-w-common-integral-section/expected-output.txt -
```

The replay uses 1,200 modular tests of the six literal coefficient columns on integral flag fixtures, 6,480 exhaustive ordinary saturation and common-hull floor cases, 192 independent sheared ordinary/effective and high-to-low cases, and seven exact coefficient-matrix size and Hadamard checks. It is not a physical W realization, a reverse all-prime estimate, or a computation of a real form.

Proof: [AP27FQ, the original section](../../research/foundations-rebuild/common-integral-section-and-confined-reverse-arithmetic.md#1-one-literal-section-on-the-original-output).
