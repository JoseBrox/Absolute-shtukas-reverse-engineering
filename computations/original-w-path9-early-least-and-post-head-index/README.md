# Original W: early least lifts and a separate post-head index on path9

The [primary study](../../research/foundations-rebuild/common-early-endpoint-and-strict-full-least-lift-on-path9.md) has no finite loss on the early marked block, but gives a conditional strict real full least comparison. Its crop-and-copy lower comparison and its broader product-count upper comparison have different hypotheses. The [companion](../../research/foundations-rebuild/actual-post-head-index-and-counted-endpoint-correction.md) uses a separate post-head strip, with a genuine pair-to-full index of three and a conditional counted correction. The programs check exact score budgets, original coefficients and the stated algebra. They do not construct a faithful real model or identify a collapsed norm with an unrestricted minimum.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-post-head-index.py | diff -u expected-output-post-head-index.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. No external files or third-party packages are needed.
