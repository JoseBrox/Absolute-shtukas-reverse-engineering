# Original W: score-mask separation tests in one earlier receiver

The [primary study](../../research/foundations-rebuild/linear-physical-rectangle-rank-and-no-borel-horn-separator.md) uses the actual same-total spectator map for a linear receiver-rectangle rank bound. The [companion](../../research/foundations-rebuild/a-native-tail-projector-with-no-finite-score-mask-descent.md) uses the true terminal support projector and bounds the error of finite earlier cuts. Both use the same genuine W horn geometry from DO. The programs are exact, finite checks of proof arithmetic and algebra, not simulations of native image rank or a search for a common class.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-terminal-support.py | diff -u expected-output-terminal-support.txt -
```

The checkers and expected stdout files are the accepted originals. No external files or third-party packages are needed.
