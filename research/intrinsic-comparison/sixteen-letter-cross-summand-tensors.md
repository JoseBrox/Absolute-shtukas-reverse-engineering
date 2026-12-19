# Commuting signed retractions using tensors of distinct summands

Fix the original fifteen marks on the ordered frame of the [rank-248 mixed summand](sixteen-letter-signed-mixed-cone.md). Retain its seven primal comb summands and three tensor squares with their named positive subspaces. Add the tensor squares of signatures 2 and 7 and four tensors of distinct summands, $W_3\otimes W_2$, $W_2\otimes W_3$, $W_7\otimes W_6$, $W_6\otimes W_7$. These four tensors are not in the original weighted list. The enlargement has four commuting integral retractions and five integral partner isomorphisms. It does not retain the old positive rank ratios or give a simultaneous repair on the fixed rank-376 object.

## Integral construction

Partition the seven primal comb summands into the pairs $(3,2),(7,6)$ and singletons $1,4,5$. On each pair leave the four literal comb projections except for adding to axis 0 the one-way map from the first to second slot
    N = p_0^target G (1−p_0^source),
where G is the actual physical shear a0↦a0+a1 fixing all actual K0 labels, followed by the integral change of comb basis on the destination summand. It is not a relabeling of a numerical test. No reverse shear arrow is used. On actual primitive bases, the replay directly verifies all four base retractions commute, are idempotent and preserve every actual K_i mark. The two pair bridges have primitive rank 3.

For each pair group V_j=W_source⊕W_target include the tensor with positive marks given by sums of the two one-factor cuts V_j⊗V_j, with actual mark O_l=A_l(V_j)⊗V_j+V_j⊗A_l(V_j). It is the direct sum of its two original/native OR diagonal slots and the two new cross slots, with exactly the original OR mark on each original diagonal. For singleton 5 include its unchanged original OR tensor slot. Thus ambient rank is 56+256+256+64=632. Let r_i denote the exact base retraction. On the tensors use
    Q_i = 1−(1−r_i)⊗(1−r_i).
This is an integral idempotent onto the actual O_{a_i}. The four commute by functoriality and each preserves every required O_l, l∈K_i, because r_i and 1−r_i preserve the underlying actual A_l. The direct sum with the seven primal slots has the same properties. Original upper marks are unchanged; the comparison operators on the original slots need not be the same as those in the rank248 cone.

For either targeted P, on both pair groups the base comparison is a primitive rank5 isomorphism; on singleton5 it is rank1. If an integral retraction r with kernel C makes P→X an isomorphism, then V=P⊕C=X⊕C. Both actual OR marks have complementary summand C⊗C, and 1−(1−r)⊗(1−r) makes O_P→O_X an integral isomorphism. Hence both target tests give 16 + 135 + 135 + 15 = 301. The replay separately computes rank by integral unit pivots on the actual tensor generators in all 28 restrictions, including the ordinary non-isomorphism cases; it does not infer general transversality by functoriality elsewhere.

## Results and exact scope

The five primitive isomorphisms are (i,L)=(0,2),(0,8),(0,10),(1,8),(2,8), where L is the coefficient mask of the physical partner without axis i. The new cases (0,2),(0,10) are both 301/301. The three former isomorphism tests, $(0,8),(1,8),(2,8)$, remain isomorphisms on the **enlarged** object (ranks 301, 184, 283). The new retractions do not restrict to the old ones: the tensor corrections have nonzero maps into the new summands. The other 23 tests are not isomorphisms. In particular the other four axis-0 partner tests send rank 334 to image rank 298 in target rank 301. Each factor retains its own original marks; a tensor of distinct summands is not a relabelled tensor square. The rank of the literal four-axis intersection rises from 0 to 4, including two dimensions from the new tensors of distinct summands. Although commuting retractions give the literal positive products on the enlarged object, their normalized ranks are not the old ones. Reweighting to restore the full balanced comparison remains a separate problem.

On the narrower rank376 literal one-sided q* of the [previous enlargement](sixteen-letter-expanded-mixed-retractions.md), a restricted negative complements this positive extension: retaining q0*,q2,q3 and permitting arbitrary axis1 repairs supported on the o6/o7 pair gives inconsistency already in F₂. The separate replay constructs the 542 strict bit1 Hom variables in the simultaneous word normal form, has 8,586 nonzero original closure rows, homogeneous rank542, and an augmented contradiction. This does not exclude global rank376 redesign involving other slots or altering q0*.

## Exact verification

Run the [exact replay](../../computations/check_sixteen_letter_cross_summand_tensors.js) with Node. The first expression computes the full rank632 integral construction and every actual physical rank; the second is the restricted rank376 binary inconsistency.


An independent computation checked all four integral idempotents, all six commutators, 256,188 marked generator evaluations, and all 28 restriction ranks by 12,902 unit pivots. It also checked the sixteen literal positive product images on the enlarged object and independently verified the localized binary inconsistency for the rank-376 correction.

The [exact reweighting](sixteen-letter-calibrated-tensor-inclusion.md) includes physical translates of the enlarged summand at weight $1/25$ in the full calibrated positive model. This does not turn other summands' partner maps into isomorphisms.
