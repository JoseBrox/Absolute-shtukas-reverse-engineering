# Original W endpoint shape and physical recoding

These standard-library Python replays accompany the [ordered leakage and captured-line article](../../research/foundations-rebuild/ordered-strip-leakage-and-the-native-captured-neutral-line.md) and the [localized recoding companion](../../research/foundations-rebuild/actual-recoding-and-the-localized-endpoint-shape-debit.md).

Run from this directory:

```sh
python3 -I -B verify.py | diff -u expected-output.txt -
python3 -I -B verify-physical-recoding.py | diff -u expected-output-physical-recoding.txt -
```

The first replay checks the original dyadic head/overlap guards, finite projector and pinching identities, small-leakage tests, leading-prefix visibility and the first-cell line ratio. The companion checks the original whole-terminal versus earlier cut separation, the actual four-letter bit permutation, exact graph algebra and the shape-trace comparisons. The algebra controls are not measurements or proposed models of W. Neither replay constructs a faithful common physical form, supplies a native real spectrum, or turns a first-3 read into an uncalibrated real norm.

The two articles, this README and all four unchanged replay files form one landing.
