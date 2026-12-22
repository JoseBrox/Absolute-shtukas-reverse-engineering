# Exact five-change obstruction for the marked AP26J block

This folder replays the [five-change obstruction](../../research/foundations-rebuild/five-name-exchange-obstruction.md). Keep the original three pattern blocks `{1,3} | {2,5,6} | {0,4,7}`, every original name exactly once at rank one, the full uncut raw targets, and the AP26m.3b score cutoff and two marked outputs on `{1,3}`. The replay excludes exactly five replacements in that marked block. Combined with the preceding obstruction through four, it proves that at least six are necessary for the new allocation's independently admissible **rank-two** target to be attained. It neither proves that six suffice nor excludes comparisons whose independently admissible projected target has lower rank. No real price test is needed for these excluded allocations.

## Requirements and original input

- The primary replay uses only the Python standard library. The recorded runs used **Python 3.12.16**. Keep assertions enabled (do not use `python -O`).
- The independent rational reconstruction additionally uses **SymPy 1.14.0** for exact Hermite normal form and the inverse of each four-dimensional triangular basis. Finite-field checks are exact. No JavaScript runtime is needed: the original verifier is read as data, not executed.
- `REPO` denotes the root of a repository checkout containing [`computations/three-original-pattern-blocks/verify.js`](../three-original-pattern-blocks/verify.js). The checked input SHA-256 is `80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6`. This is the only file either script needs from the checkout. The independent script separately needs the primary replay's text output.

## Reproduce both checks

Run in the folder containing this README. Use `REPO=../..` if that folder is directly inside `computations/`; otherwise set `REPO` to the checkout path.

```sh
REPO=../..
python3 verify.py "$REPO" long pair > reproduced-primary.txt
diff -u output.txt reproduced-primary.txt
python3 independent-check.py "$REPO" reproduced-primary.txt > reproduced-independent.txt
diff -u independent-output.txt reproduced-independent.txt
```

The `long pair` arguments select the full replay: one simple alternating 10-cycle, or the union of an alternating 4-cycle and a 6-cycle. In the latter case the cycles must be edge-disjoint, but may share vertices. The same full replay runs if both words are omitted. Two anchor choices independently obtain the same **3,549** distinct projected-screen survivors. Of these, **3,545** fail the least-multiplier gcd test and the other **four** have an explicit raw-target obstruction modulo 7. The independent replay constructs the true target bases from their AP26B generators, checks all **1,024** marked-block multipliers, and verifies all four sparse forms, raw ranks and normalized mod-7 matching obstructions. It does not rerun allocation enumeration. `output.txt` may be supplied instead of the regenerated primary output to check the archived forms directly.

## Why the multiplier test applies

For each block, strip the original factor `14^k` from every named ambient row. The remaining matrix is integral. Uncut raw equality implies that the sum of `k` in that block is at most 192 times its number of sheets. The global sum over all original names is exactly the sum of those upper bounds. Thus equality holds in every block and the remaining normalized ambient determinant has absolute value one. On each sheet the original graph coefficient of each name must clear that literal offer's raw-coordinate denominators. A common prime in the least multipliers at both sheets of `{1,3}` would divide both actual coefficients, so it would divide the entire normalized integral row. This contradicts determinant one **even when primitivity of the source line is not separately assumed**. These inferences use the fixed block model and every original name exactly once.

The final raw certificates instead use the true weighted offers, expressed in the original triangular tensor lattice and multiplied only by their least admissible integral multipliers. Reduction is in that raw lattice modulo its own prime multiples, not in the ambient physical coefficient space modulo 7. The raw failure is visible in ordinary ambient reduction no later than depth seven at 7; equality of first failing depths is not asserted. The separately scaled pure offers are an enlargement of the named-graph model, not an actual named section.
