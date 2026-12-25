# Original W: uniform neutral credit and a separate nested terminal collar

The [primary](../../research/foundations-rebuild/one-fixed-original-path-with-uniform-prime-depth-neutral-credit.md) keeps one actual same-terminal path and proves positive neutral-source and anchor credit at every effective prime depth. The [companion](../../research/foundations-rebuild/one-fixed-nested-original-geometry-with-all-prime-collar-loss.md) keeps a separate fixed nested-terminal geometry and proves all-six-pairs admission with positive joint loss at every positive effective depth, already modulo 2 and modulo 7. Local ordinary representatives are selected only within each sort; this does not assert a global lift. Neither checker simulates a finite model of native W or evaluates its mixed ranks.

Run from this computation directory with Python 3 and its standard library:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-nested-collar.py | diff -u expected-output-nested-collar.txt -
```

The first run checks the exact transported-cell constants, actual EC guard inequalities and paid ambient multiplication. The second checks exact geometry controls, literal full-output synthesis, and the image-quotient law for the effective paid depth.
