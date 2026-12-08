# CP-043 — Exact reduced-support relative determinant and coefficient shortness obstruction

**Track:** F0.5c-D, coordinated with C under CP-041; issue #10. **Starting main for research:** b54c6c698c62209442c26736cf581ad907447624. CP-042 was concurrently allocated to the projection/inertia/smoothing continuation. **Dependency:** AP19–20 at 8c3f1cf5336cc7148de23c90508220b1b1c821a7, and CB2. Neither C nor the cornerstone research branch is merged or modified here.

[CB5–CB8](../research/grh-comparison/04-reduced-residue-carrying.md) form a reduced modification of the actual AP19 image lattice at every active prime, with one residue congruence per weight. The exact relative determinant supplies the full reduced radical to the power of the retained weight count, up to a possible dyadic factor. A fixed-coordinate version has explicitly bounded correction indices. A rational selection has exponent equal to its projected rank in each channel. Its relative determinant has no Hodge-height term.

The same calculation bounds coefficient-metric successive minima. On (1,p-1,p), with p a prime >32, every vector shorter than p/2 lies in at most half the rank, uniformly in the weight count. Minimal-dimensional full-support selections have a scalar carrying lattice. These obstructions exclude a direct coefficient-metric short-column argument, not a genuinely different Hodge comparison.

Executed `python research/grh-comparison/check_reduced_residue_carrying.py` with Python 3.13.5 / SymPy 1.14.0:
- 256 local image-exponent cases (primes 2,3,5,7 and bounding exponents 0–3).
- 288 exact HNF/reduced-image enumeration cases (primes 2,3,5, matrices 1–3 by 1–4, eight trials per size, seed 422026); in 164 cases ambient reduction lost image rank.
- 979 primitive triples, both positive inputs at most 40; 2,934 synthetic diagonal lattice models; 157 prime-family examples below 1000.
- Script SHA256: 784f5294aeefada5dc2d6a9dc8d44c0b4995045c78b0eb6e4eda7ed9a0c6934e.

These are finite exact tests of the indicated arithmetic and elementary lattice identities, **not** tests of actual Galois cohomology, real regulators, or integral filtered comparison. Proofs rely on the previously audited AP19 and CB2; independent expert review remains pending.

## Next steps

1. C: establish real regulator nondegeneracy and metric comparison on a rational surviving class space, tracking channel ranks/weights via CB5; compare full integral filtered and monodromy realizations, including wild 2.
2. A: continue noncollapsed central-sensitive q-Witt comparisons; do not identify their classes with C's without a proof.
3. D: construct independent absolute Hodge covolume and shortness estimates for the same object, using the exact reduced-support relative determinant without paying a linear coefficient-metric carrying loss. Obtain a genuine weight-changing comparison to AP4's rank-one target.
4. Retain the epsilon-height gate and original GP/F0.8 open statuses. No major theorem is promoted.
