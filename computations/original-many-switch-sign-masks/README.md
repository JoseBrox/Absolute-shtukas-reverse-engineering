# Exact replay: original many-switch sign masks

This single replay package accompanies [Many original switches on one summed score cut](../../research/foundations-rebuild/many-original-switches-on-one-summed-score-cut.md) and [Cubical lattices and primitive-line clocks](../../research/foundations-rebuild/cubical-lattices-and-primitive-line-clocks.md). The first article constructs the physical score masks and proves the tests on arbitrary original sources; the companion isolates the literal integer synthesis and the common-source residue law.

Run these standard-library Python 3 scripts in Bash from this directory. No external input is needed.

```bash
set -o pipefail
{
  printf '%s\n' '=== Native summed-score masks ==='
  python3 verify-native.py &&
  printf '%s\n' '=== Cubical coefficient lattice ===' &&
  python3 verify-cube.py
} | diff -u output.txt -
```

The native script checks rational margin bounds, 16,392 literal joint endpoint sign tests, a noncentered three-marker singleton mask, and 270 primitive-line residue clocks. The cube script checks finite integer synthesis, reduction and primitive-line examples. The proof, not either script, establishes the original marked input projections, the unchanged left test and the ordinary-to-fresh interpretation. At odd centered arity the full target has a missing free direction, not a higher power-of-three Smith factor; the separate primitive-line test can retain several exact residue digits.
