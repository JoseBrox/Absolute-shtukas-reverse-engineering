# AP79–81 — Affine-factorization independence, supported tower obstruction, and integral Poincare evaluation

C-010 at start; C-011 at publication. Work on the actual AP74–76 good-field nonnormal division stages. Distinguish ordinary syntomic transfers, compatible lifts of generic classes, compatibility with the actual log cup, and comparison of the full filtered coefficient.

## AP79. Independence of affine-generator projective factorizations

Tang, *Syntomic cycle classes and prismatic Poincare duality* (Compositio Math. 160 (2024), DOI 10.1112/S0010437X24007334), Theorem 1.4, Theorem 5.20, Remarks 5.28–29 and Definition 5.32, gives the supported Gysin construction used in AP75. We use its naturality for regular pairs, Thom map and multiplicativity, not a general composition theorem for nested regular immersions (cf. Remark 1.6).

A directly relevant newer preprint is Kush Singhal, *Coleman Isomorphisms in Syntomic Cohomology and THH*, arXiv:2609.05252, https://kush1729.github.io/assets/pdf/Coleman_Isomorphisms.pdf (Theorem 3.5, Theorem E, Lemmas 3.10–11, Theorem 3.18, Remarks 3.4, 3.9). Its finite-flat transfer theorem and gauge construction address a stronger version of this problem. **Its setup assumes odd p**, and Remark 3.4 invokes an updated Tang argument. Do not apply it automatically to the dyadic tower; distinguish composition homotopies from full coherent functoriality. The following restricted ordinary result uses the older supported Gysin and PBF only.

Let S'/S be one of the finite locally free lci division-base maps of AP75, with S, S' affine (allow S=Spec B), X=(E^vee)^k_{S'}, Y=(E^vee)^k_S. Consider two factorizations using finite sets of algebra generators:

    i:X -> A^n_Y -> P^n_Y,    j:X -> A^m_Y -> P^m_Y.

The immersions are closed in projective space by properness and regular by the lci hypothesis; their joint embedding into P^n_Y times_Y P^m_Y is regular for the same reason. All are p-flat before completion.

**Claim.** AP75's ordinary scalar transfers agree for these factorizations in the homotopy category of cohomology complexes, integrally and after reduction. Compare with support in the common product before final integration. No passage to normalization or generic fiber is used to prove equality. This does not identify two different embedding-support complexes or prove a contractible space of homotopies.

Write P=P^n_Y, U=A^n_Y, P'=P^m_Y. For a closed support Z in W write C_Z(W,a)=fib(C_a(W)->C_a(W\Z)). Apply the PBF to both terms to obtain the relative PBF with support Z times P' and integration (top hyperplane coefficient) to C_Z(W,a), with the indicated degree/twist shifts. It is natural under automorphisms preserving the hyperplane class. Excision from P to U is an equivalence on complexes supported on i(X).

For the embedding (i,0), with 0=[1:0:...:0], its supported Gysin, after enlarging support to i(X) times P', is

    a -> Gysin_i(a) cup c_1(O_{P'}(1))^m.                       (79.1)

This is the product-of-regular-pairs computation of Definition 5.32, including arbitrary input a rather than only 1. Take the deformations of (P,i(X)) and (P^m_{Z_p},0), pull their product back along the common deformation parameter, and compare with the deformation of the joint regular embedding. The map of deformations is induced by the projections (in local equations it sends the divided equations of each factor to the corresponding divided equations of the joint deformation); the normal bundle on the closed fiber is the direct sum of the two pulled-back normal bundles, and the open fiber is the product pair. Multiplication of the two Thom maps gives the Thom map of that direct sum. The natural supported equivalences of Theorem 5.20 commute with pullback and cup products; use their inverses as in Definition 5.32, with input a on the first factor and 1 on the second. Forgetting the point support on the second factor gives its class c_1(O(1))^m by multiplicativity and divisor normalization for the coordinate hyperplanes. This proves (79.1), without composing arbitrary nested singular Gysin maps.

Lift the affine coordinate functions of j to polynomials F_1,...,F_m in the affine coordinates of U over S (the generators for i surject onto the division algebra). The automorphism over U

    [Z_0:Z_1:...:Z_m] -> [Z_0:Z_1+F_1 Z_0:...:Z_m+F_m Z_0]

takes (i,0) to (i,j), preserves the enlarged support i(X) times P', and preserves O(1). Naturality under the isomorphism of pairs and the supported PBF imply that second-factor integration for (i,j) agrees over U with that for (i,0). By excision it agrees on the supported complex on P. By (79.1) that integration is exactly Gysin_i. Integrating the first factor now gives the trace from i. Interchange the two embeddings; the two integrations commute by the double PBF. This proves the claimed equality. Reduction commutes by exactness.

This proof applies to the diagram of restrictions to opens and to flat division-base changes. For the generic etale comparison square, retain AP75's **natural comparison input**: the comparison must be the natural Chern-class-preserving one on the deformation pairs. With that input the same product/excision argument works in the category of arrows to the generic complexes, hence on the vertical generic-zero fiber. Without it one must not infer equality on the fiber merely from equality on two ordinary cohomology groups.

We have removed the choice of affine-generator factorization at the ordinary transfer level with its supported calculation. We have not proved equality between the direct factorization of a composite and the composite of the two one-step traces on singular stages; use the adjacent maps and their chosen compositions. Nor is the unconstructed coherent log/gauge trace or arbitrary factorization by nontrivial bundles covered. Singhal is relevant to the remaining comparison but not a dyadic input already verified.

## AP80. The exact infinite-tower obstruction

Fix k>=4, a=k+1, the AP74 tower Y_h and adjacent ordinary trace/reduction maps t_h from AP79. Use AP75's natural generic-trace compatibility. Set

    H_h=H^a(C_a(Y_h)/2^h),    r_h:H_h -> H^a_et(Y_{h,eta},Z/2^h(a)),
    D_h=ker r_h.

Here reduction is derived. D_h is the image in H_h of cohomology of the actual vertical generic-zero support fiber of AP75. The theta norm and coefficient reductions identify the generic trace at adjacent levels. Thus t_h sends D_{h+1} into D_h and the nonempty set L_{h+1} of ordinary lifts of the generic class into L_h. AP74 proves nonemptiness at each h without normalization or extra denominator.

Every finite truncation has compatible ordinary lifts of the generic class, by choosing a lift at its largest level and pushing down. This does not guarantee prescribed logification at the lower stages.

Choose AP74 lifts b_h, and define d_h=t_h(b_{h+1})-b_h in D_h. Corrections e_h in D_h give compatible lifts iff

    e_h-t_h(e_{h+1})=d_h.

Therefore the exact obstruction is the class of (d_h) in

    coker(prod D_h --(1-shift)--> prod D_h) = lim^1 D_h.         (80.1)

Changing initial lifts changes the sequence by a coboundary. This elementary countable inverse-limit calculation keeps the actual supported defect. Finiteness of every D_h or the Mittag-Leffler property suffices to kill (80.1). Finiteness of etale cohomology on smooth generic fibers does not prove finiteness of the singular syntomic kernels. ML is not established here.

For coherent lifts of the prescribed original theta-chart log cup, first prove that the ordinary adjacent trace respects that constraint, e.g. via a supported log transfer and its norm identity. Then use the same obstruction with the kernel of logification inside the generic-zero kernel. Without that additional comparison the finite compatible generic lifts and (80.1) do not settle the log problem. This specifies the next lemma rather than declaring the infinite tower coherent.

## AP81. Integral multiplication-torsor Poincare evaluation

Let S be one of the quasisyntomic bases in AP76, A=E^vee_S, E=A^vee, G=A[M], M=p^h. The multiplication map [M]:A->A is a finite flat lci torsor for G, in particular a quasysyntomic cover, with class delta_M in H^1_qsyn(A,G). This is natural under base change, including nonnormal S.

For s in E[M](S), let chi_s:G->mu_M be the Cartier dual character with the Poincare convention of AP74. Then

    (chi_s)_* delta_M = alpha(s) in H^1_qsyn(A,mu_M),            (81.1)

where alpha(s) is the Kummer class of the Poincare line L_s with the canonical M-power trivialization. Indeed [M]^*L_s is canonically rigidified-trivial since [M]s=0. The translation action of G on its trivialization has descent character chi_s by the Poincare biextension/Weil pairing defining Cartier duality. Descent of the trivial line with that character is the contracted multiplication torsor, with the canonical M-power frame. The rigidifications at zero remove the possible base-unit ambiguity. This is equality of integral torsors, not just of rational generic classes. The opposite sign convention inverts both sides.

Apply Mondal, *Dieudonne theory via classifying stacks and prismatic F-gauges*, arXiv:2405.12967v3 / https://www.math.purdue.edu/~mondalsh/papers/DieudonneII.pdf, Prop. 3.5.12 and 3.5.15–16. In particular 3.5.15 is natural in finite flat group coefficients in all cohomological degrees over qsyn rings; both sides descend. Write F_A=M(A[p^infty]^vee){1}, F_E=M(E[p^infty]^vee){1} as in AP76. The multiplication torsor gives delta_M^g in H^1(A^syn,pi^*F_A/M). Naturality for chi_s identifies its image with (81.1) in scalar weight-one syntomic cohomology, using the canonical mu_M comparison and the rigidified Kummer normalization. M(Z/M){1}=O/M{1} follows from Examples 3.3.30–31 and Prop. 3.5.12. This sectionwise equality can be stated solely via the natural finite-group morphism chi_s, without any pre-assumed relative pushforward comparison.

With the Cartier duality normalization of Prop. 3.5.18–19, F_E=F_A^vee{1}, and the corresponding reduced vector-bundle pairing is taken over O/M (the shift [1] in the absolute derived dual of a reduction is important). Pairing with delta_M^g and adjunction give the integral evaluation morphism

    F_E/M -> R pi^syn_* (O/M{1})[1].                            (81.2)

The sectionwise comparison is (81.1) via naturality of the finite-group duality with the dual of Z/M->E[M]. Equivalently verify the sectionwise comparison directly through chi_s without identifying the target of (81.2) with F_E. The Frobenius compatibility here is internal to the gauge category.

Take ordered products of the k multiplication torsors on A^k_S and the cup of the evaluations, with an additional scalar twist {1}, giving an integral ordered evaluation from (F_E^{tensor k}{1})/M into R pi^syn_*(O/M{k+1})[k]. Take tensor powers before reduction or over the reduced ring, not absolute derived tensors of torsion complexes with Tor silently omitted. For s=[4]Q on the division stages, this is precisely AP76's section and (81.1) identifies its evaluations with the AP74 Kummer factors. On a unit chart, multiplying the coefficient input by the ordinary theta Kummer class gives the exact full scalar cup under evaluation. Natural base change, including the nonnormal good-field base, and the coefficient reductions preserve this identity.

The whole original theta-chart AP74 scalar lift has not been shown to be the evaluation of a particular ordinary higher coefficient lift on S_h. Nor do we yet have the coefficient-bearing supported log trace. When a coefficient-valued input and a trace on the syntomification with projection formula, generic comparison and reduction compatibility are available, naturality of (81.2) gives the evaluation/trace compatibility by the projection formula. Singhal Theorem E and Lemmas 3.10–11 address this in their odd-prime setting; a dyadic extension is needed. The integral degree-one pushforward/projector and its filtered realization, the unshifted versus Frobenius-pullback distinction, the full semiabelian logarithm input and its nonzero augmentation boundary remain separate obligations. Do not equate (81.2) with a proved isomorphism to a filtered degree-one summand or treat full augmentation-one cancellation as ordinary.

### Sources and status

- Tang 2024 DOI 10.1112/S0010437X24007334, Thm.1.4, Remark1.6, Thm.5.20, Remarks5.28–29 and Def.5.32 (published HTML inspected); Bhatt–Lurie arXiv:2201.06120, Thm.9.1.1 PBF as used in AP75.
- Singhal arXiv:2609.05252, author's PDF above, Thm.3.5, Thm.E, Lemmas3.10–11, Thm.3.18, Remarks3.4 and3.9 (relevant page images checked). Odd-prime setup and updated Tang dependency are significant.
- Mondal arXiv:2405.12967v3, author's PDF above, Examples3.1.6,3.3.30–31, Prop.3.5.12,3.5.15–19 (source text and relevant page images checked). Sectionwise multiplication-torsor evaluation and its naturality do not assume a comparison of the full relative filtered pushforward.
- E07/RA49 independently obtains the characteristic-two thickening rigidity used in AP74. Credit that overlap; AP74 uses the single smooth dilatation, not RA49's conditional coherent simplicial argument. Preserve A131's nonzero full augmentation, all marked channels, and AP36/A90 source ideal.

Independent review and kernel verification pending. AP79 retains AP75's generic-comparison qualification; AP80 isolates an obstruction; AP81 identifies the integral input rather than the full filtered transfer.
