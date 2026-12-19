# All seven partner isomorphisms on one axis of a calibrated summand

Use the original fifteen marks of the [balanced sixteen-letter model](sixteen-letter-balanced-product.md) on one ordered physical frame. Take the seven primal comb summands of signatures $1,\ldots,7$ and the three tensor squares of the paired sums for $(3,2),(5,4),(7,6)$. On a tensor the positive mark is the sum of the two one-factor cuts. This rank-824 object extends the [rank-632 construction](sixteen-letter-cross-summand-tensors.md) by including the original square of $W_4$ and the two tensor products connecting $W_5$ and $W_4$. The four marked retractions commute and all seven partner tests on axis 0 are integral isomorphisms. The object can be included at positive weight in the original positive calibration; the full signed comparison outside its repaired copies remains open.

## The retractions and an explicit map between summands

Primal groups are (3,2),(5,4),(7,6), and singleton 1. Start with the literal commuting comb retractions. In the first and third pair add the actual one-way bridge N=p_target G(1−p_source) for axis0, using the physical K₀-fixing shear a₀↦a₀+a₁. In the middle pair use the physical shear a₀↦a₀+a₂. Each G is computed in the named prototype frames by the integral change of comb basis; it is not a relabeling of a numerical histogram. Direct exact calculation verifies all base idempotents, commutation, prescribed images and seven native marks throughout. Each tensor group then uses 1−(1−q_i)⊗(1−q_i) and the original sum-of-cuts marks; the four resulting operators commute and preserve all required physical marks integrally.

For the previously failing partner P=a₀+a₂, the middle pair has source frame [8,1,12,2], target [1,2,8,4]. In its actual P mark (source form integer4), f₅ belongs to the kernel of the old source p₀, and the actual new primal bridge sends it to −f₃ on W4 (in fixed target form integer1). Thus on an input f₅⊗f₅ in the original W5⊗W5 slot, the new axis-0 tensor retraction has explicit cross blocks −f₅⊗f₃ and −f₃⊗f₅, and a W4⊗W4 contribution −f₃⊗f₃. These maps between the original and new summands repair the partner restriction; a direct sum of the former maps cannot do so.

## The partner restrictions

On all seven named partners of axis0 (L=2,4,6,8,10,12,14), source rank, target rank and image rank are identically 421, with unit-pivot certificates. For each of the three base pairs all of these are primitive 5-to-5 comparisons; each actual OR tensor comparison is consequently primitive 135-to-135 by the common-complement formula. Singleton contributes one. The two old primitive axis1/2 maps at L=8 also survive, now at rank328 apiece. Thus nine of twenty-eight are full mixed isomorphisms; the other nineteen are not isomorphisms. For example, on axis 1 at $L=4,12$ and on axis 2 at $L=2,10$, both spaces have rank 328 but the map has rank 190. As in earlier notes, L is the coefficient mask of the named partner without the projection bit. Four failures of axis0 in the 632 packet (L=4,6,12,14) are repaired while all five earlier isomorphisms remain.

## Positive calibration

After strict GL₄ physical averaging and simultaneous annihilator dual, the normalized column is (7·Comb+48·OR_tied+48·OR_distinct)/103. The [three orbit columns](sixteen-letter-calibrated-tensor-inclusion.md) lie in the span of the original eight columns; their local primitive decompositions give the complementary-triangle and two-spectator laws. At enlarged packet weight 1/25 the eight old residual weights, in the published order, are
    [266641553/5482491210, 248314516/652677525, 19960231/2610710100,
     452297873/14619976560, 137339456/1958032575, 551310151/7832130300,
     2736534373/7832130300, 1001009/417713616].
All are strictly positive. Exact all-40-row calibration is checked below. The maximum nonnegative weight here is 349685/7741116 (last scalar old column at zero); it is also the unattained supremum for all eight strictly positive. Clearing weights gives a finite exact integral positive packet. This does not make retractions on all physically averaged copies and other old templates collectively transverse for a single fixed frame; their remaining signed comparison and potential further cross-type repair must be separately supplied.

## Exact verification

Run the [exact replay](../../computations/check_sixteen_letter_seven_partner_summand.js) with Node. The first expression constructs the actual rank824 maps and all ranks. The second exact calculation regenerates the new OR moment column, independently validates actual rank64 local cuts and verifies all 40 rows of the new reweight.


Independent exact reconstruction tested the four marked retractions, all six commutators, and 351,832 nontrivial mark evaluations. It verified all 28 restriction ranks by 17,591 unit pivots and matched all 40 ordered positive moments at both the $1/25$ weight and the nonnegative endpoint.

A [larger construction](sixteen-letter-two-complete-axes.md) uses an actual commuting square to give all seven partner isomorphisms on each of two axes. Its calibrated inclusion uses weight $1/50$, with no claim about the full direct sum.
