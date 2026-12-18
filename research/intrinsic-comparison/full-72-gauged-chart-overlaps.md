# Exact named overlaps of the order-72 gauged chart family

Use the mirrored [CP-276/CP-283 ledger](full-six-disjoint-folded-rechart.md) and the [common two-anchor gauge](folded-all-six-transition-gluing.md). On each matched block the signed \(S_3\) acts on its actual paired middle basis and fixes the extremes. Let \(S\) be the common target shear gauge, and transport the complete 224-mark chart by \(S\rho'(g,h)S^{-1}\) for \(g,h\in S_3\). The external physical label action transports the three nonzero binary forms in each block accordingly. This specifically uses the **signed lift**, not the original CP-283 oriented lift or the separate actual site swap with incidence-register permutations. The mirrored whole-block exchange conjugates the two local actions and the two gauges, and preserves the original 224 named set. Thus the action has order 72. We count exact overlap as **same physical partition up to its output names, and the same actual rank flag**.

## Actual overlap criteria

The [checker](../../computations/check_full_72_gauged_chart_overlaps.py) first tests equality of partitions on the actual sixteen words. It applies the following rank tests to each alias, not merely a test of equal covariance norms.

* **Pure flags.** The same 24 pure flags occur in every chart, transported as actual diagrams. Each block contributes no flag, one of its three actual bits, or the joint.
* **Splits.** The common gauge fixes every old diagonal split and its literal carries (a pure target added to a moved source cannot lower the grade). Thus comparing a transported split to an old split amounts to comparison under the signed pure map. On pure corner words that map is the identity, and subtracting the grades of the minus and plus targets of a mover recovers \(4\sigma r_{ij}\) for a split oriented at that mover, and zero for other movers. The varied minority choice distinguishes the incidence and bias irrespective of constant bit/compensator scores. On the actual matched middle rows the residual grades are scalar and remain so under transport. Within each block a split with structural coefficients \((c_i,c_j)\) versus \((d_i,d_j)\) is equal exactly if the sums and absolute differences agree, and, if the difference is nonzero, the local permutation takes the actual higher literal ray to the new higher literal ray. Indeed pure corner grades read the sum, the two middle grades are opposite differences apart from a common shift, and their higher line is \(e_{+-}\) for positive difference and \(e_{-+}\) for negative. These block tests suffice in the tensor of middle and corner rows, where residual grades on each matched middle are scalar. Any distinct higher rays are distinguished integrally because two distinct rays have unit determinant.
* **Singleton raw identification.** Associated grading over the actual \(J_A+J_B\) recovers raw flags: original and gauge shears strictly raise that joint. The signed group preserves it. On pure corner targets the signed map is identity, and target-minus-target grade differences are \(8p\) times the signed incidence of the active singleton endpoint, zero at other movers. The physical alias of a singleton cannot match its actual raw flag if its two endpoints or old phase signs change. Any added spectator score is constant on the target pair and does not affect this test.
* **Own singleton phases.** The raw own singleton is scalar on the two actual synchronized sources and over its other block's middle slots. Its five old spectator choices (none, the other block's three pure bits, their joint) are permuted as named carries. In the common gauge the remaining source-to-low graph on the old same-grade pair, modulo its admitted high targets, has diagonal entries \(b_\sigma-b_+, a_\tau-a_+\) for own label \((\sigma,\tau)\). In fact subtracting the gauge removes the outer-plus status times the sum of the two targets, and only its low component remains. The two entries are zero at plus and units otherwise, for either ordinary selectors or rich statuses. The local signed map fixes the targets and preserves this cut exactly when it fixes each nonzero row of this graph map. Hence identity retains all four own phases, either anchor fold keeps \(++\) and the other phase with that anchor positive, and every other local element keeps just \(++\). The checker verifies the actual small signed matrices, including that a changed source row has a unit discrepancy, and the physical phase-fixed requirement. A different spectator alias cannot conceal a mismatch: both sides reduce the same chosen spectator grades, where the carry is a constant shift.
* **Cross singleton.** For a physical alias with unchanged endpoints and phase, in each block the old event allows only identity if the partner is carried; if not carried it allows identity or the anchor fold fixing the used endpoint. This is checked on the actual partitions. These admitted aliases are actual: the gauge at the unused site is inactive for this singleton, raw middle grades are ordered anchor-high by the CP-276 source band bound, and its active anchor shear commutes with signed fold. That shear changes only the anchor-minus source by an old \(++\) target, whereas the fold adds the unsheared matched source to that source and fixes the targets. Its other-site shears are internal to pure corners of this block. This proof works on both blocks for the concurrent folds.

Each primitive match in these tests is a comparison of actual cuts, and the failing low-target or different-ray tests survive every residue field. The term "same" refers only to the fixed orientation, statuses, and row/fill gauges specified here.

## Counts and universal common marks

Use local pure permutation order \(012,021,102,120,201,210\) (the two anchor folds are \(021,210\)). The counts of common named flags for relative \((g,h)\) are
\[
\begin{pmatrix}
224&122&65&61&61&122\\
122&76&47&45&45&76\\
65&47&34&34&34&47\\
61&45&34&34&34&45\\
61&45&34&34&34&45\\
122&76&47&45&45&76
\end{pmatrix}.
\]
The corresponding physical-alias counts are
\[
\begin{pmatrix}
224&132&224&132&132&132\\
132&96&132&96&96&96\\
224&132&224&132&132&132\\
132&96&132&96&96&96\\
132&96&132&96&96&96\\
132&96&132&96&96&96
\end{pmatrix}.
\]
The full 72 matrix action therefore yields 36 distinct embedded charts, with the whole-block exchange as the exact stabilizer of the original named mark set. The universal intersection is **34** actual marks: pure 24 plus the \(++\) quarter on each matched pair with each of its five spectator choices (none, any of three bits, or their joint). In particular the fixed-register local signed site swap can give all 224 physical aliases but only 65 shared flags. This is not contrary to a genuinely labeled site relabeling that also permutes incidence/pool/fill registers in the mirrored ledger. The exact cocycle between the signed charts still exists; their actual named intersections must not be enlarged to all physical aliases. No comparison between nonshared old and new flags is asserted.
