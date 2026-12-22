# Exact replay: the symmetric price on four original sites

From the repository root, run:

```sh
python3 computations/four-site-symmetric-price/verify.py
```

The only nonstandard dependency is SymPy. The archived replay used Python 3.12.16 and SymPy 1.14.0. The checker uses exact integer and rational arithmetic, and integer row elimination modulo 2 and 7. It reads no files and makes no network requests. Compare its output with `output.txt`.

The first check constructs the actual three local arm arrays, the prefix and suffix triple images, and the primitive saturation of their sum in the all-\(A\) mask. It checks the integer Smith factors, ranks of the three original contractions, and the literal vector supplying the extra square digit. The remaining checks evaluate the ordinary length lists and the integral pairing rule, including the incompatible scalar-budget optima at raw depths two and three. These finite checks support the [price proof](../../research/foundations-rebuild/symmetric-original-prices-on-four-sites.md). The [separate ordinary-frame replay](../four-site-original-overlap/README.md) checks the marked rank-625 target frame. The valuation-two length tests are arithmetic controls, not additional native charts.
