# Exact replay: counting sections on the original common cut

These scripts accompany [Unimodular sections on the original common cut target](../../research/foundations-rebuild/unimodular-sections-on-the-original-common-cut-target.md) and [Counting cost on an original CD primitive line](../../research/foundations-rebuild/counting-cost-on-an-original-cd-primitive-line.md). The first article compares full common raw lattices on the same integral target basis. The second keeps one fixed primitive full-output line and compares actual overlapping pair sections in the same counting form.

No external input is required. Run the standard-library Python 3 scripts in Bash from this directory:

```bash
set -o pipefail
{
  printf '%s\n' '=== Original common-target forest ==='
  python3 verify-forest.py &&
  printf '%s\n' '=== Counting cost on the primitive line ===' &&
  python3 verify-line.py
} | diff -u output.txt -
```

The forest script checks literal coefficient synthesis, unimodular sections, depth caps and prescribed changes. The line script checks the score-margin bounds, the literal pair witness costs 24, 29 and 24, the simultaneous squared cost 37, the unchanged volume-one full-lattice extension, and the integer-minor lower. The proofs supply the actual marked frames, ordinary/fresh distinctions and fixed counting hypotheses. The squared pair witness costs are upper bounds for the true pair optima, not assertions that those optima equal the witness costs.
