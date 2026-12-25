# Original W: sparse paid mixed heads and terminal compatibility

The [primary study](../../research/foundations-rebuild/the-paid-uncovered-head-and-sparse-source-compatibility.md) identifies the paid uncovered part and covered source-compatibility quotient on one actual sparse graph after the upper ranges and pure gate pass. The [companion](../../research/foundations-rebuild/covered-original-heads-with-no-common-paid-terminal-lift.md) gives a genuine four-reading covered failure with positive full terminal overlap and a separate sharp uncovered-head path. These exact finite programs check endpoint arithmetic, literal coefficient carries and length identities. They are not computations of a native DS two-horn class or of a full real comparison.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-covered-paths.py | diff -u expected-output-covered-paths.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. No external files or third-party packages are needed.
