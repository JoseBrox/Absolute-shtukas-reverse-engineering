# AP51–52 — Finite-level marked wild geometry and the remaining comparison functor

**CP-C12, C-004.** This note addresses the original-model higher integral wild task and AP47's comparison-ring issue. It extends the actual marked geometry to the division tower, and separates the effective arithmetic restriction descent from the unproved higher integral geometric identification. It does not complete the latter.

## AP51a. Actual marked division models at potentially good 2

Retain the potentially good field L=Q₂(E[3]) and its smooth proper good elliptic model of AP40, with [L:Q₂] dividing 48 (the Galois image is a subgroup of GL₂(F₃), of order 48), e|24. For r≥1 choose the finite Galois field L_r=L(E[2^r]), B_r=O_{L_r}, e_r=e(L_r/Q₂). Use the base-changed smooth model Y_r and mark the N=4^r sections of E[2^r]. The covers used in the original four-mark division tower have these markings: [2^{r-1}]^{-1}E[2]=E[2^r] on the generic fiber. No assertion that this cover is finite étale over B_r is made.

There is an actual equivariant separated model X_r→Y_r with reduced nodal vertical fiber, all markings smooth and pairwise disjoint, and the following normalized bounds:
$$
 \sum_{Q\ne P}v_2(z(Q-P))=r,\quad
 \sum_{\{P,Q\}}\operatorname{contact}(P,Q)=\tfrac12 N r e_r.
 \tag{51.1}
$$
In the first sum use the local integral parameter only when the difference lies in the formal group; differences not reducing to the origin have assigned zero contact. The second sum is the actual integer intersection multiplicity. Indeed [2^r](z) has derivative 2^r at zero, and its reduction has first nonzero term of degree 2^{rh_F}, h_F=1 or 2. Weierstrass preparation over the complete DVR factors it into a distinguished polynomial times a unit. The roots are the simple generic formal torsion points, all in L_r, and the product of the nonzero roots has integer valuation re_r by differentiating at zero. Translation by a section gives the first identity for every P, and summing it gives the second. Blow up the equivariant set of common smooth centers as in AP37/AP40. Each such center reduces contact multiplicities between all pairs meeting there by one; the sections remain at smooth points of a reduced fiber. Thus there are at most re_r rounds and at most Nre_r/2 centers. This is a geometric existence statement over the actual field of division points, not a local lattice assigned from the desired inequality.

For each m≥0 let L_raw,m and L_sep,m be the actual log m-pluriform lattices with this marked set, before and after separation (use relative dualizing lines, with the strict transforms of the markings). Then
$$
 2^{rm} L_{\rm raw,m}\ \subseteq\ L_{\rm sep,m}
          \ \subseteq\ L_{\rm raw,m}.               \tag{51.2}
$$
The proof is the AP40 refinement of GT23: along a chain of blowups followed by a marked section, a center with s markings contributes s−1 to the relative log dualizing discrepancy. Its cumulative coefficient is bounded by the sum of that section's pair contacts, namely re_r. Every center contains a section that follows the chain. For the m-th power multiply the discrepancy by m. All vertical components have multiplicity one, so multiplying by 2^{rm} covers every discrepancy. Conversely a separated log-pluriform descends off the smooth blowup centers and extends as a section of the original invertible sheaf over the regular surface. This proves both inclusions. Their normalized log costs are at most rm log 2, independent of e_r and the input height. At r=1 this recovers AP40.

## AP51b. Full degree-one logarithmic residue lattice at each level

Let D_r be the disjoint markings on X_r and F_r=H¹_dR(Y_r/B_r). The integral log de Rham hypercohomology H_r of the marked model fits into the exact residue sequence
$$
 0\longrightarrow F_r\longrightarrow H_r
 \longrightarrow \{(a_P)_{P\in E[2^r]}\in B_r^N:\sum a_P=0\}
 \longrightarrow0 .
$$
The pure log dualizing complex and its cohomology are unchanged by the smooth-center blowups, by the argument of AP40; residue exactness is the residue complex with connecting map summation into the free H² with trace. For each P≠O choose f_P on E/L_r with divisor 2^r(P−O), which is principal by the elliptic group law and the degree-zero Picard identification. The function can be taken over L_r (a rational principal divisor trivializes its line bundle over L_r). Different choices differ by a scalar, so dlog f_P is canonically equivariant under the permutations of marked sections. On X_r its divisor has support in the vertical and horizontal normal-crossing boundary, hence dlog f_P is integral relative log differential by the local factoriality argument of AP40.

The rational splitting s(P−O)=(1/2^r)dlog f_P therefore yields the actual two-sided bound, in the same rational splitting,
$$
 2^r H_{0,r}\subseteq H_r\subseteq 2^{-r}H_{0,r},\qquad
 H_{0,r}=F_r\oplus s(B_r^{N-1}).
 \tag{51.3}
$$
For the upper inclusion subtract the split residue after multiplication by 2^r and use exactness of the pure kernel. In fact F_r⊕2^r s(B_r^{N-1}) is already contained in H_r. The generic étale residue sequence (with the Tate twist as in AP40) has the parallel rational splitting by κ(f_P)/2^r and the same two inclusions. Tensor powers of order j, and integral symmetric and exterior powers using the quotient definitions, inherit the 2^{rj} two-sided bounds by functoriality. Saturated submodules and quotient lattices of the same rational subspaces inherit the bounds. All inclusions are equivariant, including when Galois permutes the markings. No assertion is made that the higher Eisenstein *extension* is one of these tensor powers of H_r.

This gives actual finite-level integral geometric models for the marked division tower at potentially good 2, with explicit order-dependent costs and rational splittings compatible with the markings. It does not prove a uniform limit: the bounds in (51.2–3) grow with r, the field of definition grows, and the integral trace operations at successive wild degrees need a separate uniform estimate on the actual higher moment extension. A mere tensor construction from degree-one residue data, or asserting the inverse limit of these fractional lattices is uniformly bounded, would not establish the integral higher comparison.

## AP51c. An unconditional arithmetic descent bound on the actual higher class lattice

For any finite free Z₂-representation T of G_Q₂ (in particular the actual higher Tate-twisted symmetric-power coefficient at the original curve) put Λ_K(T)=im(H¹(K,T)→H¹(K,T[1/2])). For L as above, restriction identifies the rational groups H¹(Q₂,T[1/2]) and H¹(L,T[1/2])^G: use inflation-restriction and averaging over the finite group in characteristic zero. In this common rational space,
$$
 \operatorname{res}\Lambda_{\mathbb Q_2}(T)
 \ \subseteq\ \Lambda_L(T)^G
 \ \subseteq\ [L:\mathbb Q_2]^{-1}\operatorname{res}\Lambda_{\mathbb Q_2}(T)
 \ \subseteq\ 2^{-4}\operatorname{res}\Lambda_{\mathbb Q_2}(T).
 \tag{51.4}
$$
Indeed, an invariant rational class in the image of integral H¹(L,T) has an integral corestriction, and restriction of that class is the sum of its rational translates, hence [L:Q₂] times the original rational class. This does not require the chosen integral representative to be invariant before quotienting torsion. Divisibility of [L:Q₂] by 48 in the sense [L:Q₂] | 48 gives the last inclusion (2-part at most 16). The comparison also holds after intersection with any rational subspace of actual extension classes, such as a selected higher Eisenstein subspace, without loss depending on its height or rank for operator norms. For exterior determinant norms the exponent multiplies by the rank.

This is the actual integral extension-class comparison, complementary to GT21–22's evaluation of pure/filtered endpoint lattices. It establishes arithmetic lattice descent at the original base for these classes, not an ordinary crystalline descent on the bad elliptic scheme. It does not identify the integral geometric realization with these invariant lattices. At L_r the same proof gives [L_r:Q₂], which need not have bounded 2-part as r grows. Do not transfer (51.4)'s bounded field constant to the entire division tower.

## AP52. Comparison-ring issue: a modern alternative and its exact missing hypothesis

The AP47 source issue was re-examined. Tsuji's seminar notes (2001), printed p.7, genuinely describe the relative integral period ring as a completion of an unspecified subring; they do not supply a defining log-PD presentation. Proposition 6.4 and 6.8 use the log ratio and the differential/Frobenius equations, but they do not state a functorial evaluation of the relative comparison at a vertical log point w∈pZ_p. Faltings' almost-étale and Andreatta–Iovita comparison constructions supply related relative rings; this does not by itself identify the specific Tsuji comparison with AP38's period-ring map. I did not independently verify the required equality of comparison functors. AP38's higher evaluated formulas therefore retain the AP47 qualification.

A useful concrete alternative is Kentaro Inoue, *Log prismatic F-crystals and realization functors*, arXiv:2505.01084v2 (5 May 2025). Its Theorem A / Theorems 6.17–18 compare the étale and filtered logarithmic crystalline realizations of an **already constructed analytic log-prismatic F-crystal**, including horizontal components. Proposition 4.19 uses explicit log-PD envelopes for the de Rham comparison. Setting 6.15, Proposition 6.16 and Lemma 6.20 (printed pp.53–55) give comparison on the specified factorizations through framed perfectoid root covers, and the filtered Frobenius diagram. They give a source-grounded way to treat such evaluations without identifying Faltings' historical period ring. The chart A=Z_p⟨T,(1−T)^{-1}⟩ with divisor T=0 is horizontally semistable in the sense of Inoue Definition 2.4 (étale localization of a framed horizontal coordinate); the actual map T↦w to the standard log point is a log morphism because w=p^d v. Its characteristic map is multiplication by d, so a nilpotent horizontal logarithmic residue pulls back with that factor. On the chart with q=t² it gives 2d in the Tate Kummer system. This is the actual log-crystal pullback computation, not a proof of the associated étale class.

**Precisely what is still required for this alternative:** construct an analytic log-prismatic F-crystal on the punctured/marked formal pair realizing the actual compatible trace-moment extension (or the classical polylogarithm), and identify its rational filtered isocrystal with the explicit Bannai–Tsuji one, compatibly with the pullback of the Kummer coefficient and the residue-normalized extension. Then use the comparison for that constructed object and its actual log-point pullback. The functorial crystal evaluation is required on the same point and log structure; at a perfectoid lift one must keep track of the strict factorization condition of Setting 6.15, not assert that every point is a big pro-Kummer-étale object. The log ratio u and its specialization shift ell_w−log_p(w) from AP38 would then be compared inside this actual realization. No such coefficient object and identification have been established here.

This alternative is not automatically supplied by full faithfulness or exactness: Inoue Remark 1.6 explicitly leaves essential-image characterization open in the general horizontal setting. Theorem B's exactness is an equivalence **onto its essential image** in the stated framing range, not a proof every logarithmic crystalline local system lies in that image. Nor does ordinary good-reduction prismatic comparison for the unmarked elliptic scheme establish existence of the higher extension on the marked model. The marked finite-level geometry of AP51 makes the required towers explicit, but constructing this compatible higher coefficient realization with uniform integral estimates remains the task. This is why neither AP47 nor the higher geometric integral wild comparison is closed in CP-C12.

## Source and audit record

- Tsuji, https://swc-math.github.io/dls/DLSTsuji2.pdf, printed p.7, Prop.6.4, 6.8 and Thm.6.9. Rechecked actual p.7 and the period equations; the ring presentation is not supplied there.
- Inoue, https://arxiv.org/pdf/2505.01084, v2 as above: actual pp.3,34,53–55 inspected in page images (Remark 1.6; Definition 4.18 and Prop.4.19; Setting 6.15, Prop.6.16, Thm.6.17–18, Lemma 6.20). It is used here as a precisely limited alternative, not to assert the missing association or essential image.
- Guo–Yang, *Pointwise criteria of p-adic local systems*, arXiv:2409.19742, is relevant to vertically semistable models with trivial generic log structure. Its theorem cannot simply be substituted for a comparison of the whole horizontal logarithmic polylogarithm.
- AP37/AP40, GT21–23, and the standard formal group Weierstrass preparation, blowup dualizing formula, Picard identification and residue exact sequence for AP51. AP51c is elementary restriction-corestriction on actual cohomology groups. No independent proof of a new comparison theorem or full higher geometric integral descent is claimed.
