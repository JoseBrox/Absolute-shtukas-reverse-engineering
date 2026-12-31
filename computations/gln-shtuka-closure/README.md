# Name-level dependency closure of `AbelianMotives.Shtukas` (constantterm/gln)

Supports [the source audit](../../research/foundations-rebuild/gln-shtuka-statement-source-audit.md).

```
git clone --filter=blob:none --no-checkout https://github.com/constantterm/gln && cd gln
git checkout 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474 -- Challenge.lean comparator.json
sha256sum Challenge.lean    # 7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d
python3 gln_decl_closure.py Challenge.lean 37222 > closure-AbelianMotives.Shtukas.csv
```

Output: 382 declarations (186 `def`, 96 `structure`, 41 `theorem`, 30 `class`, 21 `abbrev`, 6 `instance`,
2 `inductive`), about 3 200 lines. 42 of them have `sorry` in `Challenge.lean`; each is named in
`comparator.json`. The resolution rules and limits are in the script's docstring: this is not Lean's
dependency set. `comparator.json` was read at `9924a353`; `Challenge.lean` is identical at both revisions.

Original material here is CC BY 4.0. `Challenge.lean` and `comparator.json` belong to constantterm/gln
(Apache-2.0) and are not copied; the CSV lists only their declaration names and line numbers.
