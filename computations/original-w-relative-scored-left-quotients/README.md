# AP28W exact controls for the relative scored-left special-cross reduction

Both accepted standalone checkers are unchanged. They take no operands or files and use only the Python standard library. The recorded exact replays used CPython 3.12.16; from this computation directory:

```bash
set -euo pipefail
for name in main companion; do
    python3 -I -B "verify-${name}.py" </dev/null | cmp "expected-output-${name}.txt" -
done
```

Successful replays return 0 with exact stdout and empty stderr. The transcripts are respectively 225 and 220 bytes.

| File | SHA-256 |
| --- | --- |
| `verify-main.py` | `b27d2f7465a346da1c1b5a1715f8270b2eb9339994de709e6bab1ff4d22f9e4b` |
| `expected-output-main.txt` | `ce8b3494534b6feec2e48bac59774c00ff68504d2554e98722d18676ce83f3a2` |
| `verify-companion.py` | `9ec53f2de00cb6c2b23ccca060affc52ee4e7e24bcb9d8b7985bc5de55974efc` |
| `expected-output-companion.txt` | `a483df707ad200f3fedc2106749303ae3ba8c34991d12f813eb920a4d43cc453` |

- The [relative scored-left reduction](../../research/foundations-rebuild/relative-scored-left-reduction-on-the-original-special-cross.md) checks nine true coefficient-preserving substitutions, the exact score monotonicity bound, the two right constants, and 841 confined covariance controls including a source-loss-only false strict case.
- The [confined source surplus](../../research/foundations-rebuild/confined-left-source-surplus-without-held-least-ratio.md) checks 48 directed derivative boxes, the original held crossing and the positive signed replacement margins. The native proof supplies a genuine support conclusion and strictness on a different coefficient column, not on the held left output.

The checks do not construct the supplied faithful real count, measure a held least ratio or prove its uniform boundedness.
