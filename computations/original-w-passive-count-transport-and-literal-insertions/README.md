# Original W: passive counting transport and literal full-output insertions

The [primary study](../../research/foundations-rebuild/native-passive-gram-obstruction-on-the-fixed-dp-late-marks.md) retains the actual ordinary passive crossing, three marked outputs and their exact prime-depth comparison. The [companion](../../research/foundations-rebuild/three-literal-insertions-obstruct-output-count-transport.md) uses three genuine tighter words to test isometry into the full output and compute a selected real least form. These finite exact programs check the coefficient, margin and Gram algebra; they do not supply a faithful real model, simulate the native crossing rank, or compute the optimum over all late-target competitors.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-literal-insertions.py | diff -u expected-output-literal-insertions.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. No external files or third-party packages are needed.
