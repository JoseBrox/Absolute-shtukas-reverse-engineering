# Lean check for the sum-product reduction

`SumProductReduction.lean` proves ES1 and the forward directions of ES2 of [consequences/sum-product.md](../../consequences/sum-product.md) against the definitions of the archive file `ErdosSzemeredi.lean` itself:

| Lean name | Statement |
| --- | --- |
| `manyTerms_of_threeSets` | `ThreeSets → ManyTerms`, with the constant of the archive |
| `statement_iff_threeSets` | `ErdosSzemeredi.Statement ↔ ThreeSets` |
| `dichotomy` | ES2(a), forward direction (the converse is not formalised) |
| `card_inter_lt` | ES2(b), for a non-empty intersection (the empty case is not formalised) |

These are implications between announced statements. They say nothing about whether the statements are true. `ErdosSzemeredi.lean` ends in `sorry`, and Lean reports that warning for the imported file.

## Pins

- Lean `leanprover/lean4:v4.34.1` (`lean-toolchain`).
- Mathlib revision `d13f23b723b8a846827a245b89c10fc7d3f11612` (`lakefile.toml`).
- Input: `ErdosSzemeredi.lean` from `statements_only.tar.gz`, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The file is not in this repository and `.gitignore` keeps it out. Use your own copy.

## Commands

From the repository root, with your own copy of the tarball:

~~~sh
python3 computations/check_sum_product_input.py /path/to/statements_only.tar.gz --emit computations/lean/ErdosSzemeredi.lean
cd computations/lean
lake exe cache get
lake build
~~~

The first command checks the SHA-256 of the tarball and of the extracted file and writes that single input file. `lake build` compiles both files. The build fails if a proof is incomplete, and `SumProductReduction.lean` fails if the axioms of `manyTerms_of_threeSets`, `statement_iff_threeSets` or `card_inter_lt` are not exactly `propext`, `Classical.choice` and `Quot.sound` (`#guard_msgs` on `#print axioms`).

## What was run

On 8 December 2026 both files were compiled by calling `lean` 4.34.1 directly, with `LEAN_PATH` pointing to an existing build of Mathlib at the pinned revision:

~~~text
lean -o ErdosSzemeredi.olean ErdosSzemeredi.lean     exit 0, one warning: declaration uses `sorry` (line 63)
lean SumProductReduction.lean                        exit 0, no output
~~~

The `lake` route above uses the same pins. It was not run for this note. A first run by a second person is listed as a next step in the note.
