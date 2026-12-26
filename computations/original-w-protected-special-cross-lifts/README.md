# AP28T exact controls for the protected special-cross comparison

These unchanged accepted scripts take no operands and read no input files. CPython 3.12.16 and SymPy 1.14.0 reproduce the recorded 263- and 408-byte outputs. The primary uses only the standard library, and the companion uses SymPy for the exact matrix checks. From this computation directory:

```bash
set -euo pipefail
python3 -I -B -c 'import sympy; assert sympy.__version__ == "1.14.0"'
for name in main companion; do
    python3 -I -B "verify-${name}.py" </dev/null | cmp "expected-output-${name}.txt" -
done
```

Successful replays return 0 with exact stdout and empty stderr.

| File | SHA-256 |
| --- | --- |
| `verify-main.py` | `bebc0d8c8cec590311b7fd4fe4af19e2e3cb018bbfee73feb26ea2285a6fffd9` |
| `expected-output-main.txt` | `40b443778f4c62fdd09caed3f1953ad7323625768a339021dae28568c7a540d3` |
| `verify-companion.py` | `e0322e732b83cf534d4e5b5cf9c092d24f182fefb970ab104527c659e0230d07` |
| `expected-output-companion.txt` | `ea999b0e1895cc8c6e2a56adf1c46c782d4e36e95a8ee31a617a07881345a58a` |

- The [primary paper](../../research/foundations-rebuild/angle-free-least-lift-on-the-actual-protected-whole-output.md) checks the 24 literal paired W columns, the exact 6 × 6 inverse slice, the protected signed lift and whole-output inverse tensor factors, and 2,187 rational count controls.
- The [companion paper](../../research/foundations-rebuild/special-cross-least-lift-on-the-nonsilent-growing-ex-graph.md) checks directed original quantile brackets, six right-read margins, exact common-thin/right-band insets, 3,125 signed same-output tuples, both non-silent defect signs, and 18 ambient orthogonal-block Grams. It does not impose orthogonality after least-lift restriction.

The exact controls verify coefficient algebra and inequalities. They do not construct a faithful real model, measure a native singular floor, supply a canonical count or give a word-length-uniform full ratio.
