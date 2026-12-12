# RA195–196 — Actual total-Cartier first graded defect and raw coherent row-mixing transfer

E-035 / AT-17, CP-E27. Main CP080 adb70887a6a3c0533b3d169d1b91439bb3ed592a; E26 7e6ff83ca03c718f100e364259b7736fd7bf13e4; C35 85d873ac6e1dc6349d60b63c11519a6575ab4694. Use AP177's actual ambient modification, AP125's scalar first graded residue calculation, RA187/191's full derived overlap and AKS36's simultaneous marked mapping fiber. The results here concern actual logarithmic cotangent/support grades and coherent row modules. They do not identify the full noncompleted supported prismatic mapping complexes with derived ordinary module base changes.

## RA195. The total-equation logification is not the independent logification by both components

Let B be the actual p-flat root atlas, b=r^(dl) its regular nonunit and a the unit, with p=5 and M=5^n in the calibration. Use X=P^1_B and h:W=Bl_(b,Z) X -> X as in AP177. The total inverse image of the original raw Cartier row C is T=D+ME, with D=Spec B[V]/(V^M-a), E exceptional; the b-chart has Z=bV and equation f=b^M g, g=V^M-a. The two charts and all original scalar equations are exactly those of AP177. Denote the ring of the raw row by C_B=B[Z]/(Z^M-b^M a), and that of D by D_B=B[V]/(V^M-a).

### 1. Actual logarithmic cotangent comparison

For an ordinary ring R and a regular function f on it, adjoining the free log generator f gives the cofiber of ordinary-to-log derived cotangent complexes R/(f) in degree zero. This follows by the homotopy base-change calculation of AP125: on the universal polynomial chart the relative complex is [R --f--> R], and one pulls it back using the free polynomial monoid algebra. In particular this holds on the singular p-flat test rings here; it does not require the special-fiber divisor to be reduced. For adding two independent free log generators f_1,f_2 the cofiber is the direct sum of these two complexes. Each function is regular; regularity of the pair as a sequence is not needed for this last cofiber calculation.

On W compare the original single pulled-back total-equation logification with the logification by the two independent Cartier equations of D and E. There is an actual map of log structures given locally by f=g e^M, where e is the local exceptional equation, including the unit arising from choice of Cartier frame. The underlying map of ordinary schemes is the identity. The induced map on the preceding relative cofibers is

    O_T -> O_D direct_sum O_E,  x -> (x mod g, M x mod e).      (195.1)

Indeed dlog f maps to dlog g+M dlog e plus the ordinary differential of the chart unit. The ordinary term is zero in the relative cofiber. The relative cofibers glue because the residue coordinate is unchanged under multiplication of the local equation by a unit. Formula (195.1) is a map on actual derived cotangent cofibers; these are discrete before further coefficient reductions since all the Cartier equations are regular. It is not an assertion that the whole filtered de Rham or prismatic complex has this direct-sum form.

There is also a precise version **keeping E already in both log structures**. On the b-chart retain the fixed vertical log root r (or the chosen exceptional generator b). Compare adding the total equation f to adding just g. Relative to the common log base the map on degree-zero forms identifies dV and dlog f with dV and dlog g, since the base log differential is kept in the common term. The two relative presentations are [R -> R dV + R dlog f] and [R -> R dV + R dlog g], with relation df-f dlog f and dg-g dlog g. The map on relation modules is multiplication by b^M. Thus the cone of the comparison of these two logarithmic cotangent complexes is R/(b^M)[1] (cohomological degree -1). This does not vanish. Equivalently the first relative support residue map O_T -> O_D has kernel (g)/(b^M g), isomorphic on this chart to R/(b^M). This latter statement is valid globally with the line of the strict divisor retained: its kernel is O_ME(-D). These are tests of the common vertical-log refinement, not a declaration that AP125's original single-generator log structure already contains E.

In particular the total and separated log charts cannot be identified as filtered comparisons inducing these natural logarithmic cotangent maps. In a fixed-perfectoid prismatic test on which the natural Hodge–Tate/conjugate comparison of AP125 is valid, the corresponding first associated-grade support comparison is the same map with its common shift and twist. This is an actual obstruction to a claimed filtered equivalence **respecting these maps**. The first grade alone does not compute the unfiltered mapping spectrum or its two marked cup fibers.

### 2. Global calculation of the complete coherent first residue grade

The scalar module comparison from the total Cartier divisor to the strict divisor on this proper ambient modification is especially explicit. The blowup h has Rh_* O_W=O_X. One direct proof in this case uses the incidence presentation of AP177: in the relative projective-line bundle over X, W is the regular hyperplane incidence divisor. The short exact sequence of its equation has kernel a relative O(-1) tensored with a pulled-back line; its derived direct image is zero by the elementary projective bundle cohomology calculation. Thus the conclusion and projection formula hold on the actual p-flat base, including the square-zero variation; no assumption of smoothness of the raw row is used. Since T=h^*C as Cartier divisors, applying the same calculation to O_W(-T)->O_W gives Rh_*O_T=O_C. Hence

    RΓ(W,O_T)=C_B,  RΓ(W,O_D)=D_B,  RΓ(W,O_E)=B/b.

The last equality follows from the actual exceptional P^1-bundle over the regular center Spec(B/b). All three right-hand sides are in degree zero.

The exact sequence

    0 -> O_ME(-D) -> O_T -> O_D -> 0

therefore gives RΓ(W,O_ME(-D))=(D_B/C_B)[-1], since the restriction map C_B->D_B is the actual power-basis inclusion and injective. This is a useful exact identification of the entire thick-exceptional correction in this coherent grade, rather than a count of the underlying reduced components. Its B-module factors are B/(b^j), j=1,...,M-1. One can also filter it by the exceptional ideal: the successive restrictions to E are O_E(j-M), j=0,...,M-1, up to the actual base line from the center. Their H^0 is zero and their H^1 ranks are M-j-1. This agrees with the exact quotient index; no assertion of a canonical splitting of this filtration is made.

For the comparison to **both** separated residue terms (195.1), global sections give the actual injective map

    C_B -> D_B direct_sum B/b,  x -> (i(x), M x(0) mod b).

The second component is restriction to the actual center with its multiplicity. In the actual power bases the cokernel is exactly

    B/b direct_sum (direct_sum_(j=1)^(M-1) B/b^j).         (195.2)

Indeed the constant coefficient in D_B is the constant coefficient in C_B; subtract its M-multiple in the second coordinate. The remaining positive basis coordinates have exactly the image b^j B. In particular when M belongs to (b), the second map is zero, but the B/b contribution in (195.2) is not zero. At the actual p=5,l=1 endpoints of depths 1,5,2, M=5 or25, this condition holds for every endpoint. At the marked DVR root atlas the z-length of the strict-only defect is dl M(M-1)/2, and that of (195.2) is dl(1+M(M-1)/2), before the ranks of auxiliary finite flat splitting bases. In normalized p-valuation divide by M. This first coherent residue grade therefore retains the full ordinary index plus the additional exceptional line, not a negligible reduced-exceptional correction.

For a perfect complex P pulled back from B the above formulas tensor by P, including derived reductions and the indicated shifts. The proof uses the actual coherent projection formula. If the two cup maps on a specified **ordinary coherent** diagram have already been identified as base-compatible maps, apply this exact triangle to their single simultaneous homotopy fiber (AKS36), not independently to their degree-one classes. For an original higher F-gauge this statement is a first associated-grade test only, using the scalar AP125 residue input and the actual coefficient on that grade if available. The theorem does not supply the missing identification of the full marked mapping spectra. Derived reduction of the discrete quotients introduces the corresponding Tor; none is erased.

An uncorrected comparison that simultaneously preserves the actual saturated weighted row as the strict residue and uses ordinary raw-to-ratio pullback on that residue is impossible by AP176. The natural scalar residue map just calculated is ordinary restriction C_B->D_B, not a new covariant inverse. To use AP177's unscaled ambient ordinary transfer in original log support, one must exhibit a different raw residue/correction, whose ambient pushforward is the prescribed class and whose **single** simultaneous marked homotopy obstruction vanishes. It is not enough that the unit factor vanishes on E_red. The data in (195.1)–(195.2) specify one genuine extra graded defect of the total-equation comparison. They do not prove that the actual AP177 class has a lift after any given correction, or that its simultaneous marked obstruction is nonzero in the full unknown mapping complex.

## RA196. Exact coherent trace on the true mixed division rows and its inverse precision defect

This section advances RA192's actual saturated row mixing at the coherent augmentation, with the original nonunit wrap. Unlike the same-index power transfer, the mixed raw rows need not admit an ordinary morphism in the division direction. We do not assume one.

Fix one actual endpoint t=p^d u, q=t². At lower level M write Z^M=epsilon t^a with 0<=a<2M. At higher level P M (P=p^s, s>=1) use row a'=a+2M j, 0<=j<P, with (Z')^(PM)=epsilon t^a'. On a common root atlas r'^(PM)=p, r=(r')^P, put b=r^(da), b'=(r')^(da'). We consider positive a; the purely isolated a=0 row has its own unit/log row chart as in RA188. In the normalized unit frames Z=bV, Z'=b'V' the actual division relation (Z')^P=q^j Z becomes

    (V')^P=u^(2j)V.

The saturated monic map is finite free of degree P over the lower saturated row. Its algebra trace on the high power basis is exactly

    Tr_j((V')^m)=0                           if P does not divide m,
    Tr_j((V')^(P i))=P u^(2ji) V^i           (0<=i<M).

This follows directly by the monic companion matrix, including all signs in the original defining equations; P is odd at the five-adic calibration. The formula is over the actual common p-flat base (which may include the relative deformation). Applying it to the raw power basis gives

    Tr_j((Z')^m)=0                           if P does not divide m,
    Tr_j((Z')^(P i))=P q^(ji) Z^i.                     (196.1)

Indeed (b')^P/b=(r')^(2PMdj), an integral factor, and the remaining unit power is u^(2j). Thus the saturated trace carries the entire raw high row *linearly into* the raw lower row, with the indicated genuine q-wrap, even when no raw division morphism Z'->Z exists. This defines a commutative square of the actual free B'-modules after the common scalar extension. It is not the ordinary trace of an invented raw algebra map. It respects multiplication by pulled-back base coefficients, and its nonunit-scaled coordinate compatibility is exactly

    Tr_j((Z')^P y)=q^j Z Tr_j(y).

These identities can also be proved before taking any quotient, using the actual monic division equations on the full power bases. For composable jumps the indices compose as j_total=j_1+P_1 j_2, and the displayed formulas compose to the trace at P=P_1 P_2. This retains RA192's row mixing, rather than following only one chosen root path.

There is an exact consequence for the actual **first graded support correction** of RA195. The square induces a map

    D_high/C_high -> D_low/C_low

on the power-basis quotients; (196.1) and the saturated formula show that the map is P times an integral B'-linear map. In fact the two formulas with the factor P omitted still give a commuting square of raw and saturated **modules**; this defines the factorization on their entire derived cofiber, not a division of a gauge map by P. It follows that after any fixed reduction modulo p^n, the map is zero in the derived category for s>=n. This holds also after tensoring by a common pulled-back base complex. No pro-zero conclusion is justified for the additional exceptional B/b term of (195.2). Indeed a map of the total-to-two-component diagrams would require a map e:B'/b_high -> B'/b_low with e(PM x)=MP x for constants, in order to commute with the raw and strict row traces. When the natural quotient map exists it satisfies this equation WITHOUT multiplication by P. Moreover for some row indices the ideals are in the opposite order, so even that map is not supplied by an ordinary quotient. A geometrically specified exceptional transfer, not an arbitrary selection of e, is still needed. In particular on the strict-only defect the inverse precision transfers are pro-zero at any fixed coefficient precision **after the indicated common root-base changes**, for each actual endpoint separately. This is a different statement from RA187's persistent odd Tor under *pullback*, or from vanishing of the positive first marked-line charge. A statement about unrestricted inverse limits of original FW–Nygaard mapping complexes would require their actual comparison and trace maps; not proved here.

### Source-ideal and multiplicativity limits

For a target source equation F(Z)=sum_(m=0)^e f_m Z^m of degree e, its integral homogenized expression on the higher raw row

    Fhat(Z')=sum_(m=0)^e f_m q^(j(e-m)) (Z')^(P m)

equals q^(je) F(Z) on the saturated comparison. Consequently the genuine linear traces satisfy

    Tr_j(Fhat y)=q^(je) F Tr_j(y).

For an equation pulled back from the common base no extra factor is needed. For a general ideal not defined by this specified homogenized pullback, there is no such conclusion; it is necessary to identify the actual original source equation and its actual high pullback before using this formula. The charge q^(je), potentially large, must be retained. This is an exact ordinary source-equation test on the mixed-row coherent diagrams, not a theorem that the independent original theta source ideals satisfy these hypotheses. Similarly the polynomial trace does not multiply independent inputs as an algebra homomorphism. The conductor/arity and semilinear comparisons of AKS36/A236 remain necessary for any reverse-map argument.

For the actual finite F-gauge row AP171/RA192 uses the genuine weight section whose reduction agrees on the saturated monic division charts. RA196 computes the scalar coherent linear trace of those charts and its exact finite quotient correction. The actual higher weighted section/cup homotopies on the raw total Cartier/log support are not supplied by that calculation. The next lemma remains a map in the original simultaneous two-cup mapping fiber, compatible with both unmodified Frobenius endpoints. It must include the complete first grade (195.1) and the higher cotangent/exterior and full derived Tor corrections, not just its inverse-transfer cancellation. The computations herein do not identify the raw FW–Nygaard mapping-complex base-change property required by AKS36 or establish RAG-P1.

Verification: accompanying check_e27_residue_and_row_transfer.js checks the exact integer/power-basis trace and its composition, including the q-wrap, the first graded quotient lengths and the divisibility of the induced transfer. The ordinary coherent and logarithmic cotangent arguments are proofs on the specified actual charts. We use AP125's scalar relative cotangent/base-change input, not a new general arbitrary nonflat prismatic excision theorem. No raw prismatic stack computation or proof of the original two higher cup homotopies is claimed.

## Publication refresh (CP082, C38, H05)

Credit AP181 (C36) for the independently overlapping local total-to-strict cotangent comparison, also with the actual W root and full exterior degrees. The global coherent calculation in RA195 is on AP177's unsplit proper blowup, and must not be extrapolated to arbitrary proper extensions of its second-root chart. AKS38 gives the exact B-linear residue section and multiplication defect on the actual two-root chart; AHE29 adds its differentiated horizontal defect. C37/AP185 excludes any normalized Frobenius-compatible whole-residue section at the indicated crystalline test. C38/AP186–188 computes the actual noncartesian first relative Nygaard conductor square, its negative AQ groups, and the precise nonnegative and joint-fiber comparison in the stated shifted free-coefficient scopes. The local scalar/form calculations above overlap AP181 at that scope; the global coherent residue index, separated two-component contribution, and raw power-basis trace (196.1) are complementary. The pro-zero statement is only for the strict-only coherent module quotient at fixed precision after common base changes, not for the exceptional term, AP187's full animated reduction, higher Nygaard mapping complexes or both marked homotopies. Keep the actual E-037 assignment and the new partial component correction of RA199.
