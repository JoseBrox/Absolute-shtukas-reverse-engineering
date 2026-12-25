# Original W active thin-spill depth profiles and joint masks

These standard-library Python replays accompany the [active depth-profile article](../../research/foundations-rebuild/exact-active-thin-spill-depth-profiles-on-the-same-full-output.md) and the [whole-crossed-kernel joint-mask companion](../../research/foundations-rebuild/joint-physical-mask-debit-on-the-whole-crossed-thin-kernel.md).

Run from this directory:

```sh
python3 -I -B verify.py | diff -u expected-output.txt -
python3 -I -B verify-joint-mask.py | diff -u expected-output-joint-mask.txt -
```

The first replay checks the signed incidence determinant constants, residue graph identities, ambient reductions and higher-to-lower observation floors. The companion checks original band and width guards, finite bivariate prefix capacities, exact two-collar image quotients and paid injections. These are exact coefficient and finite-algebra controls. They do not measure the native active spill, identify a directly fresh kernel with an ordinary reduction, or construct a faithful real form.

The two articles, this README and all four unchanged replay files form one landing.
