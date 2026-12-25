# Exact replays for the original clipped sheet pairs

The paired AP27FH papers are [the six-pair classification and the global pure allocation](../../research/foundations-rebuild/six-marked-sheet-pairs-and-the-global-pure-roster.md) and [the two full original graph rosters](../../research/foundations-rebuild/two-complete-original-graph-rosters-for-permitted-clipped-pairs.md).

Run from the root of a repository checkout containing the immutable stock commit `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`:

```sh
set -o pipefail
python3 computations/original-clipped-sheet-pair-classification/verify.py | diff -u computations/original-clipped-sheet-pair-classification/expected-output.txt -
python3 -I computations/original-clipped-sheet-pair-classification/verify-graph-rosters.py . | diff -u computations/original-clipped-sheet-pair-classification/expected-output-graph-rosters.txt -
```

The first exact replay uses Python 3 and SymPy. It reconstructs the physical tensor seats and the complete pure allocation. The companion uses the Python 3 standard library and verifies two independent complete graph rosters against the pinned stock. Both keep all 512 names exactly once. Their uncut result is at 2 and 7 only; the clipped lattice is exact as an integral subgroup on each stated observation. In particular the independent target is not the same for two singletons and for one singleton with sheet 0.
