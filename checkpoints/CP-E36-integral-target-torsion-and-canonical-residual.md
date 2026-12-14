# CP-E36 — Integral target torsion and canonical residual

Assignment **E-046**; 2026-12-14. Main CP093 9603129d23deab9d32995ed745fe58d7094222dd unchanged at refresh; start E35 743feea3c34eb55eec91d5b2c67ae2a927c366fc. Scope issue #11 comment 7698182806. No main modifications or merge.

## Dependencies and scope

C47 b9505383371326e6b693a1ace4cce00bb7022a52 -> C48 8870557a9c5b0fb93742a390e9175f6d9c420efd; latest C48 checkpoint/reply inspected. Preserve AP218–220's strict charged cotangent return, coherent precision homotopies, exterior multiplicities, and obstruction to delayed ordinary residue recovery subject to its derived base-change hypothesis. T04 56a40e7d2a7cdd0fa1b05982a791f29061b3e2c0 and H14 dedf6905298977657652795bdc0dfd0bd0dfc3ef unchanged. A57 and Support prior audits at CP093 scopes. The actual surviving inverse row and independent primary trace stay separate from the vertical comparison.

Use CP091-M, CP092-M, E34/RA220–222, E35/RA223–225, T04/T17, CP093-P1–2 and C47/AP215–217. The new results concern actual integral target torsion, and the joint W-cover constraint on that torsion. They are an arithmetic instance of the native derived comparison programme, not a general tensor restriction theorem.

[Full proof: RA226–228](../research/relative-addition-geometry/99-integral-target-torsion-and-canonical-residual.md).

## Results proved here, review pending

Write K_g for the genuine animated inverse-factor self-overlap, g=G,h, G=kh, L_i=5^Ni, M=5^n, r^M=5, Z=r^v V, U=1-Z, 1<=v<=L2, Gv<=M, h>=5, k>=5. In particular v=1,2,5 on the actual ell=1 inverse rows. A_g=H^1 fib(S_2(K_g)->S_2(D)) is the integral diagonal kernel, distinct from the strict-precision fiber F_2.

### RA226 — Exact integral weight-one group and genuine weight-two torsion

At the marked-value chart, H^0 S_1(K_g) is exactly the additive norm-loop group D/Z^(g-1), with class alpha_g(c) and Hodge image c(Z q_T-g q_Z). The actual animated weight-one unit comparison and derived completion give equality, not just injection: ordinary units have bounded p-power torsion by the finite ordinary truncation fiber product and finite generic fields; the finite negative-degree groups eliminate the lim^1 term. The strict map on this whole group is zero (multiplier k), so its actual precision connecting map is injective.

For weight two, the genuine integral target classes
    t_g(c,d)=alpha_g(c) cup K(V)+alpha_g((1+r)d) cup K(1+r)
give an injected subgroup (D/Z^(g-1))^2 in A_g[5], with exact selected absolute diagonal Hodge image (Zc,Zd) in (D/Z^g)^2. In fact J_g^2, J_g=ZD/Z^g, is the full selected image of all sums of integral two-weight-one products of total degree one. Arbitrary integral pullbacks from the ordinary intermediate O_g have zero selected pair, by the integral cycle condition with relative derivative g. This is not a classification of all integral higher-weight torsion.

### RA227 — Joint precision and inverse-W constraints

The strict map on the selected integral pairs is multiplication by k, hence zero. Therefore the actual precision connecting map injects the explicit target subgroup, retaining its exact order-five classes.

The canonical integral boundary of CP093-P requires target Hodge pair eta(Z,v r^(v-1)V) modulo Z^h, eta=-4 C_1/U up to fixed orientation. The actual torsion t_h(eta,0) realizes the relative requirement eta Z. For v=1,2, its residual r-form coordinate has depth v-1, outside J_h, excluding the entire stated integral product family even after ordinary O_h corrections. For v=5 the same actual torsion realizes both selected coordinates, but its full connecting image is not computed.

On the actual inverse W-cover, the selected Hodge pair has quotient by the single genuine relation Rvec=(Z,v r^(v-1)V). Its strict transition is zero. The actual canonical boundary is W-null by compatibility of the genuine finite two-path lift, hence any target preimage must be null in this quotient. On J_h^2 the kernel and quotient each have r-length (h-1)v per coefficient rank. For v prime to five the kernel is (r) times the relation line, and the quotient map v A_V-r A_r has image J_h; for v=5 the kernel is the first-coordinate J_h and the quotient the second. This proves an actual coupled W-obstruction to the integral weight-one-product family at v=1,2, not merely two independent tests. The genuinely W-null products alpha_h(c) cup K(U) realize Z times the relation line. Their detected shortfall in this kernel has length v-1 at v=1,2 and v at v=5. These are exact local selected image lengths, not classifications of all W-null classes.

### RA228 — Concrete integral target representative

For primitive-coefficient Q_g=4 C_1[T]_g cup K_g(U), RA223 gives integral boundary 4 C_1 Y_g killed by five. Choose actual s_G at coefficient five with this boundary; put s_h=f(s_G). The corrected Q_G-i_(5,G)s_G and Q_h-i_(5,h)s_h admit integral lifts Pi in A_G and Lambda_h in A_h. Pi reduces to the entire smaller first-bottom cup at k, and coefficient naturality gives

    f(Pi)=k Lambda_h+G b, b in A_h.

Lambda_h has both required integral Hodge coordinates, including the thin absolute layer at v=1,2, because the strict map kills the selected coefficient of s_h and the primitive Q_h conormal is actual. This constructs a genuine integral candidate rather than just a Hodge solution. Its torsion order remains unproved.

Using the actual canonical finite precision path and coefficient exact sequence produces tau in A_h with k tau=f(Pi) and precision boundary +/-beta_k(x_k). Consequently

    tau in Lambda_h+h A_h+A_h[k].

If the larger absolute cup vanishes at c=L1, necessarily tau in f(A_G)+A_h[c]. The exact full source condition from RA224 remains Pi in k A_G+A_G[L2]. We have not proved this saturation or excluded all higher-weight indecomposable torsion. The explicit integral candidate and finite torsion subgroup do not identify the original two marked homotopies.

## Verification

[Checker](../research/relative-addition-geometry/check_e36_target_torsion.js), executed isolated ECMAScript exact integer/finite-field arithmetic: 21,776 checks, including independent truncated root-monomial ranks, W relation/functional, exact strict and coefficient identities. Reproduce with node research/relative-addition-geometry/check_e36_target_torsion.js. Not a computation of syntomic spectra or full torsion. Symbolic proofs use the actual BL animated weight-one comparison/dlog (primary HTML consulted), integral coefficient triangles, actual monic diagonal Hodge presentation and E35 integral symbol theorem. No full TC, Selmer K or Nygaard spectral-sequence computation completed. In particular no unjustified use of bounded-torsion theorems for p-nilpotent rings on this mixed-characteristic overlap. Independent review and kernel verification not obtained.

## Next steps

1. Compute the c-torsion image of the actual integral target coset and source saturation; the missing thin layer now has an actual integral representative, but not a proven torsion representative. Determine the full W path.
2. With C48, retain the separate primary inverse trace and construct the original supported two-mark fiber or an obstruction to its actual realization. Do not retry integral canonical path lifting, the forbidden ordinary second-projection or charged delayed ordinary recovery under its excluded compatibility.
3. Establish independent finite-real comparison, preserving all actual high/inverse/wrapped charges and the native tensor descent constraints. No new degree bound here.

**Status:** exact weight-one group, explicit higher-weight torsion subgroup and joint W image proved; full weight-two torsion, larger absolute cup, original two marks and independent degree remain open. RAG-P1 not met, no qualifying completed-breakthrough alert.
