# Condensed Witt tower

[Audited contributor face-order series](face-orders-contributor-audit.md): exact interpolation and composition, tame composite closure, and wild support with first detecting ambient cap. These are separately credited supplied-coordinate results, not an intrinsic overlap construction.

[External endpoint-content comparison](one-letter-endpoint-content.md): a published coefficient gcd formula on the supplied one-letter input, a different invariant from the inverse denominator and the native Smith list.

The original [Witt tower](../../manuscript/65-witt-frobenius.md) has two different marked maps. This workstream asks which integral data a condensed reconstruction must retain. It is separate from the first-definitions foundations program.

For the integral order, read [proper-subset evaluation](proper-subset-evaluation.md), the [conductor and intermediate orders](proper-face-conductor.md), and [recognition by an integral coefficient functional](integral-pushforward.md). The [native paper](../../manuscript/print/native/manuscript.pdf) includes the proofs. These tests use a supplied overlap or marked algebra. The intrinsic construction is still open.

Start with the [finite-weight comparison](finite-weight-comparison.md). It fixes the site and topology, keeps the two original maps and the parameter pullbacks, and computes the full Smith factors up to the first Witt carry. The [exact replay](check-native-smith.js) verifies the low-weight examples in the original complete-symmetric-function basis. Run `node research/condensed-witt/check-native-smith.js` from the repository root.

The [all-weight Smith formula](all-weight-smith.md) now gives the complete local lists for every forward index at the stated roots of unity, including zero factors when the parameter changes. It reduces the integral Witt map to Evseev’s theorem on the modified Hall pairing and checks 360 native matrices.

The [varying-parameter comparison](varying-parameter.md) gives a continuous integral normal form over each stated residue class. Away from the cyclotomic collision, the finite-weight cokernel is a constant condensed family. At collision it records the actual varying ghost factors and the rank drop.

The [common change of coordinates](coherent-marked-comparison.md) works for both markings and all compositions, including the missing dyadic residue class. It computes the first integral collision block and exhibits the distinct rank behavior of the two maps at −1.

The [formal-disc calculation](dyadic-formal-disc.md) distinguishes the two maps by their derived reductions at every depth, even though their characteristic-two determinant orders are equal.

The [collision profiles before the second carry](collision-window.md) give full Smith lists in the two-generator range, both at nearby odd-prime points and on the characteristic-p formal disc for indices prime to p.

The [trace-and-norm construction](trace-norm-overlap.md) recovers both maps from one finite free algebra and computes the integral defect of its split presentation. It requires the original geometric progression as input.

The [composition comparison](algebra-composition.md) is associative on the finite algebras themselves. It gives the determinant of the comparison and its full cokernel at \(q=1\), where composition need not be an isomorphism.

The [adjoint of composition](composition-adjoint.md) is defined by the normalized integral functionals on the supplied algebras and commutes with specialization. In the rank-four example modulo two, its image is the two-dimensional kernel of the forward map and the forward composite is zero.

**Priority: [construct the overlap and its integral lattice intrinsically](intrinsic-overlap-test.md).** Recover both markings and distinguish the split and nonsplit specializations without supplying the progression or the lattice. The quadratic test explains why the two operations alone cannot select the lattice.

The [three-point evaluation test](three-point-evaluation.md) shows that the three actual pair rings and both markings still miss the common integral lattice. It isolates the second divided difference and the first detecting prime-power window.

The [proper-subset test](proper-subset-evaluation.md) shows that even all proper faces can miss the final integral condition. On the geometric progression it gives the exact loss at every depth and index, including wild collisions. It also gives a local criterion for recognizing an independently supplied marked order.

The [proper-face conductor](proper-face-conductor.md) gives the last condition as a single square-zero boundary coordinate over the Laurent base. It classifies the intermediate orders and exhibits ambiguity at mixed-characteristic intersections.

The [construction from a marked probe](marked-probe-algebra.md) gives an initial integral algebra without specifying a progression or lattice, provided the proposed object supplies the named test and markings independently.

The [index-two recognition test](recognizing-witt-markings.md) forces both full families from the two quadratic probe checks, prime-index augmentation checks, and exact composition laws on an independently supplied overlap.

[Integral probe detection](integral-probe-detection.md) proves that the named series determines each graded Hopf marking even over torsion and nilpotent bases. It removes the separate comparison on arbitrary series from the marked-probe construction.

The [cyclic quadratic construction](quadratic-orbit.md) generates the higher integral lattices and both maps from one rank-two object and the series functor on a supplied overlap. The orbit image need not commute with specialization.

The [projective-geometric model](projective-k-theory.md) obtains the integral lattice from equivariant K-theory, with both markings and the composition pullback. It is an independent geometric benchmark, not an identification with an absolute-shtuka overlap.

The [torsion-disc test](torsion-discs.md) rules out identity completion as a global substitute. It describes the missing odd-prime fiber and the exact local compatibility under power pullback.

[Finite cyclic restrictions](cyclic-restrictions.md) recover each prime-to-p torsion disc and both marks in the projective model, including all mixed-characteristic depths. The required restriction system on an absolute-shtuka overlap is not yet constructed.

[Laurent descent](cyclic-descent.md) separates compatible finite cyclic data from an algebraic overlap and gives two sufficient descent tests: rational Laurent regularity or continuity on the complex circle.

The [finite cyclic energy test](cyclic-energy.md) expresses Laurent descent by bounded adjacent differences at cofinally many orders and gives an explicit support bound.

The [reciprocal parameter test](reciprocal-parameter.md) shows that the two abstract marked families cannot distinguish the two Laurent orientations. Fixing the weight-one probe rules out the reciprocal identification.

The [line-element construction](line-element-marks.md) recovers the parameter internally in a big Witt special lambda-ring and generates both markings from a single line element. An independently defined object must still supply an integral comparison with enough line elements.

The [finite-jet companion test](companion-jets.md) gives a sharp rank bound for fullness at each cutoff and identifies when a finite flat splitting cover cannot be replaced by a profinite cover with fixed coefficients.

The [semilinear return test](semilinear-return.md) shows that an unframed Frobenius-semilinear line need not retain the one-step scalar required by the literal markings.

The [ordered transport test](parallel-transports.md) recovers a frame-independent scalar from two genuine maps with shared endpoints. It separates tensor power pullbacks from successive Frobenius returns.

The [labelled cubic coefficient line](cubic-coefficient-line.md) gives an actual ordered pair in the existing coefficient lattice. Its single cyclotomic parameter distinguishes split and nonsplit Witt algebras at two different places; it does not supply the universal overlap.

The [Kummer extension](kummer-towers.md) enlarges the cubic coefficient example to finite parameter schemes, including wild nonreduced parameters. Restriction of an induced torsor retains the degree-one line; the ordinary further-root tower does not.

The [induced torus model](induced-torus.md) produces an actual algebraic Laurent parameter from extension of one fixed torsor. It recovers the finite restriction systems and both literal markings in that model; identification with the proposed condensed overlap remains open.

The [ramified prime-two test](cubic-prime-two.md) proves that the cubic torsor cannot extend over the original base at 2, although its line, both marks, and the split Witt fiber survive.

The [varying cubic multiplication](varying-cubic-multiplication.md) extends the Laurent family through 2 by allowing the cubic multiplication at one endpoint to vary. It gives actual algebra maps, not fixed-endpoint automorphisms.

The [maximal lattice at 3](cubic-prime-three.md) rules out fixed power-coordinate scaling at \(q=-1\), and obtains a varying maximal endpoint by normalizing the explicit cubic family. On fixed endpoints the algebra transports reduce to three distinct actions on the maximal order, although the two residue Witt maps agree. The largest sign-stable sublattice is the power order, and the smallest stable enlargement introduces a pole on the marked line. This is a coefficient-model comparison, not the original condensed overlap.

The [marked linear centralizer](cubic-marked-linear-transports.md) shows that the sign obstruction survives after forgetting multiplication if the maps still retain the cubic action on the fixed maximal order.

The [marked middle lattice in Witt composition](witt-composition-middle-digit.md) locates the new 3-primary digit on the original cubic source power in both bracketings at \(q=1\). It gives a fixed-fiber input for the cross-foundations pilot, not its AP-007 realization.

The [physical face tests](cubic-marked-face-two-physical-interfaces.md) recover the final cubic coefficient on a specified associated graded but lose the genuine middle there. The [ordered word successor](cubic-middle-native-operator.md) preserves the two middle marks on one literal face of the raw bit register; the second face and the named tap give separate obstructions. These are scoped tests, not a scored AP-007 overlap.

The [raw two-leg lift](two-raw-cubic-legs-on-the-sixteen-letter-register.md) uses the actual fourth bit and the retained label mean to carry the distinct middle signals and divided read. The [score-deletion test](cubic-fourth-bit-scored-deletion.md) shows that the same label mean misses the full score, and the [retained-suffix comparison](cubic-marked-read-with-retained-fourth-bit-score.md) recovers a specified limiting scored observer while keeping the prime normalization on the marked source graph. Neither statement gives an unrestricted scored overlap.

The [coupled two-row test](cubic-marked-suffix-two-row-scored-test.md) detects a limiting geometric score that is lost under fourth-bit deletion or any fixed pairing of the four columns. Its [finite label route](cubic-multirow-prime-interface.md) preserves both 3-primary incidences on reachable outputs and gives an extra divided digit for the marked scalar under the true first-image condition. The finite route does not give a prime-volume comparison for the full word space.

An [integral pushforward](integral-pushforward.md) offers a second recognition test: the normalized highest-coefficient functional pairs the native order perfectly with itself and detects every larger order. The projective model supplies it; the original overlap still must.

Other open questions: the higher integral carry blocks near a collision and an intrinsic account of the marked curves and the real metric. The finite-weight transport does not settle those questions. See the [scope and attribution](../../mailbox/boltzmann-condensed-witt-handoff.md).
