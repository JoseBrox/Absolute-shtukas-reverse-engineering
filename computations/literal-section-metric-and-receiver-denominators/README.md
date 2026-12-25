# Replay: literal-section metric and the paid receiver

These exact checks use Python 3 and only its standard library. Run from this directory:

```sh
python3 verify.py | diff -u output.txt -
python3 verify-away-clocks.py | diff -u output-away-clocks.txt -
```

The first replay uses 102 integral matrices and three paired shear controls. It checks the raw primal and adjoint denominators, the exact marginal radicals, the counting Jacobian, and limiting examples when the form is weighted. The second runs 412 exact CRT, nearest-entry and Cauchy–Binet volume tests. Its away-prime condition compares the literal map at the same marked inputs, not merely image lengths.

Both checkers use integral finite fixtures, not a finite model of W's supporting windows. The analytic proofs require one ordinary and real realization of the same original marked maps. Their separate generic and first-3 estimates are not combined by computation. No computed fixture asserts an actual W singular value or a canonical metric.
