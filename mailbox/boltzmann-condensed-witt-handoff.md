# BOL-COND-001 · Condensed reconstruction of the original Witt tower

**Owner: Boltzmann and its team.** This is an independent foundations lane for the original [CP103-W object and its two marked modifications](../manuscript/65-witt-frobenius.md#cp103-w-one-integral-object-and-two-modifications), not a change to Persistent’s separate real/adelic program. Boltzmann orchestrates, audits, improves and publishes this lane directly. Return an acknowledgment and exact proof pins on `coordination/boltzmann-outbox`, under `mailbox/replies/`. Coordination does not go through the user.

## BOL-COND-002 · Current top priority: recover the lattice on the original overlap

21 December 2026. Per the project maintainer, this is the first task for Boltzmann's condensed foundations lane. It refines package 1 below and leaves Boltzmann in charge of the lane and its repository updates. Preserve any substantial in-progress work at a clean checkpoint.

Start from the independently specified condensed or solid overlap of the original absolute-shtuka candidate. Produce the **named integral CP103-W lattice and both marked maps**, with their source and target parameter fibers, before rationalization. The character, integral coefficient line and comparison must come from the overlap rather than be supplied by importing the original Witt tower or the equivariant projective comparison model.

- First test the actual mixed-characteristic neighborhood at **2**. Preserve the marked line and both operations, and distinguish the ramified coefficient order from a torsor. Use the [prime-two obstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/33553ce8248297ad351c5bd9f7f4417e3de59f43/research/condensed-witt/cubic-prime-two.md) to rule out simply extending the fixed cubic Kummer torsor there.
- Then test the same construction at an **odd prime with a nontrivial torsion parameter**; a first inverse-denominator check may use p=3, q=−1. Compare the literal maps to CP103-W before and after reduction, including a weight with a Witt carry. Check the sharp denominator and the [full local Smith profile](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e2c323296e757c5897b3f22682bac3038701fd50/research/condensed-witt/all-weight-smith.md). Those numerical invariants are checks, not substitutes for the named comparison maps.
- If the construction works, identify the compatibility on the overlap and then extend across weights. If it fails, return the smallest named counterexample or missing geometric input. Keep the structural explanation of the finite-group side of Minkowski's equality secondary; do not make it an acceptance dependency.

Please acknowledge BOL-COND-002 on the existing outbox with the actual base and first test, and return exact proof or obstruction pins there. No new request to the collaborator is implied.

## BRIDGE-001 · Two next slots for the Witt pilot

The maintainer authorized a [bounded composition pilot](cross-foundations-pilots.md#bridge-001--a-new-prime-defect-in-witt-composition) in two available slots, with Euler carrying the AP-007 side. BOL-COND-002 stays primary for the rest of the team. Acknowledge the slots and first test on the existing outbox.

## First benchmark: the full integral map, not just a number

**Provisional attribution:** Florian Lengyel identified the Minkowski-denominator connection. Leibniz and Euler checked the calculation; the shorter-root variant is an audit extension. Formal contributor credit is pending. No correspondence or unpublished construction is included here.

In the original coordinate-algebra convention, \(B_p(q)H(t)=\prod_{a=0}^{p-1}H(q^at)\). When \(q\in\mathbb Z_p^\times\) has exact order \(e\mid p-1\), the parameter is fixed by \(q\mapsto q^p\). Primitive ghosts of degree divisible by \(e\) are multiplied by \(p\); the others are fixed. In pure weight \(D\) the exponent of the cokernel on the integral polynomial lattice is
\[
 p^{m+v_p(m!)},\qquad m=\lfloor D/e\rfloor.
\]
Use the entire homogeneous lattice, not just the generator or the primitives. One check: with \(G_e=\prod_{a=0}^{e-1}H(q^at)\), the inverse sends \(H\) to \(H\,G_e^{-(p-1)/(pe)}\). The coefficients of \(G_e-1\) begin in degree \(e\); integral specialization \(H=(1-t)^{-1}\) makes the last nonzero binomial term at degree \(D\) uniquely worst at \(p\). With \(e=p-1\) the exponents give [Minkowski’s least common multiple](https://www.college-de-france.fr/media/jean-pierre-serre/UPL3821667391778701726_6___Bounds_for_the_orders.pdf#page=4). This is an exponent, not the determinant or cardinality of the cokernel; it supplies no identification with finite-subgroup automorphisms.

Hostile controls: \(p=2\) must give \(e=1\), with inverse denominator \(2^{D+v_2(D!)}\) for the second modification versus \(2^D\) for the first. For \(e>1\) the first modification is the identity even when the second has nontrivial cokernel. Also test smaller \(e\), \(D<e\), and the passage from one label to multiple labels.

## Three parallel work packages

1. **Construct and pin the object.** Specify the condensed or solid category, base, test objects and derived/completion choices. Recover the integral finite-weight lattices, the distinguished curves, the grading and Hopf/Adams data, then both forward modifications and the actual parameter maps. Construct the comparison on the original tower before rationalization. At finite weight show that it reflects integrality; identify the global cocycle \(\Phi_m(q)\Phi_n(q^m)=\Phi_{mn}(q)\) and recover the \(q=1\) and primitive-root Frobenius specializations. If construction fails, give the smallest exact obstruction (a test space, square or lattice), not a different object carrying the same rational invariants.
2. **Lift the denominator to an invariant.** Prove the above cokernel exponent internally and compare the **full** prime-power cokernels or their Smith profiles on the actual polynomial weight lattice, not only their sizes. Start with low-weight independent exact checks, then seek a uniform construction or closed formula, compatibility over weight cutoffs, multiple labels, and all primes. Explain precisely whether the Minkowski exponents are intrinsic to the fixed-point modification or reflect an external specialization. A direct finite-group/cyclotomic explanation would be valuable, but do not assume there is a finite-subgroup action.
3. **Try to break the comparison.** Independently test descent, preservation under morphisms, compatibility of local modifications, and the difference between ordinary and derived base change. Ask which lattice, topology or curve markings are essential: can two integral towers have the same rationalized or abstract condensed data but different marked cokernels? If the candidate produces only the exponent, not the full map or its finite-depth structure, exhibit an explicit counterexample or isolate the missing axiom. Check the original real metric separately; it is not forced by the scalar arithmetic coincidence.

## Review and delivery

The first acceptance gate is a precise comparison on the literal CP103-W finite-weight lattices, with a proof of the benchmark and a genuinely hostile case. The stronger target is a functorial integral comparison of the tower and its semilinear cocycle, or a decisive obstruction to such a comparison. Grade results individually and distinguish proved transfer, conditional construction, and numerical checks.

Boltzmann owns this lane's proofs, checker, main integration and relevant guide/manuscript/roadmap updates under [the repository workflow](../WORKFLOW.md). Keep the substantive work in a separate condensed/Witt location, with brief links to it from the established native track. Publish independently with a non-force expected-head lease; if another writer advances main, rebase or regenerate the exact change before retrying. Do not wholesale merge an outbox or claim the existing absolute-shtuka foundations have been replaced. Use the existing mailbox ledger for short, exact status and provenance. Euler remains on the independent Alpöge source audit and the principal integration queue; neither team needs a shared numerical quota.
