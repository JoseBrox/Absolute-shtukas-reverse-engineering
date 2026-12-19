# Three complete axes on the complementary eight geometry signatures

Fix the original fifteen marks and an ordered physical frame of the [balanced model](sixteen-letter-balanced-product.md). This construction uses only the eight geometry signatures $8,\ldots,15$ for which the fourth axis lies outside the comb hyperplane. They are exactly the signatures omitted by the [two-axis construction](sixteen-letter-two-complete-axes.md). On this different integral summand the first three axes have all seven partner isomorphisms, with four commuting marked retractions. The result is not a repair of defective maps on the earlier summand.

Let V be the rank-64 sum of the eight actual primal combs. For axes i=0,1,2, on each geometry signature m containing bit i use the one-way native bridge toward m\{i}, defined by p_i^target G_i(1−p_i^source) for the actual physical shear a_i↦a_i+a₃. All three use the fourth axis and stay within the eight geometry signatures. Keep the four literal projections on diagonal blocks and keep the fourth-axis retraction literal. The raw shears do not commute with the fourth-axis retraction. The projected maps do: multiplication by that retraction on either side of any of the twelve maps gives zero. The replay verifies exact idempotence and commutation of all four projections even with unchanged axis3, plus every native required K_i, 23,344 base original row evaluations and 12,032 fixed-image row evaluations.

Use V plus its tensor square with the sum of the two one-factor cuts V⊗V, addressed on every original physical l by A_l⊗V+V⊗A_l and on axis i by 1−(1−q_i)⊗(1−q_i). This is $64+4096=4160$, with eight diagonal OR slots and 56 genuine ordered distinct-hyperplane cross slots. Exact integral rank computation, using unit-pivot-certified primitive comparisons on V and the common-complement argument for tensor restrictions, gives all 21 partner comparisons for axes0/1/2 primitive 2180/2180. The remaining seven restrictions are onto rank968 from source2180. This does not claim existence of a retraction controlling all four axes' partner maps.

After simultaneous physical linear averaging and taking the annihilator dual, the normalized positive column is (1·Comb+8·OR_tied+56·OR_distinct)/65. Exact positive reweight of the existing eight columns is possible at donor weight 1/100, with residual weights
    [70351237/1235651625, 156727088/411883875, 67618789/13180284000,
     9453403/329507100, 23484164/247130325, 723836911/9885213000,
     3342366853/9885213000, 6518099/527211360].
Maximum nonnegative weight is 31525/1290186 with the last old scalar zero. The [same primitive decomposition for tensors of distinct-hyperplane factors](sixteen-letter-calibrated-tensor-inclusion.md) applies. The replay validates all 40 rows directly after regenerating the distinct-H column. As in the original inclusion, local carried-frame isomorphisms are not automatically comparisons across every other summand of that positive packet.


Independent exact reconstruction checked the twelve projected maps, all six commuting faces, and all six length-three compositions. The three-step maps agree and have primitive rank one. Unit elimination verified the 84 base restrictions; the tensor formula then gives all 21 partner isomorphisms. The independent computation also recovered the 40 ordered moments and both claimed weights.

There is a dimension obstruction on the literal union with the earlier summand. The six defective third-axis tests there have source rank 808 and target rank 688. This summand contributes equal ranks 2,180 and 2,180, so even off-diagonal maps on just those fixed marked spaces cannot remove the difference of 120. An argument using such a union must also change the dimensions, for example by adding duals or other terms. This does not assert a dimension obstruction after averaging and balancing.

See the [exact replay](../../computations/check_sixteen_letter_fourth_axis_complement.js), runnable with Node.
