# CP-E35 — Integral cross-symbol boundary and all-class inverse-root test

**Assignment E-045; 2026-12-14.** Initial and refreshed main CP092 bc3ed8065ee2aae44a5e3664b91531a2868f2654, starting E34 c7d3def6f72ad8063e55ad51dcda2bdc1304550f. Scope issue #11 comment 7695662002. No main modifications or merge.

## Dependencies and scope

- CP091-M and CP092-M: actual smaller-coefficient pre-W cup and absolute higher-conormal obstruction, including the multisite weight-one-product exclusion. E34's relative M8 realizability is retained; not repeated as a new solution.
- C46 f0fb16812127062be6dc3da25ae22654be44e1cb -> C47 b9505383371326e6b693a1ace4cce00bb7022a52. AP215–217 read in full: smaller-coefficient nonzero ordinary absolute detector; actual supported vertical class on the base-changed high ambient with coherent strict-precision and inverse-W paths; separate surviving primary inverse trace; primitive ordinary high Cartier residue return obstructed. This does not yet identify the original two marked maps or descend the vertical comparison to B. The forward phase and C46 generic-compatible second-projection strategies remain closed.
- Refreshed H13 daba25ea55c9b3ddc53587cd8bd8f6e0e92a3e4a and T03 2787cedfbd2d64084089090267d4ad3db98dcf5a unchanged. CP092 reported A56 and Support prior audits retained; no new H/T metric theorem is a premise here.
- Actual inverse-factor chart AP199, E33/RA218–219, E34/RA220–222, AP203, CP091-M and C47 are used at their stated scopes. Keep original high W_hi distinct from inverse W. No general identification of higher-weight syntomic H^0 with products of weight-one classes.

[Full proof: RA223–225](../research/relative-addition-geometry/98-integral-cross-symbol-and-all-class-W-test.md).

## Proved here (independent review pending)

Use the actual marked low-contact row M=5^n, r^M=5, V^M=a, Z=r^v V, U=1-Z, and W^M=U. At the surviving inverse factor ell=1 with v=d=1,2,5. The genuine animated overlap is R=K_G, ordinary truncation D[T]/(T^G-1,Z(T-1)), G=M/L2=kh, h=M/L1>=5, k=L1/L2, 1<=v<=L2. The actual coefficients and full higher Tor are retained.

### RA223 — Exact integral cross-symbol boundary

For the true integral unit classes on the animated overlap put Y_cross=K(T) cup K(U) in H^2 of integral weight-two syntomic cohomology. Prove:

    5 Y_cross=0; exact order 5 if 5 does not divide v;
    Y_cross=0 if 5 divides v.

The ordinary K_2 symbol proof applies to the actual syntomic cup: first establish the universal integral Steinberg relation on the regular Z_5 punctured affine line by the Bhatt–Mathew degree-two comparison injection and the generic root-norm identity. Then pull the relation to the animated affine via its actual units; weight-one integral classes depend on the component in the unit group. Thus a symbol map exists from Milnor K_2 of the ordinary truncation to actual H^2 of the animated syntomic complex, without assuming a map from the ordinary ring back to the animated one. In a common unramified quadratic extension the semilocal residue fields have at least 25 elements; use the classical Dennis–Stein presentation/identities on this 5-fold stable ring. For x=T-1, x Z=0 and 5x=0, one obtains {T,U}=<x,-Z>, killed by five. Expanding the second slot using Z=r^v V yields v<-x V r^(v-1),r>, so the symbol vanishes when 5|v. Descent along the actual quadratic cover is injective on the p-complete cohomology. For the lower bound the integral diagonal absolute Hodge two-form dr omega has quotient D/Z and coefficient a unit times v r^(v-1). This detects exact order five at v=1,2 (and on the ordinary C47 specialization).

This is a computation of the integral symbol, not the finite phase cup. At v=5 its zero value does not imply the latter vanishes.

### RA224 — Full integral Bockstein of the smaller first-bottom phase is zero

The actual primitive-coefficient class Q=4 C_1 [T]_G cup K_G(U), C_1=4(2ell)^3, has integral boundary 4 C_1 Y_cross. Its reduction to k is precisely P=P_{1,k} of CP091-M; the integral connecting map scales by G/k=h, so beta_int,k(P)=0. Thus **the entire genuine weight-two smaller cup lifts to integral H^1**, not merely its relative Hodge coordinate. At prime-to-five v the primitive Q does not have an integral lift, but its quotient-phase reduction does.

Let A_int=H^1 fib(S_2(R)->S_2(D)) be the split integral diagonal group, and choose Pi therein reducing to P (subtract the pullback of the diagonal restriction from any lift). The original true coefficient inclusion gives P_L1=red_L1(L2 Pi). Consequently

    P_L1=0  iff  Pi belongs to k A_int + A_int[L2].

The coset Pi+k A_int is independent of the lift. The *entire* lower-coefficient Bockstein image is exactly the reductions of A_int[L2] at k, by the natural integral-to-finite coefficient triangles. The full higher-weight first-bottom absolute Bockstein is therefore a torsion-saturation problem in this actual integral group. This is a necessary-and-sufficient criterion, not a determination of A_int or proof that Pi has the required order. The integral lift retains the full absolute degree-one component at v=1,2. It is vertical on the actual generic comparison and restricts to a k-divisible integral class on the W-cover and K_h. The prescribed relative paths still have to be lifted.

### RA225 — All-class W-path constraint, including beyond the weight-one subgroup

For any genuine class z in H^0(S_{j+1,k}(R_W)), j=1,2,3,4, R_W=R tensor_D D_W the actual inverse W-cover, its diagonal Hodge coordinate B_W on Gamma_(j-1)(q_V) q_W q_T satisfies

    B_W in (r^((G-1)v)) D_W/k   (relative cycle test);
    B_W in (r^((G-1)v+1)) D_W/k if 5∤v   (absolute cycle test).

These are exact allowed ideals of the indicated Hodge cycles. The actual W derivative has components Z/U and v r^(v-1)V/U, and the q_R raw differential contributes Z^G to the chosen q_T monomials. The displayed ideal conditions follow independently on both form coordinates. They are necessary for the image of every actual syntomic class, not merely products of negative weight-one loops. The converse only concerns the finite free diagonal Hodge complex.

In particular B_W vanishes on the ordinary full defect Z=0. The genuine cotangent maps to the ordinary defect keep the normalized W and T conormals, while q_Z and q_R contribute zero at the diagonal T=1. The actual deck substitution W->WH changes the W conormal by q_H, with the other selected conormals fixed. Thus the deck difference of any such z has zero mixed Gamma_(j-1)(q_V) q_T q_H coefficient on the ordinary double-W defect. The actual smaller-coefficient transgression y_j has a unit there by the genuine torsion-root conormal calculation. Consequently **no such z has deck difference y_j on the ordinary double defect**, even with arbitrary higher-weight corrections. This smaller-coefficient W-path test also holds at depth five; it does not give a new full absolute Bockstein obstruction there.

There is an all-class necessary condition at the larger coefficient. If the true cup at L1 is null, compare its global nullhomotopy with the actual W-root nullhomotopy to obtain z_L1 in H^0(S_{j+1,L1}(R_W)), with deck difference i(y_j) on the ordinary double defect. Its lower reduction must be nonzero in the quotient

    H^0(S_{j+1,L2}(R_W)) /
       im[H^0(S_{j+1,L1}(R)) -> H^0(S_{j+1,L2}(R_W))].

Otherwise subtract a global class to arrange zero lower reduction, and by coefficient exactness write z_L1=i(z_k). Ordinary characteristic-five H^0 inclusion injectivity (RA218) then forces the forbidden smaller deck difference. This excludes every larger-coefficient cancellation adjustable by global classes into a pure smaller-coefficient W correction. It does NOT prove that the displayed quotient invariant is impossible; its higher descent and coefficient lifting remain the genuine question.

## Verification

[Checker](../research/relative-addition-geometry/check_e35_integral_cross_symbol.js), executed in isolated ECMAScript exact integer arithmetic: 391186 recorded diagnostics (297250 actual root-DVR basis image tests of the two Hodge cycle ideals, 100 coefficient-map tests, 132 contact depths, 704 unit coefficients, 93000 ordinary defect multiplication-coordinate tests). Reproduce with node research/relative-addition-geometry/check_e35_integral_cross_symbol.js. These do not simulate syntomic cohomology or K_2. The integral symbol proof, coefficient exact sequence and functorial W detector are symbolic arguments. Primary BL 7.5.6, 7.6.2, 8.4.1–3/14/16; Bhatt–Mathew Thm 1.8 and Prop 5.2; Morrow Remark 3.3, Thm 3.7 and §3.3 checked. References and precise use in the proof. No kernel certificate or independent review obtained. Shared main references not modified; exact new reference links recorded in the branch proof.

## Status and next steps

1. **Highest:** determine whether the actual integral vertical group A_int has a representative in Pi+k A_int killed by L2. Compute the new W-cover lower invariant and its full descent, rather than retrying weight-one product corrections. This is the precise unresolved all-class first-bottom Bockstein question.
2. Lift the actual strict-precision/inverse-W total fiber of C47 if possible; do not identify the split diagonal fiber with it. With C, establish the original two independent source-ideal/Frobenius maps and marked homotopies on that genuine supported diagram retaining the separate primary trace.
3. Prove actual independent finite-real comparison/degree, preserving AP214/RA209–210/216 and H/T's actual costs. No new estimate here.

**RAG-P1 remains unmet.** Substantial partial progress: full *integral* boundary of the smaller first-bottom cup is decided and the all-class W path gives a stronger necessary test. True larger-coefficient vanishing/nonvanishing, original two-mark fiber and independent degree are unresolved. No major completed-breakthrough alert.
