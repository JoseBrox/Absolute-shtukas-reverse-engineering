# Deterministic lexical inventories of the GLn shtuka statements

Supports [Xavier Callens's statement audit](../../research/foundations-rebuild/gln-shtuka-statement-source-audit.md). These are **lexical reading inventories**, not Lean dependency sets. The scanner reads only the pinned challenge and comparator as data. No Lean compilation, proof dependency check, or solution execution was performed.

Use the two public pinned inputs as data (the script uses only the Python standard library):

```sh
curl -fL -o Challenge.lean https://raw.githubusercontent.com/constantterm/gln/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean
curl -fL -o comparator.json https://raw.githubusercontent.com/constantterm/gln/9924a353b78b2920c20fdf585ae0e302d6206451/comparator.json
sha256sum Challenge.lean comparator.json
# 7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d  Challenge.lean
# ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e  comparator.json
python3 -B gln_decl_closure.py Challenge.lean Results.shtukas_definition --comparator comparator.json --stats > closure-Results.shtukas_definition.csv
python3 -B gln_decl_closure.py Challenge.lean AbelianMotives.Shtukas --comparator comparator.json --stats > closure-AbelianMotives.Shtukas.csv
python3 -B test_gln_decl_closure.py
```

| Named starting declaration | Lexical rows | Rows with literal `sorry` | Of those, comparator-listed |
|---|---:|---:|---:|
| `Results.shtukas_definition` | 740 | 118 | 118 |
| `AbelianMotives.Shtukas` | 738 | 116 | 116 |

The inventory includes each starting declaration. `sorry` here means a literal token in its indexed source span, excluding comments and strings. The comparator has 3,858 different names; membership only records that a name appears in its `theorem_names` list, not that any proof was verified. Both inventories include the concrete `ShtukaTheory.HeightedPlaceSystem.In`; the wrapper also reaches the explicitly named `GaussianFoundations.Crossings.κ_spec`.

## Policy and limitations

The script recognizes column-zero named declarations and common commands of the pinned concatenated file. It masks nested block comments, line comments and ordinary strings, plus basic raw strings and character literals. Simple namespace and section scopes, file-local opens and variable text, and plain or simple selective opens give search prefixes. It deliberately considers all textual direct hits rather than choosing an elaboration priority. For a dotted read without a direct hit whose head is not an indexed full namespace, each suffix component requests all homonymous methods of relevant already-reached named owners (structures, classes, inductives, definitions or abbreviations). Reaching a new owner revisits accumulated requests, and reaching a new request revisits accumulated owners, to a monotone fixed point. No traversal or first-candidate selection affects the result. The CSV is ordered by source line and name.

Both false positives and false negatives are expected. It does not infer receiver types or local binder shadowing, expand leading-dot syntax, use notation/macros/tactic elaboration, follow exports or generated declarations, or resolve typeclass synthesis and anonymous instances. Only the stated lexical command patterns are supported; unsupported opens, local contexts and declaration forms can be missed, and the first indexed span is kept for duplicate lexical names. Scope-variable text can over-include declarations. The outputs are neither the elaborated dependency closure nor a sound upper or lower bound for it.

Contributed by Xavier Callens (SocrateAI Lab), with the inventory and documentation revised in audit. Original material is CC BY 4.0. The cited Lean source and comparator belong to constantterm/gln (Apache-2.0); neither input file is included in this directory.
