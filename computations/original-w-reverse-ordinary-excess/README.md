# AP28P exact controls for reverse signed ordinary excess

The exact accepted checkers are unchanged. They take no files or stdin and use CPython 3.12.16 and SymPy 1.14.0 for the recorded replay. From this directory in a shell with that interpreter and SymPy available:

```bash
set -euo pipefail
python3 -I -B -c 'import sympy; assert sympy.__version__ == "1.14.0"'
for name in zigzag fixed; do
    python3 -I -B "verify-${name}.py" </dev/null | cmp "expected-output-${name}.txt" -
done
```

Successful checks have status zero, exact stdout and empty stderr. The standalone published transcripts are 265 and 279 bytes. SHA-256 digests:

| File | SHA-256 |
| --- | --- |
| `verify-zigzag.py` | `04a851467275147763a6c2253b83206a526393cfa2e3db2f977baed2f3b944c0` |
| `expected-output-zigzag.txt` | `982ea99809b49e07e7bc23d6262098362f147b0c5008b4a3e587204d181e2af0` |
| `verify-fixed.py` | `a3cb73c603c8ffb15a31ae60841e5ee9b5b2f15504a58f506ab0879aed8bf6b6` |
| `expected-output-fixed.txt` | `1aa5e7c52cb8311dd2535cd570cf501919aababf0aebd8da94c3801b35829a71` |

- The [original zigzag and four-strip paper](../../research/foundations-rebuild/reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md) uses exact integer chain/hull and capped-index identities. The 360 controls include 108 nonzero fixture thin caps and 68 fixture 3-shear differences. Its sharp 3-index example is synthetic; it does not realize native W arithmetic, assert native four-strip purity, or measure a native unbounded deficit.
- The [fixed pair-graph paper](../../research/foundations-rebuild/fixed-reverse-allowances-for-original-pair-graphs.md) checks 20 full-output and 24 paid detector determinants and 816 actual parameter endpoint/bridge checks with exact arithmetic. It does not measure native ranks, establish strict native torsion, or bound the full unaugmented graph.

The papers provide the mathematical native hypotheses and proofs separately. These small exact controls test different proof steps, not conjectural extensions. The results are about ambient reductions of ordinary images.
