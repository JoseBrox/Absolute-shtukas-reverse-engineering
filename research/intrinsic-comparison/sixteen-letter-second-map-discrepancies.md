# Two marked rank obstructions to the original second map

**Scope.** We rule out a second comparison isomorphism supported on two specified disjoint families of original signed packets while the first and fourth maps are held fixed. One obstruction is a rank discrepancy on a literal three-way intersection; the other is a rank discrepancy on the image of the fourth projection. This does not exclude couplings to other original packets or give a global obstruction.

Let X₂=A₂, P₃=A₃, and take the literal three-mark word W=A₄∩A₉∩A₁₂, all labels carried by head 2. At any residue field, an integral restriction of the second projection q₂ giving an isomorphism P₃→X₂ and preserving the original K₂ marks injects P₃∩W into X₂∩W. The rank discrepancy D(W)=dim(P₃∩W)−dim(X₂∩W) must therefore be nonpositive, with no arbitrary assertion that the inverse preserves W. This even applies if intersections are formed after residue reduction: the primitive full map reduces to a unit, and carries on each individual original mark preserve their actual intersection.

A stronger equality holds for the fourth positive sector X₄=A₄. Both P₃=A₃ and X₂=A₂ themselves belong to K₄, so the actual fixed q₄ preserves them by its proved native carry. If q₂ commutes with q₄ and is a unit between those spaces, it is an isomorphism of their restricted q₄ idempotents. Hence it maps their actual intersections with X₄ *onto* one another, because these are exactly the images of their restricted idempotents. This is valid at residue 2 as well (use the image of the idempotent, not a division by 2). Thus D(A₄)=0 even for a standalone coupled comparison in the stated gauge.

## Reconstructed literal rank data

Write E for each actual exceptional rank-44 graph–coordinate packet and D for the accepted clean rank-96 H24 class [3,5,9,2]. The displayed ranks are actual source→target:

| packet/sign | W | A₄ |
|---|---:|---:|
| E primal | 9→4 | 11→4 |
| E true dual | 10→13 | 15→20 |
| D primal | 0→0 | 8→4 |
| D true dual | 16→18 | 32→40 |

The same E row occurs on all 24 exceptional packets. D has twelve actual original H24 cosets, and nowhere shares a decorated chart type with E, the four newly accepted clean classes below, or the three 296 donor classes. The exact companion determinant checks are inherited from the pinned construction replays, which the reader can run with these very charts.

For paired signs, retaining α units of E and β units of D gives D(A₄)=2α−4β and D(W)=2α−2β. Exact q₄-sector preservation would give α=2β; injectivity alone on W then gives 2β≤0. Thus there is no nonzero standalone q₂/P₃ unit on this paired E+D support with the first/fourth maps fixed and all marks carried, even with arbitrary cross-mixing inside that support. This does not claim reverse preservation of W merely from a standalone unit. If all E is used at its fixed paired original weights and D is the only added template, total source=target already forces D primal and dual weights equal (each individual packet's total charges are +12 and −12).

The four disjoint H24 classes [1,2,12,4], [1,2,12,5], [1,2,12,6], [1,2,12,7] have W primal 0→0 and true dual respectively 24→19,20→15,24→23,20→15. Each has A₄ primal 6→4 and dual 46→48. Thus each matched-sign addition has zero A₄ charge and strictly positive W charge +5,+5,+1,+5. Adding any of these paired supports does not cure the stated obstruction. A complete original shear-invariant packet has zero discrepancy on both words by the actual physical shear 2↔3 fixing K₂. No conclusion is asserted about arbitrary scalar remnants or previously unclassified mixed donors.

## Global marked transfer and the alternative packet

On the entire original calibrated carrier, the actual physical shear 2↔3 exchanges X₂ and P₃ and fixes every K₂ label, hence fixes both word definitions. Their whole source/target ranks are equal at every field, so a global unit is onto on both restrictions. Restricting to a packet support, positivity of its charge on a word forces complementary outgoing rank at least that charge, and negativity forces incoming rank at least its negation. For the paired E+D support at any β, at least one of the two forced marked transfer ranks is ≥2α/3, since max(|2α−4β|,|2α−2β|)≥2α/3. These are ranks on two named restrictions, not a sum of independent directions on one common operator. In particular any reducing summand must have both charges zero. This statement does not require the global inverse to preserve individual packets.

The alternative rank-296 mixed five-pair packet would carry W dimensions 6→7 and, on its true annihilator, 4→22, yielding −19 across both. It cannot be added disjointly to the E allocation: the mandatory first graph frame [5,3,10,13] is the decorated class [3,5,12,11], all 24 raw members of which are already used by the 24 E packets in both physical signs. The other chart class representatives [3,5,12,14], [3,7,12,9] have no overlap with E. Therefore this published mixed packet needs an actual retile rather than supplying a free negative charge. This neither adds its previously reported q₁/q₄ coverage nor excludes other constructions.

## Exact verification

Portable replay [sixteen-letter-second-map-discrepancies.js](sixteen-letter-second-map-discrepancies.js) reconstructs original root/scalar marks from the three pinned replays, uses true annihilators and independent ranks over F₂,F₃,F₅,F₇; for the mixed 296 raw marks it reconstructs the tied-square OR directly from the four physical normal frames and genuine degree-one graph charts. It checks all 24 E rows and the exact D and clean data, and the canonical scope/inventory overlap. For the degree-one and scalar tables the independence of the field also follows from the raw generators: any set of graphic root lines spans a primitive forest sublattice after omitting cycles; sums of distinct root-hyperplane annihilators are the whole block over every field, and all full/empty/one-coordinate decorations are split. The mixed 296 numbers above have the four independent field checks; even one field suffices for an integral obstruction.

Replay with Node 18 or later from this directory, using the three named source scripts in this repository:

```sh
node sixteen-letter-second-map-discrepancies.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-degree-one-joint-first-fourth-conjugation.js
```
