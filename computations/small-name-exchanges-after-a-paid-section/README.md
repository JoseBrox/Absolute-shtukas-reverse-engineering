# Exact replays for the two-to-four name allocation obstruction

These scripts check the fixed rank-one AP26J benchmark with the original physical-pattern partition `{1,3} | {2,5,6} | {0,4,7}` and the AP26m.3b score cutoff and marked all-M row on sheets 1 and 3. They test changes to which original names belong to `{1,3}`. Neither a different partition nor a different cutoff or row is tested.

## Inputs and requirements

- Both primary verifiers use only the Python standard library. The recorded runs used **Python 3.12.16**. Run with assertions enabled (do not use `python -O`).
- The independent reconstructions additionally use **SymPy 1.14.0** for exact Hermite normal form and the inverse of each four-dimensional triangular basis. All remaining elimination is exact integer or finite-field arithmetic. Node.js is not needed: the AP26J verifier is read as data, not executed.
- `REPO` denotes the root of a repository checkout containing [`computations/three-original-pattern-blocks/verify.js`](../three-original-pattern-blocks/verify.js). The checked input file has SHA-256 `80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6`. In the unpacked standalone replay folder, the same relative input path can be supplied under any separate `REPO` directory. No other repository file is read by these four replay scripts.

## Primary replays

Run in the folder containing this README. Use `REPO=../..` if that folder is directly inside `computations/`; otherwise set `REPO` to the checkout path.

```sh
REPO=../..
python3 allocation-screen-verify.py "$REPO" > reproduced-two-to-three.txt
diff -u allocation-screen-output.txt reproduced-two-to-three.txt
python3 four-name-allocation-screen.py "$REPO" reproduced-four-forms.json > reproduced-four.txt
diff -u four-name-allocation-output.txt reproduced-four.txt
diff -u four-name-allocation-forms.json reproduced-four-forms.json
```

The first primary replay enumerates the admissible two- and three-change residue cycles and verifies all four row-screen survivors in the uncut target. The second includes both one 8-cycle and two edge-disjoint 4-cycles, allowing the two shorter cycles to share vertices. It finds **263,762** four-change allocations in the residue and charge screen. Of these, **64** have projected independent target rank below two. **95** pass the stated rank-two projected prime tests; each fails an uncut raw constraint. The JSON supplies an explicit nonzero annihilator for each: 94 selected certificates use 7 and one uses 2. This is a count of the chosen certificates, not of allocations failing exclusively at those primes.

The optional second argument of `four-name-allocation-screen.py` is the output path for the generated certificates. Pass a new filename to avoid overwriting the checked JSON.

## Independent reconstruction and certificate checks

```sh
python3 independent-two-three-check.py "$REPO" > reproduced-independent-two-to-three.txt
diff -u independent-two-three-output.txt reproduced-independent-two-to-three.txt
python3 independent-four-check.py "$REPO" reproduced-four-forms.json > reproduced-independent-four.txt
diff -u independent-four-output.txt reproduced-independent-four.txt
```

For the second independent command, `four-name-allocation-forms.json` may be supplied instead of the regenerated file. `independent-four-check.py` loads the arithmetic helpers from `independent-two-three-check.py` in the same folder; keep the two scripts together. The first independent replay checks all four two/three-change annihilators and reconstructs their ranks. The second checks all 95 four-change annihilators and reconstructs both primes' sheet ranks for one example at each selected prime. These independent checks reconstruct the raw offers and verify the certificates; they do not repeat the allocation enumeration.

## Reading the result

An exact uncut graph on the fixed partition, with the same rank-two comparison after the additional score and row, must replace **at least five** original addresses in the marked block. This does not show that five suffice and does not exclude comparisons in which the independent projected target has lower rank. The obstruction is integral; it arises before any payment by an original real determinant is tested.

The initial residue-margin screen uses ambient coefficient columns with the known original name factors removed. The final annihilators instead use **actual raw-target coordinates**: reinstate the original factors, express each offer in the literal triangular tensor lattice, and multiply by the least positive coefficient giving raw containment. The annihilators are statements modulo the prime in that raw lattice, not modulo the prime in the ambient physical coefficient space. They imply an ordinary ambient discrepancy by depth seven at the indicated prime; depth one is not asserted. Independent scaling of all offers is an enlargement of the single named-graph model, so failure of this enlarged span is an obstruction, not a reconstruction of a named section.
