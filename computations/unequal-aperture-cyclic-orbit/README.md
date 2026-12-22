# Unequal-aperture cyclic weighted Gram replay

This standalone check accompanies [AP-007.26s.1a](../../research/foundations-rebuild/unequal-apertures-on-the-cyclic-rectangular-orbit.md). It uses the original right triples and the actual low/high diagonal left leaf lists, with unequal Gaussian rank parameters (v=2/3, u=5/6, w=17/20). Their being in the strict score-margin range is proved in the note, not assumed from numerical normal tables.

Use Python 3 (standard library only; tested with **Python 3.12.16**). From this folder:

```sh
python3 verify.py > reproduced.txt
diff -u output.txt reproduced.txt
```

The script checks all 16 signed sector matrices, exact one-slot original label marginals, and every label capacity including the joint increment at the upper corner. It verifies the raw index rates at 2, 3 and 7. As a finite stress test it then uses nonfactorized rational prices and artificial deletions over **203** partitions of the six coefficient rows, **674** projected blocks, and **10,784** selected signed minors. It checks the completed minor determinants, full positive-semidefinite matrix domination, and the logdet inequality with exact rational arithmetic. The artificial deletions are not a model of the Gaussian cuts; the paper uses the actual primitive source leaves, original score thresholds, and exact-count padded orbit.
