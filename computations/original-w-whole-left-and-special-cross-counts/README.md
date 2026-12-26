# AP28U exact controls for the whole-left special-cross comparison

All three accepted standalone checkers are unchanged. They take no operands or files and use only the Python standard library. The exact recorded replays used CPython 3.12.16; from this computation directory:

```bash
set -euo pipefail
for name in main cal score; do
    python3 -I -B "verify-${name}.py" </dev/null | cmp "expected-output-${name}.txt" -
done
```

Successful replays return 0 with exact stdout and empty stderr. The transcripts are respectively 210, 252 and 225 bytes.

| File | SHA-256 |
| --- | --- |
| `verify-main.py` | `882e787601b13b92548b5d0503b94ed9f806422e93984b9e521fcef71bc2039b` |
| `expected-output-main.txt` | `8d1f0d479927a383fb953ed9ab1a47ab80c31c21bce0854887f73b7f8fa30cdc` |
| `verify-cal.py` | `49c5f7ebee02a1f17c87a30558533b649caa5f78d1d0363e127698200c103b22` |
| `expected-output-cal.txt` | `459f5cc9f0d3c831711ad00a4703b4037a475fec007e6e7045f548a14518242e` |
| `verify-score.py` | `bc42e196b1546445f80f12e1c1d45f3f433602d930d105d83bd05757094687a7` |
| `expected-output-score.txt` | `b20df3cc246f594ca70f78081bdd42b98e32c466063caf586f21092287222e15` |

- The [whole-left read](../../research/foundations-rebuild/whole-left-row-read-on-the-original-special-cross.md) checks the scalar factor, common active covector, 3,125 whole-row cancellations, 35 rational crop pairs, 3,125 signed sections, and the exact quadratic majorant.
- The [right crop and word-price calibration](../../research/foundations-rebuild/triangular-right-crop-calibration-on-the-original-special-cross.md) checks the exact coefficient constants, 2,187 rational triangular controls, and 255 coherent weighted exterior prefixes.
- The [strict score improvement](../../research/foundations-rebuild/strict-score-saving-on-the-same-nonsilent-special-cross.md) checks exact directed quantile bounds, the genuine cutoff and weighted tail inequalities, and the active and nonfiller coefficients.

These exact rational controls test the stated identities and guards. They neither construct the supplied faithful real realization, prescribe a physical inner product, nor measure a native least-ratio.
