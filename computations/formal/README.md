# Lean certificates for selected parts of CP-372 and CP-373

These files verify components of the written results; they do not
formalize the whole project or add a new arithmetic result.

- [CP-372 Gaussian fibre](cp372/GaussianSameFibre.lean): primitive
  minor, cancellation-free kernel reconstruction, complex
  dominance and the exact wedge boundary. The projective-height
  interpretation, ideal sieve and source condition remain written
  arguments.
- [CP-373 local closure](cp373/LocalProductDefect.lean): the product
  identities over any commutative ring, containment and exact
  realization of the product-defect ideal with a fixed factor.
- [CP-373 long totals](cp373/LongTotalObstruction.lean): the
  off-diagonal incidence constraints, additive obstruction map,
  surjectivity and its quotient by the kernel. The identification
  of the physical chart graph is not part of this certificate.
- [CP-373 cut and unit checks](cp373/UnitalAndCut.lean) and [finite
  masks](cp373/FiniteMonicMasks.lean): the crossed-short two-bit
  criterion, unital colon identity, and the [generic monic shift and defect masks](cp373/MonicShiftImage.lean), and concrete
  first-layer/moduli checks, not a formalization of all finite
  depths, marked reciprocals or real tensor structures.

Tested on Lean `v4.34.0-rc2` and Mathlib revision
`85e3a25e006c35636f0e53b5a743ea0b3a856fb14`.
From a prepared checkout of that Mathlib revision with the project
repository path in `REPO`, run:

```sh
for f in "$REPO"/computations/formal/cp372/*.lean "$REPO"/computations/formal/cp373/*.lean; do
  lake env lean "$f" || exit
done
```

The audited declarations report only standard Lean axioms
(`propext`, `Quot.sound`, and `Classical.choice` where used).
No `sorryAx` or custom axioms are used.
