# Two axes with all partner isomorphisms on one integral summand

Fix the original fifteen marks on an ordered physical frame of the [balanced sixteen-letter model](sixteen-letter-balanced-product.md). This enlargement of the [one-axis construction](sixteen-letter-seven-partner-summand.md) has rank 1,656. All four marked retractions commute and each preserves its seven carried marks. All seven partner restrictions on each of axes 0 and 1 are integral isomorphisms of rank 808; one restriction on axis 2 remains an isomorphism of rank 688. Thus 15 of 28 tests pass on this object. The object can be included at positive weight in the original positive calibration, but this does not make the entire direct sum signed-transverse.

## The commuting square of physical shears

On the seven original primal comb summands, partition the slots into lower group [3,2,1] and upper group [7,6,5,4]. Start with the actual commuting literal projections. In the lower group keep the axis0 one-way integral map 3→2 by the physical shear a0↦a0+a1 and add the axis1 bridge 3→1 by a1↦a1+a0. Both bridges intertwine the other literal projections on these actual modules (verified directly), and both path compositions vanish because the head maps have disjoint lower target slots and no onward move.

In the upper group the two axes use a common physical tail a2: axis0 adds 7→6 and 5→4 via a0↦a0+a2; axis1 adds 7→5 and 6→4 via a1↦a1+a2. Each arrow is p_i(target) G (1−p_i(source)), with G the actual physical shear and its actual change of comb basis. All third/fourth projections stay literal. Both shears fix the other axis' complementary hyperplane setwise and commute as physical linear maps; the actual one-way bridge routes agree after projection, verified in exact matrices. In particular on geometry 7→4 their common product takes f₂ to −f₃. Had the old rank824 route 7→6 used its previous tail a1, the other route at this input would be +f₃: the commutator has coefficient −2 on that actual vector. Using the same third axis in both shears makes the square commute and retains invertibility in all seven previous axis-0 partner tests.

## Tensor carrier and all exact partner ranks

For each of the two groups $V$, form $V\otimes V$ with actual mark $A_l\otimes V+V\otimes A_l$ and retraction $1-(1-q_i)\otimes(1-q_i)$. Add the original pure seven slots. Ambient rank is 56+24²+32²=1656, of which the tensor diagonal and off-diagonal parts each retain their actual original-label marks. Pure base verification checks every required K_i evaluation, fixed images, and all idempotence and commutator identities explicitly. The tensor functor preserves these properties integrally.

For a base split retraction with ambient n, source mark rank p, fixed target rank x, and primitive restriction rank t, the rank of its induced tensor restriction is n²−(n−p)²−(n−x)²+(n−x−p+t)². Indeed $C=P\cap\ker q$ has rank $p-t$; on ker q⊗ker q the kernel of passage to (V/P)⊗(V/P) is C⊗ker q+ker q⊗C. The exact primitive unit pivots on the base comparison imply all these images and intersections split over Z, so the resulting tensor ranks and isomorphisms are integral, not extrapolated from one field. In the successful cases this is also immediate from the common complement V=P⊕ker q=X⊕ker q. The replay lists all 28 exact triples (target,source,image). Axes0/1 each have all seven triples (808,808,808). Axis2 has L8=(688,688,688) and the other six are (688,808,502). Axis3 target rank is 1228 and its seven literal maps are only injections there. The old 9 isomorphisms remain and six new axis1 comparisons are repaired.

## Exact positive calibrated inclusion

After strict GL₄ physical averaging and simultaneous annihilator dual the column is (7·Comb+56·OR_tied+144·OR_distinct)/207. Indeed the tensor groups have seven diagonal geometry slots and 18 distinct ordered cross slots. Each of the corresponding three positive moment columns is independently checked in the [earlier calibration](sixteen-letter-calibrated-tensor-inclusion.md). At weight 1/50 for this actual two-axis carrier the old eight residual template weights, in the published order, are
    [163380556/3060614025, 55452836/145743525, 327449/50693400,
     97538533/3264654960, 37994092/437230575, 5454127/76040100,
     601767083/1748922300, 661939/93275856].
All are strictly positive. Exact all-40-row conservation is included in the replay. The maximum nonnegative carrier weight is 78085/2580372 with the last old scalar weight zero; it is the strictly-positive supremum. Clear weights and multiplicities for a finite integral positive balanced packet. Physical linear transport carries each comparison frame. Reweighting preserves the positive moments, but does not make the defective partner maps on the other summands invertible.

## Exact verification

Run the [exact replay](../../computations/check_sixteen_letter_two_complete_axes.js) with Node. The replay builds the actual base projections, computes the partner ranks, and regenerates the exact positive reweight from the native distinct-OR moment column and independent rank-64 verification.


Independent reconstruction checked the actual physical shears and the nonzero common two-step product of primitive rank two. It checked the marked retractions and all six commutators, performed unit elimination on all 56 base-group restrictions, and independently verified the exact 40-row reweight. The resulting tensor ranks use the primitive intersection formula above.

On the [omitted fourth-axis geometry signatures](sixteen-letter-fourth-axis-complement.md), a separate integral construction realizes all 21 comparisons on the first three axes. The two summands do not combine into a three-axis comparison by direct sum.
