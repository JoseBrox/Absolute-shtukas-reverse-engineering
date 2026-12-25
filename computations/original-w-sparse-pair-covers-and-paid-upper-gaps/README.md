# Original W: sparse passing pair covers and paid upper gaps

The [primary study](../../research/foundations-rebuild/sparse-vertex-covers-and-the-two-paid-upper-gaps.md) identifies the two actual uncovered paid upper gaps for passing pair tests that cover all live readings; its pure gate only follows after both upper tests. The [companion](../../research/foundations-rebuild/two-live-paths-miss-native-upper-ranges-with-no-early-hole.md) gives two genuinely compensated three-reading paths whose global upper ranges fail despite passing original edges and no mixed earlier head. These finite exact programs check endpoint bounds, the coefficient carries and residue algebra. They are not a physical realization, an evaluator of unrestricted mixed gluing, or a full real comparison.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-sparse-paths.py | diff -u expected-output-sparse-paths.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. No external files or third-party packages are needed.
