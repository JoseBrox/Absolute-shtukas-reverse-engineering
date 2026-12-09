# CP-E18. Residue-aligned coupling, two Frobenius endpoints, and the parabolic obstruction

Date: 2026-12-09. Independent F0.5c-E/RAG checkpoint. E-020 supplement to E-019; main CP-065 pin 8e22d607f60d6191ca8baee9c9725e9c9425dec7; starting specialist head CP-E17 234d431e1c86f5fed7f0e99bda665047a3a566e2. C27 d340a8eb83fe68ee64e425bede4d2173e919942d, A34 8c54eacc765d165a630ab9e9120aa53bb85bcec2. Scope claim: issue #11 comment 7553731001. This is branch-local specialist work; no modification to main, its mailbox, primary direction, or promotion criteria.

## Assessment and proof map

1. **RA149–150: correction, improvement, and conditional actual coupling.** RA143's original conductor claim needs correction: with raw torsion-section labels, the scalar row is not aligned with the actual Bernoulli-normalized root row and adds one tame conductor exponent at an original active prime outside the auxiliary support (when the coefficient prime is different). The repair is to attach the scalar tags to AP19's indexed basis; the fixed rational change of basis is already accounted for. A pair of primitive Kummer tags, both with a common prime of exponent one, now suffices, with logarithmic support size O((h log(2+h))^(2/3)) and six primitive Tate copies. This improves the repaired root-graph conductor estimate, not the full E15 packet. Given an existing relaxed original elliptic dual, prime-wise aligned Tate tags cancel both global cups, and the added primitive detector restores its original scalar evaluation in the common mixed extension. This construction is conditional on existence of that original dual. Exact individual cancellation denominators are governed by off-coefficient cyclotomic log pairings; no uniform sublinear estimate on these denominators has been established.
2. **RA151–152: genuine nonsplit coupling on the synchronized Tate base.** The first-step cup map gives an exact curl criterion for toric top data and excludes every nonzero constant scalar Kummer class from the old pure top. The connecting polynomial classes give the converse for the closed toric gradients, with exact elementary integral factors. Enlarging the common bottom by one genuine Kummer top yields a nonsplit coefficient and couples the scalar class to the mandatory derivative directions. The original marked cup at the Laurent-series cusp has a nonzero residue, precluding strict one-path gluing at every sufficiently high finite precision. The actual tensor coupling of the original mixed diagram with the scalar Kummer extension retains both paths, the cochain cancelling their sum, the affine/node and trace kernels after tensoring, and the old curvature via projection. It still gives no nonzero original primitive-residual detector and no number-field descent of the full synchronized family.
3. **RA153–154: two endpoints on one explicit scalar divided-power chart.** Both ordinary Frobenius lifts of the selected cusp coordinate extend to the same underlying completed integral ring, with distinct delta structures. The construction includes a scaled dyadic chart precisely on the corrected depth domain d>=5. The scalar pullback ideals have an explicit directed cochain comparison and exact support correction; its length is N((p-1)d-1) for the Nth cusp ideal. No fixed nonzero augmentation multiplier reverses it uniformly. The two actual Tate nodes embed with distinct log monomials and an explicit index into a common-bottom system. These are ordinary delta and log statements on the selected cusp chart, not an identification of the original theta/gauge support, a common log-delta prism, or the full supported coefficient comparison. C-022/A-022 remain necessary.
4. **RA155–156: geometric and norm obstructions.** Horizontal coupled curves between the modular factors are finite over both open modular curves and, for the equal even symmetric-power tags, are isogeny correspondences. The corresponding interior Gysin tensors lie in the two parabolic parts; they cannot cancel a cross-tag cup component with a nonzero Eisenstein boundary residue. For real/rational Betti data their parabolic operators also have even real rank, excluding the nonzero rank-one tensor even when both classes are parabolic. This concerns the specified product-cover horizontal model; it does not exclude supported boundary or genuinely relative derived corrections. The squared Hessian metric removes FL6's rounding term without a field extension, but its optimal forward cost is still twice the positive height deficit up to O(log(2+h)). Conversely, squarefree balanced triples give source degree 2h+O(log(2+h)); comparison to any uniformly o(h)-degree target has inverse cost at least 2h-o(h). This is a new complementary test of two-sided proposals, not a disproof of an admissible one-sided route.

Proofs:
- [RA149–150](../research/relative-addition-geometry/50-residue-aligned-frame-and-compensation.md).
- [RA151–152](../research/relative-addition-geometry/51-nonsplit-kummer-coupling.md).
- [RA153–154](../research/relative-addition-geometry/52-common-divided-frobenius-chart.md).
- [RA155–156](../research/relative-addition-geometry/53-hecke-gysin-and-hessian-obstructions.md).

## Verification

The exact finite checker is [check_e18_coupling.py](../research/relative-addition-geometry/check_e18_coupling.py), executed with Python 3.13.5 and SymPy 1.14.0. Git blob c9d693cf50f5856ea22c7e43feaaf599e09b506f.

Run from the repository root:

    python research/relative-addition-geometry/check_e18_coupling.py

Final output:

    primes, marked inertia rows: (9592, 25206)
    gradient blocks, cocycle identities: (978, 2187)
    Frobenius coefficients, digit denominators, support lengths: (28940, 900, 2710)
    scaled dyadic coefficients, support lengths: (3320, 500)
    weight, H1 dimension, parabolic dimension: [(2, 3, 0), (4, 5, 2), (6, 7, 4), (8, 9, 6), (10, 11, 8)]
    squarefree triples through 100000: (25080, 99986)

The two fixed tags 2 and 6 pass the primitive-digit finite test through 100000; the uniform theorem uses the separate finite-set existence proof, not an extrapolation from that test. The tests verify finite algebraic identities, residues in the free-group model and support lengths, not actual global elliptic Selmer ranks, a full prismatic stack, a Hodge period evaluation, or Lean proofs. The general results are given as mathematical arguments in the notes, conditional wherever an actual original class or a prior reconstruction theorem is an input. Independent review remains outstanding.

## Promotion and next work

**RAG-P1 remains unsatisfied.** An actual nonsplit coupling is now available over the synchronized series base, but its projection onto the old primitive elliptic residual has not supplied an independent detector or degree lower bound. No uniform all-place comparison of the full arithmetic determinant is established. The interior horizontal Gysin route cannot cancel the requisite residue; the scalar support comparison does not repair the actual theta/gauge endpoints for free.

1. Highest priority: obtain a nonzero original primitive-residual evaluation from a genuinely relative/derived, boundary-supported coupling, retaining both marked cups, curvature, and the original affine/node kernels. Use the RA151 and RA155 obstructions as exclusions. Do not equate the conditional compensation in RA150 with existence of an original relaxed global dual.
2. Coordinate C-022/A-022: identify the actual non-strict supported theta ideal on both Frobenius charts; construct the filtered comparison and explicitly pay its source-ideal and support corrections, including dyadic descent.
3. Replace interior-only triangular Gysin corrections by a true logarithmic boundary or other enriched relative construction that can carry the nonzero residue. Preserve joint-weight saturation and all field/auxiliary support costs.
4. Obtain an independent lower bound on the same arithmetic determinant with a sufficient one-sided all-place norm budget; test against the logistic deficit and squarefree positive-degree families, seek independent review, then retest the unchanged promotion criterion.
