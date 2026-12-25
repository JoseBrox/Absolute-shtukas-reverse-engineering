# Original W: passive zero projection and scored fiber repairs

The [primary study](../../research/foundations-rebuild/passive-zero-projection-and-full-late-fiber-obstruction.md) compares the actual scored fibers and the marked output image under a passive zero projection. The [companion](../../research/foundations-rebuild/passive-kernel-escape-and-integral-repair-on-the-fixed-late-words.md) proves a primitive passive kernel escape and a selected ordinary alternate-word repair. The [same-family addendum](../../research/foundations-rebuild/exact-two-clock-for-frozen-other-word-repair.md) gives the exact factor two on a distinct terminal-credit patch with every other word label frozen. The finite exact programs check the stated margin, coefficient, detector and residue arithmetic, not a simultaneous real form or a least-lift comparison.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-passive-repair.py | diff -u expected-output-passive-repair.txt -
python3 verify-frozen-other-word.py | diff -u expected-output-frozen-other-word.txt -
```

All checkers and expected stdout files are byte-identical to the accepted originals. No external files or third-party packages are needed.
