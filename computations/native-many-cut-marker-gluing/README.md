# Original score-cut gluing

This directory accompanies [Anchored gluing on original marker windows](../../research/foundations-rebuild/anchored-gluing-on-original-marker-windows.md) and [Three original windows with only pairwise marker lifts](../../research/foundations-rebuild/three-original-windows-with-only-pairwise-marker-lifts.md).

From the repository root, run:

```sh
node computations/native-many-cut-marker-gluing/verify-anchored.js
python3 computations/native-many-cut-marker-gluing/verify-obstruction.py
```

Both scripts use only their language's standard facilities. [output.txt](output.txt) preserves each program's stdout under a separate heading.

- **Anchored gluing.** The checker verifies the seven nonempty subfamilies on the same 81 coefficient rows, using the actual literal sign masks. Its JSON rows give the reading bitmask (minus, middle, plus in that order), number of admitted pure signs, rank modulo 3, and number of factors equal to 3. It checks 567 explicit full coefficient lifts, 210 prime-depth lengths, and 45,052 sign margins in the growing examples. The proof gives equality after gluing only on the stated full marked target, with an actual common pure sign and the original nuisance paths.
- **Pairwise obstruction.** The checker verifies 16,380 literal corner tests, 15 whole-coefficient pair expansions, the rational support margins, and 79,068 residue checks at 2, 3 and 7. The exact annihilator concerns one fixed primitive full-coefficient line, not the Smith form of the whole array. Reducing the ordinary target intersection gives zero; ambient reduction before restricting to the line and the fresh reduced source test instead give the annihilator.

The finite checks do not replace the original score-band, no-spill, or ordinary source arguments. Neither comparison supplies a physical metric or a full-carrier density estimate.
