# Nonlinear fourth-head improvement on the contaminated graph packets

On the original same-sign rank-240 enlargement of each contaminated graph packet, a coupled change of two retractions increases the primitive fourth-head comparison rank from \(86\) to \(104\) of \(112\) in the primal orientation and from \(102\) to \(120\) of \(128\) in the true annihilator dual. All three first-head comparisons remain integral isomorphisms, with the three pairwise commutators and every actual carried mark preserved. With the natural second retraction, the second-head comparison is rectangular, of rank \(64\) on \(112\to72\) and rank \(120\) on \(128\to168\), respectively. Changing only the second retraction reaches full rank in these rectangular comparisons, as shown below. This does not give a second-head isomorphism or complete the fourth head.

## The original packet and two nonlinear changes

Use the two original rank-44 exceptional packets at \([3,5,9,14]\) and \([9,5,3,14]\) and the four unused original good quartets in their contaminated graph coset:
\[
 [3,5,10,14],\quad [3,5,12,14],\quad [3,5,15,14],\quad [9,5,6,14].
\]
Complete their original scalar usage to the [same-sign fourth-head-shear closure](sixteen-letter-four-mark-obstruction-and-native-saturation.md). The two original packets use 56 scalar slots, and the completed shell uses 144, so 88 additional original scalar slots are needed. Their true complementary signs use the actual complementary masks. The pooled occupied weights are at most \(2\lambda\) per signed mask, below the original \(58200\lambda/28541\) capacity. This is a different assembly of the old exceptional cores, not extra coverage that can be added to the earlier rank-140 or rank-236 constructions.

Start from the block-diagonal first and fourth retractions and the natural second retraction. The first-head partner maps already have complete integral units; the initial fourth-head map has primitive rank 86 in the primal orientation. To vary the first and fourth heads together, use two distinct coordinate slots, numbered 168 and 172 in the replay. Both have the original sparse mask \(\{4,9\}\), with natural first and second projections zero and fourth projection the identity. Add the first-head entries \((168,77,1),(168,76,-1),(172,91,1),(172,88,-1)\) in row convention. Route rows \(96\)–\(99\) into slot 168 and rows \(4\)–\(7\) into slot 172 in the fourth-head map, with the graph-only corrections in the replay. The full commutator is zero: its linear and quadratic contributions are verified separately, the latter are nonzero and cancel the correction, and the cubic contribution vanishes. The two routes reach the independent literal target functionals \(78+79\) and \(89+90\). This is an actual coupled change rather than independently assigning values to curvature terms. The fourth-head rank at this intermediate stage is still 86.

With the resulting first head fixed and the second head unchanged, add the listed integral fourth-head maps preserving all the literal marks. Successive verified updates increase the primitive primal rank to 99, then 103, then 104. The final assertion can be read directly from the assembled matrices: every nonzero Smith factor of each signed fourth-head image is a unit. No maximality claim in this gauge is used.

## Exact support and checks

The full witness transports to all 12 original contaminated cosets, containing all 24 exceptional quartets and 288 distinct original raw graph charts in each sign. The [construction replay](sixteen-letter-contaminated-h240-nonlinear-fourth-head.js) and [independent replay](sixteen-letter-contaminated-h240-nonlinear-fourth-head-independent.py) check the literal image and identity, idempotences and commutators, 278,656 marked carries per sign, the full first-head determinants, both primitive fourth-head ranks, and the actual sign and slot inventory. The improvement is a whole comparison on each original packet, not only a projection onto its old part. It does not complete the general signed comparison or the sixteen-letter foundation.


## Simultaneous improvement of the second-head comparison

Keep the final first and fourth retractions above, on exactly the same packet. Add to the natural second retraction the eight integral maps specified in the [construction replay](sixteen-letter-contaminated-h240-second-head.js). Each kills the native second-head image, has image in that lattice, respects its carried marks and commutes with the two fixed retractions. Their sum therefore preserves the retraction identity. The actual partner map is now surjective on \(112\to72\); its true annihilator dual is injective with primitive image on \(128\to168\). The fourth-head ranks remain \(104\) and \(120\), and the three first-head comparisons remain integral isomorphisms. Both signs retain the same original allocation. The second-head maps are still rectangular, not isomorphisms.

## Sharp fourth-head rank with these companions fixed

Fix the displayed first retraction and the improved second retraction. Any alternative fourth map differs from the reference by a map that kills the native fourth-head image, lands in it, carries the same marks and commutes with both companions. Conversely these linear conditions suffice: adding such a map preserves the retraction and the two commutators.

The [independent replay](sixteen-letter-contaminated-h240-second-head-independent.py) verifies the new integral comparison and reconstructs the complete rational difference space from the original marked source and target matrices. Local carried maps give \(6816\) independent variables. The two commutators give \(11716\) nonzero scalar equations of rank \(5314\); the replay checks a basis of the resulting \(1502\)-dimensional space against all original equations before projecting to the actual fourth-head comparison.

Write \(A\) for the attained \(112\)-by-\(112\) comparison and \(\mathcal C\) for the projected difference space. In row convention, a generalized inverse \(G\) satisfies \(AGA=A\), and the replay checks it by integral unit reduction. Starting with \(W=\ker A\), form \(Y=\operatorname{span}_{C\in\mathcal C}WC\), check \((yG)A=y\) on a basis of \(Y\), and enlarge \(W\) by \(YG\). The successive dimension pairs \((\dim W,\dim Y)\) are \((8,37)\) and \((45,37)\). At the latter stage \(W\) is stable, and the replay verifies \(WC\subseteq WA\) for all differences. Therefore \((A+C)|_W\) has source dimension \(45\) and image dimension at most \(37\), forcing total rank at most \(104\). The attained rank is thus sharp. On the true complementary sign the rank relation is \(r_{\mathrm{dual}}=240-112-112+r\), giving the sharp bound \(120\).

The upper bound is rational, for this fixed packet with these two fixed companions. It does not bound changes to either companion, larger packets or models chosen independently in a residue field. The global comparison remains open.

## Moving both second and fourth retractions

On the same original packet, a joint change of the second and fourth retractions raises the primitive fourth-head ranks further to **106/112 and 122/128**. The first retraction is unchanged, with all six signed partner determinants equal to $+1$. The second retraction still gives the full primitive rectangular maps $112\to72$ and $128\to168$. The upper bound above holds for its original fixed companions only, so it is not contradicted by this joint change. Six fourth-head directions are still missing in each sign, on the same weights and slots.

### The common integral conjugation

Use the row-action convention of the baseline. The 41 raw nonzero entries of F (all ±1) in the standalone replay are source, target, coefficient on that unchanged ordered physical basis. They make F strictly a fourth-head arrow: q4F=0, Fq4=F, F²=0. F commutes with the actual q1 and carries every actual K4 mark; in particular it preserves the actual P3 and X2 as both labels are in K4. Since the old q2 commutes with q4, Fq2F=0. Thus the integral automorphism T=1+F, with inverse 1−F, gives the exact common conjugation
    q1' = q1,   q4' = q4+F,   q2' = q2+Fq2−q2F.
The q2 change affects 18 literal raw entries. Conjugation keeps the actual q2/P3 comparison integrally equivalent by the restrictions of T to P3 and X2. In contrast F does not carry P5, as checked on the actual mark, so this is not a conjugation of the fourth-head comparison with both its marked ends fixed. The direct full carried-mark checks include every K2 mark after the change; the nonautomatic ones are A5, A12 and A13. All new maps are actual retractions with the prescribed literal images and identity there, and they commute pairwise. The true complementary sign is 1−(q_i')ᵗ on the same integral dual, not a separately chosen assortment of ranks.

The companion-fixed upper bound 104 in the old simultaneous gauge does not apply: the new q2 has genuinely changed. No claim is made here of maximality under variable companions or even among these shared conjugations.


The [constructive replay](sixteen-letter-contaminated-h240-joint-conjugation.js) is standalone. The [independent integer Smith replay](sixteen-letter-contaminated-h240-joint-conjugation-independent.py) takes the [locked starting packet](sixteen-letter-contaminated-h240-second-head.js) as its argument and reconstructs both signs from those raw matrices. Both verify the 278,656 marked carry tests per sign and the original inventory of 12 contaminated cosets and 288 graph charts per sign. The gain is on those same charts, not additional coverage.


## A sharp bound for the span of single-head conjugation variations

The attained ranks \(106/112\) and \(122/128\) are sharp on a wider, precisely defined set of changes. Start at the new rank-106 packet. For one of the three heads \(h\in\{1,2,4\}\), let \(F\) have image in the actual \(X_h\), kill \(X_h\), and preserve that head's own marks. Conjugate all three retractions by \(1+F\), allowing both companion retractions to move, and require their actual marks to be preserved. Since every retraction preserves \(X_h\), the changes are linear in \(F\): the \(h\)-th changes by \(F\), and each companion by its commutator with \(F\).

The remaining mark equations can be checked directly on the original rows. For \(h=1\), test the second head on \(A_5,A_9,A_{13}\) and the fourth on \(A_3,A_9,A_{11}\). For \(h=2\), test the first on \(A_6,A_{10},A_{14}\) and the fourth on \(A_3,A_{10},A_{11}\). For \(h=4\), test the first on \(A_6,A_{12},A_{14}\) and the second on \(A_5,A_{12},A_{13}\). These are the marks outside the already preserved head domains. The resulting rational parameter spaces have dimensions \(5498,5050,5440\), respectively. The three projected fourth-comparison variation spaces have dimensions \(844,1143,2124\), and their sum has dimension \(2515\).

Let \(A\) be the attained fourth comparison and \(\mathcal U\) the sum of those three variation spaces. The [construction replay](sixteen-letter-contaminated-h240-single-head-span-check.js), using the [rank-106 packet](sixteen-letter-contaminated-h240-joint-conjugation.js) as input, starts from \(\ker A\) and uses a unit minor to lift the generated images. The dimensions \((\dim W,\dim W\mathcal U)\) are \((6,62)\), then \((68,62)\), where the closure stabilizes with every variation image in \(WA\). In particular \(\dim WA=62\) in the final fixed \(68\)-dimensional subspace. Thus every map in \(A+\mathcal U\) has kernel dimension at least six and rank at most \(106\), even when that additive combination is not itself a conjugation. The rank-106 witness attains the bound. The complementary integral comparison has the same six-dimensional deficit and bound \(122\).

The [independent replay](sixteen-letter-contaminated-h240-single-head-span-independent.py) takes the [locked rank-104 packet](sixteen-letter-contaminated-h240-second-head.js) as its argument and reconstructs the rank-106 conjugation, the three parameter spaces and the exact invariant subspace from their primitive coordinate bases.

This rules out gains within the indicated affine span at this **fixed** packet. Sequential conjugations after reanchoring can produce nonlinear terms outside that span; arbitrary simultaneous changes are not bounded by this result.
