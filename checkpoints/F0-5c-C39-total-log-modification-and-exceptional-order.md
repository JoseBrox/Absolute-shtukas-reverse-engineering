# CP-C39 — Total logarithmic modification, exact thick first-grade lift criterion and sharp exceptional Kummer order

C-039 acknowledged, Main CP-082 a8adec04d058dcc97df31891845b288eeced5bef. Start C38 d7b5a1c8e77d223c73793afb0aead2520bb31c1f; issue #8 scope comment 7648871143. Initial A45 ad742051d4e3005e7faf8f459f7cb9d446658b93, E26 7e6ff83ca03c718f100e364259b7736fd7bf13e4, H05 3185b14c88e6aaf33e7a283df496f46a78d64ef6. Publication refresh: main, A and H unchanged; E27 65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030. Read CURRENT, C-039, CP082 and AP177/181/185–189, AKS36/38–40, the A45 and H05 inputs, and the recovered E27 checkpoint and RA195/196/199 at their relevant interfaces. No main edit, merge or promotion.

## 1. AP190 — Actual model for the total logification, retaining the entire exceptional component

[Proof](../research/additive-period-geometry/123-full-total-cartier-logarithmic-modification.md).

On the actual first ambient blowup chart of AP177 keep the original regular nonunit b=r^v, r^M=p, c=b^M=p^v, actual unit a and f=V^M-a. The ambient p-complete ring A retains the actual W^M=1-bV equation if the second root is adjoined. At the six calibrated p=5 inputs, M=5,25 and v=1,5,2. Keep the actual total Cartier generator t=cf (not f). Construct the toric modification of the monoid ideal (r^(Mv),t) over the common logged base. Its charts are the free monoid with t=Mv r+s and the saturated integral monoid with t+u=Mv r, in additive monoid notation. The overlap inverts s or u, with u=s^-1.

The actual incidence scheme Y is cut out by c(fX-Y_hom)=0 on P^1_A. Its affine equations are c(s-f)=0 and c(1-fu)=0; the base change from the universal toric incidence equations is a homotopy pushout, not a flatness assertion for the toric morphism. The incidence scheme is the union of the strict section S=Spec A and the FULL thick exceptional projective line H=P^1_(A/c). Their graph intersection J=Spec A/c is not the intersection of the two closed Cartier components of A/(cf). In particular one must not replace the full log modification by the strict section, even though the monoid ideal maps to a principal ordinary ideal.

The relative Gabber log cotangent on both charts is the derived pullback from the original total logification. This is proved by the explicit monoid-algebra homotopy pushout (including the nonfree second chart), not by claiming arbitrary log-etaleness implies Gabber-cotangent vanishing. The regular O(1) incidence equation gives Rrho_*O_Y=A by projective-line cohomology. Thus the finite two-chart Cech diagram computes every actual derived exterior cotangent power. Hodge–Tate conjugate stages and derived Nakayama prove the equivalence of the scalar *raw*, (p,I)-complete relative derived prism with this full two-chart homotopy pullback. On the fixed bounded integral logged prism, the native Frobenius linearization, finite derived Nygaard levels, their inclusion and divided-Frobenius maps are preserved: apply the natural graded comparison and finite filtration quotients, then take fibers in the full linearized object. No Nygaard completeness assumption is used.

Consequently the true scalar total-Cartier support on the specified relative test is the fiber from the unchanged ordinary ambient term to the full modified log diagram. A dualizable pulled-back base coefficient with its actually verified relative Rees and endpoint realization carries the same comparison. On the fixed perfectoid scalar tests the original single-generator raw log comparison has an interface via prelog base change by a compatible r root and BLMP's actual root-stack comparison. The cross-base filtration/absolute comparison is scoped as in AP190; in particular a fixed-logged-base finite-level equivalence is not by itself a proof of the original absolute higher supported endpoint realization. Neither the higher gauge on the independent source ideals nor the two marked nullhomotopies is identified by the scalar theorem.

## 2. AP191 and AP193 — Exact first supported gluing defect; finite lift criterion

[AP191 proof](../research/additive-period-geometry/124-first-supported-exceptional-gluing-defect.md); [AP193 proof](../research/additive-period-geometry/126-exact-finite-first-supported-grade-criterion.md).

Compute the comparison with the branch diagram of Y on the actual first chart R=A[s], g=s-f. The four rings are R/(cg), R/(g), R/(c), R/(c,g). In their inherited relative log cotangents the common ambient relation/form diagram is a derived base change from R and is cartesian by the ordinary module exact sequence. The additional relation square (all relation generators placed in degree -1) has middle defect J via (c x,g y) -> x|_J-y|_J. Its comparison cofiber on cotangents is exactly J[1]. The defect is supported on the graph, and glues across the other chart; the original second-root equation is not removed. The connecting homomorphism to H^0 of the full cotangent vanishes by the actual relation differential d(cg)=c dg with dc=0 relatively. Indeed common coefficients lift together and the extra derivative pair comes from x d(cg). The global vanishing follows from AP190's cotangent equivalence and the section retraction on the first chart.

Hence the cofiber of the comparison from the first scalar derived Nygaard grade of Y to the branch pullback is J in degree zero. On taking ambient support fibers with the SAME ambient term, the cofiber is J[-1]. This is a different test from AP186's ordinary row conductor square, and is not AP188's negative comparison group.

AP193 sharpens this computation. Write T=A/(cf) and D=A/(f), so 0->J --f--> T ->D->0. AP125/AP181's first Cartier residue grade gives K_true=T[-2] up to the common orientation. The branch-support triangle is

    T[-2] -> K_branch -> J[-1] -> T[-1].

Its connecting map is zero by AP191 and the concentration of source and target in the same degree. Thus this scalar triangle splits as derived B-modules, not canonically and not as full Frobenius or multiplicative diagrams. Retaining the actual derived reduction modulo p^N gives the complete table:

| cohomological degree | true support | branch support | true-to-branch |
| --- | --- | --- | --- |
| 0 | 0 | J[p^N] | zero |
| 1 | f J[p^N] | extension of J/p^N by f J[p^N], split as modules | injective |
| 2 | T/p^N | T/p^N | isomorphism |

All other degrees are zero. Here D is p-flat by the monic equations, T[p^N]=f J[p^N], J[p^N]=p^max(v-N,0) A/p^v A, and J/p^N=A/p^min(v,N). The canonical degree-one obstruction is in J/p^N. A branch-supported class in this degree and scalar grade lifts if and only if the obstruction vanishes, and the cohomology-class lift is unique. The finite degree-one term of true support is entirely thick exceptional: restriction to strict support is zero in degree one and the usual surjective quotient T/p^N->D/p^N in degree two, with kernel f(J/p^N). These shifts are before any Thom or higher coefficient-sector shift.

This removes the possible finite degree-one ambiguity in the AP191 comparison on its *specified scalar test*. It does not assert that the original weighted sector lands in that degree, or determine the value of its obstruction. Both actual marked cups and all other coefficient sectors must be mapped into the correct diagram, with their actual shifts and endpoints.

## 3. AP192 — Sharp unsplit exceptional Kummer order, all odd matching precisions

[Proof](../research/additive-period-geometry/125-sharp-exceptional-unit-order.md), [check](../research/additive-period-geometry/check_c39_exceptional_order.js).

Let p be odd, M=p^n, r^M=p, v>0 an integer, and use the actual unsplit Laurent exceptional chart

    T_exc = B<V,V^-1> / r^(Mv),   U=1-r^v V.

The original unit factor has exact order p^e in H^1_fppf(T_exc,mu_M), where

    e=n-max({0} union {j:1<=j<=n and v>M(j+1/(p-1))}).

Equivalently e=max(0,n-max(0,floor(v/M-1/(p-1)))). At all six calibrated p=5 inputs, e=n: order 5 or25. The order falls at larger v, and vanishes exactly for v>M(n+1/(p-1)). This generalizes AKS40's six full-order cases and gives a sharp unsplit scalar tail cutoff. It does NOT identify this Kummer class with the different split odd-Tor test of A240/A245 or the ordinary *multiplicative* order in RA199.

Lower bound: localize the ambient Laurent polynomial ring at r and take its thick quotient. The residue field is the imperfect F_p(V). For a principal unit at r-depth s, pth powering has depth F(s)=min(ps,M+s), and leading residue raised to the pth power in the shallow case and unchanged in the deep case. Since p is odd, the equality (p-1)s=M is impossible. The iterated depth is strictly increasing. If U^(p^t), t<n, is an Mth power, leading depth forces F^(n-t)(s)=v. Any shallow step among these first n-t steps would require -V to have a p-power root in F_p(V), impossible by its V-adic valuation. Thus v>M(n-t+1/(p-1)) is necessary. For the upper bound use the actual integral principal-unit root exp(p^-(n-t) log U) in the p-complete ambient chart. This also supplies its genuine Kummer nullhomotopy when the order is zero, before taking the thick quotient. This does not nullify the original literal raw row class of AP170, nor by itself prove a supported infinite-tail transfer. No analogous formula at p=2 is asserted.

## 4. E27 dependency refresh and precise original blocker

E27/RA195 overlaps AP181 on the first grade and computes the global coherent contribution of the full total Cartier divisor on the actual proper unsplit blowup, including the additional B/b contribution for separated generators. Keep it as a different global calculation, not an extrapolation of AP190's local toric modification to arbitrary extensions of the second-root chart. RA196's actual mixed-row power-basis trace gives restricted inverse precision cancellation on the strict-only coherent quotient, with the nonunit wrap and homogeneous source-ideal cost retained. It does not cancel the full animated or exceptional correction.

RA197's actual first-bottom projected weighted Bockstein obstructions remain binding. RA199 is a constructive genuine degree-one ordinary syntomic class and coefficient-boundary path on the closed component square T=A/(cf), D=A/(f), A/c and their intersection A/(f,c) (before the second root), at enlarged precision M^2. The exceptional companion uses the actual finite order of U and the real Kummer factor. AP190–193 supply the different *ambient supported* scalar log diagram, including the full exceptional projective line and graph intersection J=A/c. One cannot equate the two squares, nor infer that the RA199 class already has the identified supported grade/shift. Its inclusion at enlarged precision reduces to zero at the original precision and does not by itself give the original unlagged compatible system. The actual map from that specified path, together with the other four sectors and the two given marked homotopies, into the original simultaneous supported mapping fiber is still missing. This is the precise next comparison, not another whole-residue section or blanket conductor excision theorem.

RA198 independently corroborates the accepted A43/CB107 prescribed-boundary zero (with the given arithmetic inputs); do not redo that existence calculation. A45/A243's b/2=0 result is retained; d/2 for A244's new reference boundary and exact b,d remain unevaluated. AP189 remains a fallback. RA200's negative degree-direction test for the direct H05 secondary tensor transfer must also be retained. No independent degree result or original logistic asymptotic scarcity is obtained here. AP184's arbitrary-lift counterexample and AP174's finite check do not prove an asymptotic statement, and H's ambient density cannot be substituted for the sparse original family.

## 5. Verification and limits

Run from the repository root:

    node research/additive-period-geometry/check_c39_exceptional_order.js

The checker was executed in the isolated ECMAScript tool, using exact BigInt integer arithmetic. It checked all binomial leading terms and coefficients for p=3,5,7, n=1,2,3, iterates 0<=j<=n and depths up to M(n+2): **10986** leading-term checks and **8134** inverse-depth tests, including the six actual p=5 exponents; all passed. It is an independent check of the binomial/depth algebra, not a computation of any higher prismatic mapping spectrum. The proof of the exact order does not rely on this finite enumeration.

The new geometric comparison is a mathematical proof on the indicated fixed relative tests, with the explicit incidence and relation-complex calculation. Huebner Lemma 2.3/Cor.2.4, Koshikawa–Yao Lemma 2.9/Thm.2.11, Prop.4.5/4.7, Thm.5.1 and (5.12), and BLMP's actual scalar comparison were checked in the cited text and relevant PDF page images; see AP190. No independent review of the entire derived comparison or kernel certification is asserted. The scope of the perfectoid interface is explicitly distinguished from the fixed-logged-prism equivalence. Preserve AP176, AP181, AP185–188, A240/245, AKS38/40 and AHE29 as distinct tests. No central promotion.

## Ordered next steps

1. **C-039 / E-037:** map the actual RA199 coefficient-boundary path and the other original sectors, both native endpoints and both marked homotopies into the full modified total-Cartier supported mapping diagram. Evaluate AP193's thick graph obstruction at its actual degree and precision, then the higher corrections; do not identify the closed component square with the modification branch square. Construct the trace-specific lift or a precise obstruction to it.
2. Keep the actual full row mixing, source equations and inverse precision transitions. Extend the *identified actual* supported correction, not just its scalar Kummer cutoff or strict coherent cancellation, across the required compatible precisions.
3. With A-039 evaluate d/2 via A244's reference or CB108/AP189's actual scalar route. A43's existence and A45's b/2 are already settled.
4. Pursue an arithmetic argument on the original logistic family and a genuinely independent degree mechanism, retaining all finite and real correction costs. No substitution of finite tests, ambient density or RA200's excluded direct transfer.
