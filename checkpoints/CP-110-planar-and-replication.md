# CP-110. Planar comparison, replicated arithmetic and arithmetic tests

15 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [CP-109](CP-109-adelic-bodies.md) · [Sources](../references.md#cp-110)

**Record.** Starting main and D head f79706b19f17f5e04f85eb6311859d4009144e6b. Serial continuation under D-019. Support S-020 unchanged at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone, no PR approval or merge. No formal verification or independent acceptance.

## 1. Seven cuts

[CP110-R](../research/intrinsic-comparison/seven-replicas.md) gives the actual inner directions by two integral Boolean matrices on a half of the words. A kernel-to-cokernel rank counts the simple scalar summands, with a separate trace test. For common amplitudes across orientations, **every** finite list of raw tests on several signed packets reduces in the harmonic limit to a single packet of the combined variance. One can also reorganize amplitudes independently on each fixed orientation and amplitude ray. The coupling works before saturation in fixed finite local quotients. It gives no global index estimate on the old large lattice.

The direction of cross ratio $1/2$ occurs with **exactly half the dimension** on a replicated seven-cut diagram. Use three independent packets, retain the two signs on each and then add the signs. The single bad pair costs $(\log2)/8$ in outer normalization, sharp even mixing the residual lines. Thus assigning split arithmetic to every rationally split face after forgetting its parent fails in a generated diagram. The nonlinear sign operation is essential to this example. The same configuration has positive probability on every raw finite stage with at least three positions, without a uniform lower bound. For the uncoarsened Gaussian sums it is still open whether the normalized ranks in (3) have positive limit at a fixed scalar. Every rational graph type can be synthesized if arbitrary row expressions are allowed.

## 2. Compatible arithmetic

[CP110-D](../research/intrinsic-comparison/packet-arithmetic.md) keeps the actual indices on these sign packets. Any number of them may be used. There is one degree, all local measurements, injection and cut bounds and compatibility under arbitrary deletions, independent replication and packet changes of bases and amplitudes within the stated class. A quotient determinant removes the number of inactive blocks from the comparison. Up to 145 active packets **per column** suffice for the simultaneous ordered comparison. Up to 583 per initial step suffice for the successive inequality. These are sufficient ranges from CP099-D and do not bound the combined support. Forgetting the packet presentation, general mixed product-alphabet permutations and unrestricted Gaussian convolutions require further work.

## 3. Unrestricted planar arrays

[CP110-B](../research/intrinsic-comparison/planar-obstruction.md) and [CP110-P](../research/intrinsic-comparison/planar-selection.md) give a source-dependent derivation on the free coefficient part of Chapter 65. It includes arbitrary placements, crossings, synchronized sums, all grouped integral maps, scales and the single law at each prime. The output adds a bound at every common positional slope using the minimum relative entropy of a joint distribution satisfying all the marginal entropy requirements. The saving can grow without bound. Section 6 gives a polynomial extension with independent Archimedean changes of coordinates, tilts and radii on the same local law. At infinity one can work just with geometric remainder certificates. Parity networks have a sublinear number of exterior bits, and no Archimedean spectral law needs to be selected.

**Dependency boundary.** Neither OpenAI's adelic existence theorem nor its later simultaneous theorem is assumed. The derivation relies heavily on their earlier mathematical work, including the acceleration and controller construction under cube exclusion, blocked spectrum lemmas, binary code formula and two grid estimates. These are cited inputs, not independently verified here. The argument reconstructs the geometric obstruction and uses the free Witt labels and their norms. This is a proof on that operation system from the listed inputs. It does not derive planar geometry from Witt identities alone, supply a new independent route around the circuit argument or identify the resulting laws with all previously proposed local optimizations. Nor is the arithmetic field of arbitrary completed flags identified with that planar system.

## 4. Arithmetic consequences

[CP110-A](../research/intrinsic-comparison/orders-and-packets.md) gives a joint bound for generic prime losses and vanishing orders on polynomial charts. A divided Wronskian gives an explicit truncated mean-order inequality uniform in truncation. For an array of integral evaluations one may change the charged register at each prime under the maximal-response hypothesis, with the joint entropy saving of CP110-P. On the spectral side the Artin direction can be replaced by a normalized matrix coefficient. Under CP104-A's analytic inputs the sufficient tolerance increases by a factor at least the character degree. This does not prove that the centered prime sum meets it. Neither a general period-sheet descent nor an independent proof of a major application is asserted.

## Checks

Run from the repository root with Python 3.12.16 and SymPy 1.14.0, assertions enabled.

~~~sh
python3 computations/CP-110/check.py | diff -u computations/CP-110/output.txt -
~~~

[Source](../computations/CP-110/check.py) and [output](../computations/CP-110/output.txt). The run covered 155 sorting and tail cases, 72 pencil multiplicities compared with the reverse-map trace pairing, the six exact primitive indices, 198 binary code cuts, 21 quotient volumes, 25 divided Wronskians and rectangular contents, all six class averages for the standard representation of $S_3$ and 250 exponentiated scalar entropy inequalities. These tests are separate from the asymptotic arguments. They do not verify the cited network theorems.

## Next steps

1. Estimate the doubled pencil rank for the **raw** harmonic sequence at the middle quantile and then on an interval of thresholds. Count non-simple summands as well and test the sixth-root pencil. Keep the exact sign example as a control.
2. Transport the retained pair index across different packet factorizations. Extend quotient stability beyond the per-column ranges and treat relabelings mixing a product alphabet. Establish uniform control of prime and Smith tails before descent.
3. Audit the external inputs in CP110-B independently. Seek a replacement for the network compression step. Compare the selected prices with the fixed-star optimization and prove compatibility with the same completed flag lattices. Test sharpness of the polynomial tilt bound on actual marked arrays.
4. Test the order estimate on genuine moving orbit generators, and prove a centered upper bound at the improved Artin tolerance. Retain the window, primitive sum and other application obligations in the [live queue](../mailbox/CURRENT.md).
