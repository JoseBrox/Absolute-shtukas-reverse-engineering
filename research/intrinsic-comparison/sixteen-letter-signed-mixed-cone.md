# Signed retractions on a mixed integral summand

Fix an ordered four-label frame in the [balanced integral product](sixteen-letter-balanced-product.md). It contains the seven primal comb prototypes with nonzero geometry m⊂{0,1,2}, and primal rank-64 OR prototypes at m=3,5,6. Rank is 7·8+3·64=248. This is a mixed integral construction with four exact commuting retractions preserving their seven marked subspaces indexed by the seven carried forms for each retraction on the whole indicated cone. It is not a full signed atlas; exactly three of its 28 physical partner maps are isomorphisms.

## All three actual square closures

Starting with the usual native primitive first arrows among primal comb prototypes, add P7→OR3 along bit2 with coefficients [0,−1,+1,0,…] in its 38-dimensional actual space, and the primitive OR3→P2 and OR3→P1 arrows along bits0 and1 respectively. These are the arrows from the [two-square calculation](sixteen-letter-signed-mixed-square-repair.md). Its respective five-coordinate degree-two corrections D5 and D6 are both [1,1,1,1,−1].

The third square D3 uses both additional routes P7→OR6 by bit0 then OR6→P4 by bit1, and P7→OR5 by bit1 then OR5→P4 by bit0. The first arrow in both has coordinates −1 on zero-based basis index 23, +1 on 37, and zero otherwise, in the respective 38-dimensional actual arrow bases. Both second arrows take their genuine one-dimensional primitive basis at +1. The five-coordinate degree-two correction D3 is [−1,0,0,0,0]. In every arrow, actual word raising and actual geometry deletion agree; offsets are not reset.

Use S=I+N from these maps, with 19 nonzero strict blocks. All paths lower geometry by their word shift with no zero signature, so N³=0 on the cone. The direct exact replay computes q_i=(I+N)p_i(I−N+N²) for all 4 native axes. There are exactly 3 degree-two composition endpoint blocks and 56 nonzero q_i blocks. It independently checks 1,000 block identities for idempotence and commutation, 133,424 target-image evaluations, and all 83,444 original source→target native mark annihilator evaluations for nonzero q blocks. Zero blocks impose nothing. The images are the fixed actual X_i: N preserves every X_i by word raising, its inverse preserves them too, and the conjugate preserves them pointwise. Literal OR projection and all lifted word bases are described in the two-square note.

## All 28 genuine partner restrictions, exact integral ranks

For i=0..3, let L be the nonempty bit mask not containing i. The genuine partner P is the physical form with coefficient mask L∪{i}. The replay outputs [i,L,rank X_i,rank P,rank(q_i|P),rank mod2,mod3,mod5]. All input and output matrices reduce using only unimodular unit pivots; these are integral image ranks and hold over every residue prime and after arbitrary scalar extension, not numerical guesses from three fields. In particular each of the three full-rank square maps is an integral isomorphism. Exhaustive summary:
- i=0,1,2, L={3}: (target,source,image)=(94,94,94). These are the only three isomorphisms.
- i=0,1,2, L containing both other bits among 0,1,2 (with or without bit3): (94,160,94), six restrictions with dimension mismatch.
- i=0,1,2, each of the four remaining L: (94,94,61), twelve equal-size restrictions, each corank 33.
- i=3, L with size 1 or 2: (172,94,94), six dimension-mismatched injections.
- i=3, L={0,1,2}: (172,160,160), one dimension-mismatched injection.

The dimensions themselves follow without computation. For a physical form let T be its coefficient support restricted to bits0,1,2. In the seven primal slots, T empty gives dimension 28; any nonempty T has four odd pairings and gives dimension 16. In the three OR pair signatures, T empty or of size3 gives three inside ranks 48, total144; size1/2 gives exactly two outside ranks15 and one inside rank48, total78. Thus A_l has dimension172 at |T|=0,94 at size1/2,160 at size3.

## What balancing would and would not achieve

Taking this entire cone plus its integral annihilator dual balances all physical mark dimensions: every partner and every target now has rank248. The complementary dual retractions commute and preserve native K marks. But dual balancing alone does not cure the leakage ranks. For primal (source,target,image)=(a,b,t) in ambient n=248, the dual rank is n−a−b+t, as follows from P^⊥∩ker(1−q_i^T)=(P+ker q_i)^⊥. The combined rank is n−a−b+2t. Hence only the same three restrictions are isomorphisms; the combined deficits are 66 for all the bad i≤2 cases and 78 for six i=3 cases or12 for its last case. These formulas hold over every field; the original ranks are certified integral.

The omitted fourth-direction geometry slots and remaining OR geometries are necessary to regain the balanced rank profile of the corresponding full strict orbit packets, unless another weighted balancing construction is used. Even fixing dimensions leaves the twelve visible rank failures on this cone and no reason for other copies to repair them by direct sum. A full fixed-frame construction must include genuine further mixing or changed arrows and close its remaining degree-two/three paths. This note deliberately does not infer a full atlas from local symmetry or dualization.

## Relative primal recovery

The replay also computes the diagonal physical restriction blocks by primitive unit pivots, and outputs their ranks as the last two columns. For every one of the 28 physical restrictions, the primal-to-primal block has integral rank 16. For i=0,1,2 its source and target primal marks both have rank 16, so all 21 such restrictions are primitive isomorphisms when the chosen mixed q_i is followed by projection onto the primal output. For i=3 the primal target has rank 28. The OR-to-OR diagonal block contributes the total image rank minus 16 in every test. Thus the cross blocks genuinely supply global commutation while retaining relative primal transversality for the first three directions, but do not repair the OR comparison. The projected primal blocks are not themselves a commuting family on the isolated primal model.

On actual primal geometry 7→4, the commutator of the projected pure blocks [q₀^PP,q₁^PP] takes f₂ to 2f₇, f₃ to −2f₇, f₆ to 2f₇, and f₇ to −2f₇. On geometry 7→2, [q₀^PP,q₂^PP] takes f₂ to 2f₃. The replay verifies that the explicitly summed OR-intermediate contributions are the negatives. Thus the auxiliary route is genuinely necessary in this chosen integral repair; it has not merely balanced rank counts. The projected primal witness vanishes in characteristic two.

## Exact verification

Run the [standalone replay](../../computations/check_sixteen_letter_signed_mixed_cone.js) with Node. It constructs the actual maps and calculates all closure and partner checks from the displayed integral coordinates, not from a stored rank summary.

A separate implementation reconstructed the four retractions by direct integral conjugation with alternative bases for the tensor subspaces. It checked the marked subspaces and independently recovered all 28 restriction ranks and the two displayed projected commutators.
