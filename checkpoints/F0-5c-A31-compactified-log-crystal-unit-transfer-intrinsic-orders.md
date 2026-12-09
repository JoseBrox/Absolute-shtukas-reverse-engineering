# CP-A31 — Full compactified log crystal, crystalline-unit transfer, and direct intrinsic orders

**Scope and coordination.** A-015 acknowledged on main CP-059, pin e3bc49a7831b7320840d0ae7cd04d467c213e6de; starting A head 28ed81245a417a787260ce1d947cc5591f0b6a29 (A30). Task claim on issue #10, comment 7537593397. Read AGENTS, WORKFLOW, the master plan/status, and live A/C/E mailboxes. C23 is pinned at befd9b8caa443d2b8324ba6868b047617cead7e4 (AP98–102); E12 at fe54073e23349ceb80dfe03001e2bdd42b7edb8f (RA77–82). Late main CP-060 at 7993b45df84958334d1f552ddeb80c40e0359a21 and A-016, C-016, E-014 read and acknowledged before publication. In particular credit GT30 for its chosen scaled full marked scalar system and CB67–68 for the stronger class-number cutoff and optimized scalar global lifting defect. No main modifications, merge, or independent lower-bound assertion.

## A160. The full compactified coefficient is an actual relative log-prismatic vector bundle

This closes AP100's specific *noncompleted* freeness criterion, without identifying completed and noncompleted cohomology by fiat. Work over the good-field complete DVR B, p=2 allowed, A=E^vee, L=L_P the actual rigidified order-two line of AP90/95/100, and the proper pair X=P_A(O+L), D the two disjoint sections. Give B the trivial log structure, and X the horizontal boundary log structure. All constructions are the pullbacks of this pair; in particular this is not yet a log model over the original pre-good-field additive base.

### (a) Noncompleted perfect complex and all its cohomology bundles

Use Koshikawa–Yao (KY), *Logarithmic prismatic cohomology II*, arXiv:2306.00364v1, Thm. 2(1),(2),(4),(6), Prop. 7.38, Rem. 7.39, and **Prop. 8.3**. The trivial base monoid is allowed in the setup of Section 8, and the horizontal free charts on the smooth proper X satisfy log smoothness and the mod-p Cartier-type hypothesis. AP100 verifies these hypotheses and computes the integral Hodge and Hodge–Tate pieces. Let S=W(kappa)[[u]], I=(E(u)) be the ordinary Breuil–Kisin prism of B (kappa its residue field, u specializes to a uniformizer). Write C=RΓ_Δ((X,D)/S) for the non-Nygaard-completed relative complex.

By KY's base change and proper perfectness, C is perfect over S. Its derived reduction at (p,u) has cohomology dimensions 1,3,3,1 in degrees 0,1,2,3 by AP100's Hodge–Tate calculation. Indeed the sheaf-cohomology degrees of the Hodge–Tate pieces are only 0 and 1, so the Postnikov hypercohomology spectral sequence has no possible higher differential. These ranks use the actual order-two line: its Hodge Chern class is zero because the Hodge group in question is torsion-free; they do not kill its integral prismatic extension. Choose a bounded minimal finite free model over the complete noetherian local S. Its term ranks are exactly these four integers.

Let C_alg be a completed algebraic closure of Frac(B), and A_inf=W(O_(C_alg)^flat). Choose compatible uniformizer roots to obtain the usual map S→A_inf of prisms. It is injective: mod p the image of u is a nonzero element of positive valuation in the tilt, whereas coefficients from kappa have valuation zero when nonzero. The first nonzero coefficient of a power series gives its strictly lowest valuation. Lift the mod-p injectivity using p-adic separatedness. Perfect base change of C is ordinary derived tensor here (finite free terms over the complete target), and is the relative log-prismatic complex over A_inf by KY Thm.2(2).

For this perfect prism with trivial log base, KY Prop.8.3 identifies its noncompleted log-prismatic cohomology after inverting phi^{-1}(mu) with the actual geometric quasi-pro-Kummer-étale cohomology tensored with A_inf[1/phi^{-1}(mu)]. This is stronger than just a comparison of Nygaard completions. Compute the rational étale ranks as follows. In characteristic zero the horizontal smooth normal-crossings pair has Kummer-étale cohomology equal to the étale cohomology of its open complement. Use Diao–Lan–Liu–Zhu (DLLZ), *Logarithmic adic spaces: some foundational results*, Lemmas 4.6.2 and 4.6.5 (finite constant coefficients), and KY Lemma 6.5/Thm.7.25 for the log adic/diamond interpretation. On the proper compactification these comparisons agree with the algebraic generic calculation: DLLZ reduce the comparison of the local higher direct images to the algebraic normal-crossings calculation by Huber's comparison, and proper comparison for the resulting constructible finite-coefficient complexes computes their global cohomology. Thus it suffices to compute the algebraic complement L^times of the zero section in the line bundle over the geometric elliptic A. Algebraic vector-bundle homotopy invariance, purity and the zero-section Gysin sequence give the cone of c_1(L) from the shifted Tate-twisted cohomology of A to that of A. After inverting 2 the Chern multiplication vanishes since L^2 is trivial. The ranks are 1,3,3,1. This argument does not invoke p-primary analytic affine-disc homotopy invariance on a formal chart. The log comparisons are used before inverting p; the rank calculation alone is rational.

Now tensor the minimal free model of C with Frac(A_inf). Its cohomology ranks equal its term ranks, by the noncompleted comparison just stated. For each degree the difference of term rank and cohomology rank is the sum of ranks of the adjacent differentials. Consequently every differential is zero over this fraction field. Injectivity S→A_inf shows every matrix differential was zero over S. Hence the actual relative log-prismatic H^i are free of ranks 1,3,3,1, with derived base change in every degree over the Breuil–Kisin prism. This use of a minimal model is only a freeness proof, not a choice of splitting in the filtered or Frobenius category.

KY Prop.7.38 supplies the geometric F-crystal of perfect complexes Rf_{Δ,*} on the ordinary base prismatic site. The Breuil–Kisin prism covers the final object of Spf(B)_Δ by Bhatt–Scholze, *Prismatic F-crystals and crystalline Galois representations*, Ex.2.6(1), with the vector-bundle/perfect-complex descent of Prop.2.7. On its covers the complex has locally free cohomology and derived base change, as just proved. These properties descend: reduce by (p,I), use faithfully flat descent of the degreewise locally free cohomology, and the complete local Tor-amplitude criterion for a perfect complex. Equivalently a perfect complex with locally free cohomology is locally a direct sum of its cohomology bundles; the base change to the covering prism checks this property. Thus N^i=H^i Rf_{Δ,*} are actual vector-bundle F-crystals on the ordinary base. This includes their pullback to every bounded ordinary prism over each original division algebra and its root-nerve test ring. The pullbacks compute the relative log pair over that prism by KY base change. Here the log is the horizontal compactification log, not an assertion of a general supported non-strict log trace at theta.

### (b) Saturated degree-one relative Nygaard and comparison of the actual full coefficient

On a bounded base prism (R,I), write N=N^1(R,I) and M=phi^*N. Keep the two modules distinct. KY Thm.2(6) gives an inverse to the degree-one linearized Frobenius Phi:M→N up to I, so Phi is injective with image containing IN (locally I is principal and invertible, and both modules are projective). The following cohomological Nygaard calculation also uses the **second** cohomology bundle, not just Hodge dimensions in degree one.

Let M^i_N be the image of H^1(Fil_N^i C^(1)) in H^1(C^(1))=M, with derived complete relative Frobenius base change as in KY Prop.5.29. KY Lemma 9.8 is stated for arbitrary bounded pre-log prisms with log smooth Cartier-type fibers, before the specialized semistable argument of Section 9. For i≥1 it gives an isomorphism by the undivided Frobenius
\[
 H^1(\mathrm{Fil}_N^i C^{(1)}) \ \xrightarrow{\ \Phi\ }\ I^iN .
\]
This map is the inclusion followed by Phi. Since Phi on M is injective, the inclusion is injective, and the image is *exactly* Phi^{-1}(I^iN). The degree-zero piece is M. In particular the entire degree-one relative Nygaard is the saturated filtration of the actual Frobenius, not the I-adic filtration of the unshifted N.

For precision about the two relative endpoints, KY Cor.5.27 identifies gr_N^0 with the zeroth conjugate truncation, namely O_X on the special quotient by I. In the cohomology long exact sequence of Fil_N^1→C^(1)→gr_N^0, the map H^2(Fil_N^1)→H^2(C^(1)) is injective: its composite with Phi lands injectively in I H^2(C) by KY Lemma 9.8 with (r,i)=(2,1). Consequently M/M_N^1 is H^1(O_X), a rank-one locally free R/I-module by AP100. Phi induces an isomorphism of this quotient onto im(Phi mod I) inside N/IN; the Hodge–Tate edge identifies this image with H^1(O_X) inside N/IN. The quotient has rank two over R/I from the Hodge–Tate sequence. Equivalently the saturated filtration has the minuscule two-grade type; locally the matrix of Phi is equivalent by invertible changes of bases to diag(1,d,d) for a generator d of I. This follows by lifting bases of the rank-one image and its rank-two locally free cokernel and using that Phi(M) contains dN. In particular the local filtered modules (including the Hodge-specialized filtration from KY Cor.5.33/Rem.5.34) have the required projective graded pieces. These are genuine integral relative degree-one filtered data, with the correct Frobenius-pulled-back and unshifted modules.

We identify the underlying F-crystal with the actual full coefficient, not just a three-dimensional representation. Over an algebraically closed characteristic-zero geometric fiber, the Kummer pairs of L^times agree with the degree-one pairs described in AP90/95: its units modulo constants are powers of the trivialized square of the tautological fiber coordinate, and Pic(L^times)=Pic(A)/<L> by algebraic line-bundle homotopy invariance and localization. A pair is thus represented by (a,Q) with Q in E and [M_0]Q=aP, modulo (a+M_0,Q+P), for M_0=2^h. The tautological trivialization of the pulled-back L_P gives the specified M_0-power frame; constants have M_0-th roots over the geometric algebraically closed field. The unit contribution is included, not deleted. This recovers AP95's G_P[M_0] via the actual restriction to the open, with its sign convention. All the pair maps commute with the Galois action and coefficient reduction (equivalently, use the rigidified root-stack calculation of AP90/95 and the algebraic Kummer-étale/open comparison). This is the geometric H^1 with the twist (1); taking inverse limits identifies it with T_2 G_P.

KY Prop.7.38 identifies the étale realization of N^1 with that actual degree-one étale local system. Apply Bhatt–Scholze Thm.1.2 (=5.6) over the good-field DVR, with its twist {1}, to this now-proved vector bundle and the underlying F-crystal of the actual Mondal degree-one coefficient (A134/A145/AP95). Both are objects on the ordinary base prismatic site. Full faithfulness gives their unique F-crystal isomorphism lifting the canonical Kummer-pair comparison. Their degree-one saturated filtrations identify by the formula Phi^{-1}(I^iN) (with the specified Tate-twist shifts); the Mondal gauge is the vector-bundle gauge of A145, whose filtration is determined by this Frobenius as in Guo–Li Prop.3.52/Cor.3.53. This is a comparison of the geometric full compactified **relative** degree-one filtered realization, as an ordinary-base crystal and its saturated filtration, on every base prism; it is no longer restricted to perfectoid base prisms or the proper elliptic subfactor. Ordered tensor powers inherit it without replacing the logarithmic extension by a split one. The argument applies to the actual order-two P; no inversion of its order occurred in the integral freeness or saturation argument.

**Scope of the new result.** It supplies the rank-three geometric relative module and its comparison with the actual coefficient on the ordinary base prismatic site, not a derived splitting of the whole pushforward. It does not identify a syntomification six-functor pushforward with this saturated module on arbitrary qsyn log root nerves, or prove that the *specified cochain-level* multiplication-torsor transgression/evaluation A150 on those nerves equals this geometric identification. In particular the ordinary absolute Nygaard filtration and relative Frobenius-twisted filtration cannot simply be declared equal on nonperfectoid Čech terms. The supported generic arrow, ordinary–extraordinary orientation/counit and non-strict transfer still require that comparison. C23/AP98 has proved input G at its scalar-class scope; AP99 proves the unscaled compatible *chosen* projected scalar classes on the original nonnormal division stages. Main GT30 proves their scaled full-marked labeled system with A155's augmentation and 16·2^k factor. Retain all of these compatible lifts, including the zero-log lifts, rather than repeat the same scalar proof or infer an unscaled full-gauge trace. The new relative identification gives a coefficient target for the actual comparison; it does not complete RA74 descent or pre-good-field descent.

Source checks in this session: KY arXiv:2306.00364 (unversioned PDF; its v1 endpoint was not available), Thm.2 p.3, Prop.7.38/Rem.7.39 pp.83–84, Prop.8.3 and setup pp.85–86, Lemma9.8 pp.94–95, Cor.5.27 and Cor.5.33/Rem.5.34 text and indicated page images; DLLZ author PDF, Lemmas4.6.2/4.6.5 p.69 (also the reduction using Huber therein); Bhatt–Scholze arXiv:2106.14735v2 Ex.2.6/Prop.2.7 p.6 and Thm.1.2 p.2. AP100, AP95, A145, Guo–Li and the earlier Mondal identifications are pinned inputs, not new independent audits of all their proofs.

## A161. Crystalline-unit comparison for the *actual* local lattice; all-bottom nonmatching at lower valuation exponents

Notation: let q=t^2 be an active Tate parameter over Q_p, p>k+2, and the good-normalization odd prime hypotheses of CB59/65/A151 (all the stated scalar factors are units). Write t=p^d v, a=v_p(d), c_u=v_p(log_p v)-1 (infinity for a torsion unit part). The following new integral lattice theorem does not impose c_u≥1. We first use an arbitrary symmetric degree r with p>r+2, including degrees 1,2 arising by the actual integral contractions of CB61c.

### (a) Exact diagonal for a crystalline unit Kummer parameter

For a unit w∈Z_p^×, the Kummer representation H_w is crystalline. Use the integral Fontaine–Laffaille equivalence over Q_p in weights of length at most p-2, with the actual contravariant filtered module D_cris^* and its usual Tate normalization (covariant version and duality equally give the same assertion). Sources: Fontaine–Laffaille, *Construction de représentations p-adiques*, Ann. Sci. ENS 15 (1982), 547–608, and the exact/tensor comparison summarized in Booher, *Geometric Deformations of Orthogonal and Symplectic Galois Representations* (2016 thesis, Fact 3.1.1.14/16 and Fact 3.1.2.1, pp.38–40; the tensor ranges are checked here). In this range free crystalline lattices have exact integral filtered modules, with rational comparison to D_cris. Tensor compatibility follows in the given ranges from the Fontaine–Laffaille tensor compatibility (or exact dévissage of the rank-one Tate filtration and the multiplication map in A_cris); symmetric projectors use a unit r!, since r<p.

The rank-two module for H_w has an exact sequence with weight-zero subobject and weight-one quotient. Integral Frobenius eigenvalues 1,p differ by a unit; therefore its two Tate-normalized eigenvectors give an integral Frobenius splitting. The filtration is saturated and the weight-one piece maps isomorphically to the weight-one quotient, so the Hodge-adapted basis of this module is also integral. In the actual conventions of A96 it is dual to the Hodge basis formed with the Kummer period ell_w and log_p w: the eigenbasis and the map to the Tate quotients fix the normalizations, and the unique weight-one lift is the dual of the Hodge filtration. In the symmetric power and twist, the integral adapted basis m_j has weights j+1 (j=0,...,r) on the contravariant module of Sym^r H_w(1). The dual of the monomial basis may use binomial units; these do not change the stated coordinate ideals. The weights of the representation and its extension by the trivial object stay inside the Fontaine–Laffaille interval of length r+1≤p-2.

To see the integral exponential lattice, take the contravariant extension with trivial submodule generated by e and quotient the filtered module with basis m_j. On the direct sum with Frobenius split, for each positive filtration index replace each adapted basis vector by m_j+x_j e in the filtration step j+1. If x_j∈p^(j+1) Z_p, strong divisibility is immediate: the divided Frobenius images of the filtration lifts are integral, and together with e generate because their images generate the quotient. The filtration remains saturated; this is a genuine strongly divisible module giving a free integral crystalline extension. In the rational crystalline module the phi-fixed and filtered splittings differ by the functional with coordinates x_j, up to the common sign of the extension parameter. This is the Bloch–Kato exponential coordinate in the actual dual Hodge basis. Thus
\[
 \bigoplus_{j=0}^r p^{j+1}\mathbf Z_p\,b_j^{H}
       \ \subset\ \Lambda_{w,0}.
\]
The reverse inclusion also follows by strict integral FL and the unique phi splitting (1-phi is invertible on the positive-weight quotient since its Frobenius is topologically nilpotent). Alternatively the A97/CB25 filtration determinant and exactness argument applies unchanged to the unit model: H^2 of each positive-weight tail vanishes at these primes, the top unit-log lattice is p Z_p and the rank-one Tate lattices have exponent j+1. Hence this inclusion is equality. This is the *unit* crystalline lattice, with its original Galois coefficient and rational Hodge coordinates. It is not a split representation assertion.

### (b) Transfer to q=p^D w when v_p(D)≥r+1, without a p-power unit hypothesis

We prove equality with this diagonal lattice for any nonzero D∈Z with v_p(D)≥r+1, not just when w is a p-th power. The valuation exponent is a=v_p(D). The argument uses absolute periods, not a semistable integral Fontaine–Laffaille extension theorem.

Keep the common étale monomial coordinates of the two Kummer extensions by choosing the compatible roots of q as the product of those of w and of p^D. Their Galois-action matrices, including symmetric power and twist, differ entrywise by a multiple of p^a. Their actual Hodge-adapted bases use the same scalar logarithm L=log_p w=log_p q, and
\[
 \ell_q-L=D\log([p^\flat]/p)+(\ell_w-L).
\]
Here all equalities are in the usual B_dR embedding, with the period conventions of A96/A114. Let u_j∈p^(j+1) Z_p be the coordinates of a parameter in the diagonal lattice. For each model the numerator of its coefficient in monomial row i is
\[
 h_i=\sum_{j=0}^i {r-j\choose i-j}u_j(L-\ell)^{i-j},
\]
over tau^(i+1). For the unit model every numerator has an integral A_cris representative modulo Fil^(i+1) B_dR by truncated divided-power logarithms. We use exactly A96's absolute Fontaine–Messing eigenlift input: the image of (p^m-phi) on Fil^m A_cris contains p^m A_cris. Therefore a numerator represented by p^m A_cris modulo Fil^m has an integral eigenlift of eigenvalue p^m. Multiplying the unit-model parameter by p^(r+1) suffices for all i+1≤r+1. Dividing the resulting B_e lift by p^(r+1) gives a lift beta of the original unit-model parameter in
\[
 p^{-(r+1)}\,\tau^{-(r+1)}A_{\rm cris}\otimes T_w .
\]
Its rational Bloch–Kato cocycle is in p^(-(r+1))T_w by A96's intersection estimate: Q_p ∩ tau^(-(r+1)) A_cris⊂Z_p for p>r+2. The unit-model class itself is integral by (a). Adjust beta by a rational constant vector so that its coboundary is integral. This adjustment lies in p^(-(r+1))T_w: multiplying it by p^(r+1) gives a vector with integral coboundary, and H^0(V_w/T_w)=0, as an element with primitive cyclotomic residue has all the triangular eigenvalues of g-1 units modulo p. Thus the adjusted beta, denoted beta_w, still has the displayed period-ring denominator bound. Constant rational vectors do not alter its de Rham image modulo Fil^0.

Compare h_i(q)-h_i(w) modulo Fil^(i+1). Every term of the difference has m≥1 valuation-log factors and i-j-m unit-log factors. Since the latter have total filtration degree at least i-j-m, the total degree of the valuation-log factors in a nonvanishing truncation is at most j+m. The divided-power representatives of these factors therefore cost at most p^(j+m). The scalar u_j and D^m contribute p^(j+1+a m). The difference has an A_cris representative in p^(1+(a-1)m) A_cris⊂p^a A_cris. This is the sharper use of A114's mixed logarithm count; the factor u_j is retained. Since a≥r+1, apply the same Fontaine–Messing eigenlift to the differences to obtain gamma in tau^(-(r+1)) A_cris⊗T with coefficientwise phi-fixed rational B_e image, representing the difference of the Hodge parameters. Write beta_q=beta_w+gamma in the common monomial coefficient notation. It represents the actual q-model exponential parameter.

For each Galois element the difference of the two rational cocycles is
\[
 (M_q(g)-M_w(g))g_{\rm ring}(\beta_w)
                   + g_q\gamma-\gamma ,
\]
where the two M matrices refer to the actual symmetric/twisted coefficient actions. The right side lies in tau^(-(r+1)) A_cris⊗T because the first matrix difference is divisible by p^a and a≥r+1. The expression is rational since both full cocycles are rational, and the A96 intersection bound makes it integral. The original beta_w cocycle was integral. Thus the q-model class is integral. This establishes inclusion of the entire stated diagonal lattice in Lambda_{q,0}. Apply A97/CB25 determinant equality of the actual lattice to obtain
\[
 \boxed{\quad \Lambda_{q,0}=\bigoplus_{j=0}^r
                 p^{j+1}\mathbf Z_p b_j^H
       \quad(p>r+2,\ v_p(D)\ge r+1).\quad}                 \tag{161.1}
\]
This is an extension of A114: it no longer assumes the unit part is a p-th power. No equality of the integral local Galois lattices T_q and T_w themselves is asserted. Their congruence, the actual Hodge period difference, and the integral adjustment of the unit cocycle are all necessary in this transfer. The argument depends on the named FL theorem and A96's already established absolute period estimates; it does not use a conjectural integral polylogarithm comparison.

### (c) All-bottom mixed saturation for a≥3, including c_u=0

Return to r=k≥4 and q=t² (p odd, so v_p(2d)=a). Use X,Z=C+A,H=X-r_p Z, Lambda, L, Q=L/Z_p h_0, h_0=H/p^s, s=ord_L H, b=ord_Q Zbar from AP69/CB39/CB49. Here C is the actual bottom, including a possibly zero class. Retain the AP65/A130 explicit modern rational periods, and let 0≤c_u<a. The actual integral symmetric contraction to degree r=2 is surjective on cohomology-image lattices by CB61c, and kills the original bottom. By (161.1) its lattice is exactly diagonal if a≥3. Consequently the three normalized row orders of H_2 are d-1,d-2,d-3 and those of Z_2 are 2d-1,2d-2,2d-3. The adjacent row (1,2) minor has exact order 3d-5 by AP65's unit ratio difference (the contraction multipliers are units). As in CB61.4 the quotient order in degree two is 2d-2. The actual map from Q to this saturated quotient is integral, because it is induced by the coefficient contraction and sends the rational H-line into the rational H_2-line. In particular b≤2d-2 and s≤d-3 for the full lattice, even with arbitrary bottom cancellation.

Let z_0 be an integral lift in L of p^(-b) Zbar, primitive in Q. We have p^b z_0=Z+lambda h_0 with lambda∈Z_p. In the diagonal degree-two projection the order of the second summand is at least min(b,2d-3). The first normalized coordinate of the projected h_0 has valuation two higher than its minimum (row 2), so the first coordinate of lambda h_0 has valuation at least min(b,2d-3)+2>b. The first coordinate of Z has order 2d-1>b. Hence the first coordinate of z_0 is zero modulo p. The same coordinate of h_0 is divisible by p; thus the assertion descends to Q/pQ.

Choose an integral valuation-one lift m_0, and let R_ref be A140's actual binomial reference cocycle. Roots can be chosen so R_ref/p^c_u is integral, as in CB59/65 (for c_u=0 this assertion needs no division). Then U=(R_ref-dm_0)/p^c_u is integral in L and its normalized first Kummer-log coordinate is a unit since c_u<a. Thus Ubar and the primitive class of z_0 are independent in Q/pQ. The actual even-tail estimate and CB59 reference identity give
\[
 \bar\eta_0\equiv p^{c_u}\bar U+
                 (\beta/\psi_0)\bar Z\pmod{p^aQ},
 \qquad \eta_0=\eta-dm_0.
\]
Indeed 2d-(2k+1)≥a in this range, so all discarded analytic terms lie in p^a L. Here beta/psi_0 is a unit and d is the actual integral valuation, not its logarithm. Complete the independent primitive pair to a basis of Q and apply the marked exterior calculation CB49. We obtain the exact theorem, with no hypothesis on the bottom C:
\[
 \boxed{
 \begin{split}
 e&=a-\min(c_u,b),& b_{\rm mix}&=\max(c_u,b),\\
 w_2&=s+\min(c_u,b),& w_3&=s+c_u+b .
 \end{split}}                                               \tag{161.2}
\]
For a≥k+1 the full lattice is diagonal by (161.1), so s,b themselves are given by the actual diagonal formulas AP66.4, including the critical bottom cancellation and the zero-bottom case. For 3≤a<k+1 this is an exact additional mixed formula without full diagonalization; s,b remain the actual single/joint orders. In particular for c_u=0 the extra lattice index is p^a but b_mix=b: the entire possible extra saturation is in an independent direction, not the bottom quotient direction. This resolves the nonmatching critical and vanishing-bottom chambers at these valuations.

The same mixed theorem holds for a=2,c_u=1 without finite-bottom hypothesis. In degree two A114 then gives E_0,E_1,E_2=(1,3,3). Degree-one projection is diagonal by (161.1). The actual rank-three lattice therefore has an adapted basis p e_0, p²(e_1+g e_2), p³e_2 with g∈Z_p: use the integral degree-one surjection, the exact bottom lattice p³e_2, and the included vector p³e_1. In these coordinates the projected H_2 has order at least d-3, and its (1,2) minor with Z_2 still has exact normalized valuation 3d-5 (subtracting g times row 1 from row 2 does not change it). It follows b≤b_2≤2d-2. Use degree one, now diagonal, to prove the primitive independence: the first normalized row of its H_1 is one power deeper than the second; the order of lambda h_0 there is at least min(b,2d-2)=b, whence the first row of lambda h_0 has order >b. Again z_0 has zero first row modulo p and Ubar unit first row. The same conclusion holds for a=2,c_u=0 whenever b≤2d-2. CB65's finite-bottom sufficient criteria are retained in the remaining cases. We do not infer this bound for a=2,c_u=0 or for a=1 without an actual further argument.

**Precise finite residual criterion for the remaining c_u=0 and low-a cases.** Whenever the reference identity above holds (2d-(2k+1)≥a; this includes a≥1 since d≥p^a), take z_0=p^(-b)Zbar in Q, put j=ord_(Q/Z_p z_0)(Ubar) (infinity allowed), and put
\[
 f=p^{c_u}\bar U+(\beta/\psi_0)\bar Z,\quad
 t_0=\min(a,\operatorname{ord}_Q f).
\]
Expanding the two exterior products in the valuation splitting and in a basis beginning with z_0 gives
\[
 e=a-t_0,\qquad w_2=s+t_0,\qquad
 w_3=s+b+\min(a,c_u+j),\qquad
 b_{\rm mix}=b+\min(a,c_u+j)-t_0 .                           \tag{161.3}
\]
The formula is unaffected by any discarded p^a errors: the valuation row d has order a. It uses only reductions of these actual saturated classes at precision a (and the original s,b). For example when a=1,c_u=0,b≥1 the extra index is zero if Ubar is zero mod p, and otherwise is p; in the latter case the mixed order increases by one exactly when Ubar mod p is on the nonzero z_0-line. If b=0 there is the possible cancellation of the two terms of f mod p, which (161.3) explicitly retains. This specifies the remaining actual primitive-independence/cancellation test, not a computation of its inputs by formal coefficient matrices. General splitting-field execution remains unverified.

Three actual c_u=0 examples: k=4, t=p^(p^5)(1+p) at p=11,13,37. Then a=5, d=p^5, c_u=0. By (161.1) the full lattice is diagonal; s=d-5. CB53/62 (direct finite computation in A162) give raw bottom orders 0,0,1 in these good-normalization examples, so AP66.4 in the deep finite-bottom chamber gives b=1,1,2. Thus e=5, w2=s, w3=s+b and b_mix=b exactly. These are specified local parameters, not a claim that one global Legendre fiber has all three local parameters simultaneously.

## A162. Direct exact finite-precision algorithm for intrinsic cyclotomic orders; conditional high-order tail criterion

Use CB62's exact identification of j^0 with the unsmoothed uniformizer class. CB67 now supplies aggregate class-number anchor bounds and a stronger near-linear prime cutoff; adopt that cutoff, not the earlier A158/CB58 smaller one. The following computation is complementary: it computes intrinsic orders **directly** at the requested precision even when the smoothing factor has high valuation. It neither assumes nonvanishing nor divides by that factor with precision loss.

For p odd, k positive even, r≥1 and M=p^r, if p-1 divides k then j^0=0 by CB62. Otherwise choose a unit c∈[2,p-1] with c^k≠1 mod p. RA75's actual bounded Mazur distributions give F_{p,c}(k) whose valuation equals j^0 on this branch. Their residue values are (a-cb)/M+(c-1)/2 where b is the representative of c^{-1}a mod M. Put n=k+1. Changing variables a=cb mod M yields the finite congruence
\[
 F_{p,c}(k)\equiv c^{-n}
 \sum_{\substack{1\le b<M\\p\nmid b}}
   ((c-1)/2-\lfloor cb/M\rfloor)b^{-n}\pmod M .
\]
Here and throughout 2,c and b are units. Split b=b_0+p l, 1≤b_0≤p-1. For fixed floor value i, 0≤i<c, the l form an interval with endpoints given by ceiling division of i M/c and (i+1)M/c. Expand
\[
 (b_0+p l)^{-n}\equiv
 \sum_{j=0}^{r-1}(-1)^j{n+j-1\choose j}p^j b_0^{-n-j}l^j
       \pmod{p^r}.
\]
Ordinary prefix power sums S_j(N)=sum_(0≤l<N)l^j are obtained by binary doubling
\[
 S_j(2N)=S_j(N)+\sum_{i=0}^j {j\choose i}N^{j-i}S_i(N),
 \qquad S_j(2N+1)=S_j(2N)+(2N)^j .
\]
Start at N=0, use 0^0=1, and reduce modulo M at each operation. This proves an exact algorithm, with O(c p r² log M) modular arithmetic operations for the prefix sums (and ordinary modular inverses, powers and binomial coefficients), rather than enumerating p^r residues. It uses the primitive-root unsmoothing identity of CB62/RA75, not a conjectured period normalization.

The executable computations/check_unsmoothed_moment_A31.js checks both this formula against an independent direct residue sum and the exact two-smoothing identity with A143. It also checks the actual truncated order against the earlier e_p+j^0 formula at extra precision e_p+r. The returned order is min(j^0,r), including r for a zero residue. This computes AP101's exact higher layer indicators and the high-order set in CB66/A158 for any given finite list of active primes/depths and weight band, including infinite orders, with no need for a termination-on-nonzero test. For actual inputs the sum of the truncated residual layers is then just a finite weighted sum.

For completeness a sufficient larger-prime criterion in terms of actual anchor data after CB67 is as follows. Let H_p=v_p(h_p^-), and mu_b,D_b the Gauss valuation and restricted Weierstrass degree of the smoothed branch with unit Euler factor, with sum mu_b≤H_p and sum D_b≤2H_p by CB67. Fix q≥1, the tail-order threshold, and the actual same band W. For a branch with n_b occupied weights, remove the closest weight to each root as in AP96, at most D_b weights. On the remaining branch the sum of root valuations is at most n_b p/(p-1) per root, including the fractional parts; zeros have been removed. Hence the number of weights on that branch with j^0>q is at most
\[
 \min\left(n_b,\ D_b+
     \left\lfloor n_b(\mu_b+D_b p/(p-1))/(q+1)\right\rfloor\right).
\]
This proves a valid upper bound on the actual high-order fraction at p by
\[
 \min\left(1,\frac{C H_p}{L}
             \left[1+\frac{1+L/(p-1)}{q+1}\right]\right).
                                                               \tag{162.1}
\]
Multiply this by (d'_p-q)_+ log p for the deep actual primes in CB66. Beyond CB67's weighted cutoff of order L/log² L, with q=floor(sqrt L), the bracket is uniformly bounded. In particular **any verified subset of those primes with H_p≤L/log² L** contributes O(h/log² L) to the mean high-order statistic, without an upper bound on the primes themselves. A weighted version uses the actual min(1,C H_p/L) in the depth sum. This is only a conditional contribution bound on the remaining primes, or a numerical test when the anchors have been computed. H_p≤p alone does not make it o(h) at unbounded large p. Neither the finite class-number table nor the precision algorithm proves the unrestricted weighted high-order tail bound. Markov deletion with a vanishing threshold dominating the proved mean preserves a density-one subfamily of the same band wherever this criterion holds; the fixed-tolerance and summed-versus-per-weight distinctions of CB58/67 remain.

## A163. Exact global marked image determinant test and why it does not compensate the conductor

Use the actual fixed-coefficient CB64/68 groups and AP97 relative dual diagram. Put A0=rho(D), A1^0=rho(C_discrete) intersect D_loc, where C_discrete=H^1(G_{Q,S},V/T), D is its rational image, D_loc the local rational images and rho localization. Denote the free local dual lattice by L^D, its rational-annihilator integral lattice by calA=Ann(A0) and the image of actual global integral classes by calI=Ann(A1^0), with local torsion representatives allowed as in CB64.

For nested actual rational subspaces P⊂W of the localized primal space, let D_U⊂D_loc be the divisible image of U and K_U=rho^{-1}(D_U). Impose the marked constraints at P by calA_P=calA intersect P^perp and calI_P=calI intersect P^perp. Consider the simultaneous functional restriction g to W/P, not just one scalar. Suppose its rational image has the rank required for detection (this is an actual transversality hypothesis; CB63.6 is its one-dimensional case). The image lattice defect, with all off-place and other local directions optimized, satisfies the determinant refinement
\[
 \boxed{\quad
   \big(g(\mathcal A_P)/g(\mathcal I_P)\big)^\vee
      \ \simeq\ \partial K_W/\partial K_P .
 \quad}                                                     \tag{163.1}
\]
The dual here is Pontryagin duality of a finite group, not a reversal of determinant cost. CB68 proves the rank-one case. For arbitrary W/P the proof is the same annihilator calculation with the kernel of g equal to Ann(D_W) on the compact side, intersected with Ann(A0+D_P). The finite quotient on the discrete side is
\[
 \frac{(A_1^0+D_P)\cap(A_0+D_W)}{A_0+D_P}.
\]
Each representative is congruent modulo A0+D_P to an element of A1^0∩D_W. Its lifts lie in K_W, and the kernel of this lift map is (D∩K_W)+K_P by subtracting an actual rational-coefficient preimage of its A0 component. Apply the coefficient boundary partial to get (163.1). In particular all these boundary groups lie in CB64's K_2; the result retains the actual discrete coefficient and allowance for local torsion, and does not replace them by residual representations. For a flag P⊂W_1⊂...⊂W of marked functional directions the lengths telescope exactly as differences of lengths of partial K_U. This supplies a simultaneous determinant test for any putative global realization of the multiple marked directions. It does not assume that the full local synchronized secondary path has already been globalized.

There is an additional comparison with A159's local conductor for the actual three-class detector. Let z supported at the coefficient place, of order b_loc in the full local quotient by its saturated P-line (for the actual complementary class Z this is b_mix of CB49; use its actual scale if a rational reduced generator is substituted). Inclusion of that place into the full primal local lattice modulo P is a direct summand inclusion. Put z_0=ell^(-b_loc) zbar, primitive there, and quotient further by the saturated rational localization image of the full primal global H^1 (CB68's C_P). If z survives, the increase of divisibility is exactly
\[
 \Delta_\ell=\operatorname{length}\big((K+\mathbf Z_\ell z_0)^{sat}
                                  /(K+\mathbf Z_\ell z_0)\big)\ge0,
\]
where K is the saturated image of the primal global rational localization in the lattice modulo P. This follows by quotienting by the saturated K: the finite cyclic saturation of the image of z_0 has length equal to its quotient order. Thus CB68's m_z=b_loc+Delta_ell, and its exact optimized global integral scalar order is
\[
 b_{\rm loc}+\Delta_\ell+
       \operatorname{length}(\partial K_W/\partial K_P).
                                                               \tag{163.2}
\]
This keeps actual global transversality separate from finite lifting. It cannot supply a *negative* contribution to cancel the local mixed order or A159's marked conductor. More generally the full-rank restriction to a simultaneous functional image has nonnegative added index at (163.1); reducing the rank without retaining the other marked directions is not determinant compensation. AP92/AP97's two cup defects and CB57's separately charged off-place compensation remain present. E12's tagged trace and bounded fixed-degree primary comparison do not globalize the ordinary rank-30 secondary object to a common-bottom rank-15 one; no such identification is used. A genuine independent global determinant contribution of the opposite cost is still missing, as is the required global relaxed detector transversality in general. These are exact structural obstructions/necessary tests, not a proof of GP, and do not rule out a new genuinely relative construction with independent arithmetic metrics.

## Execution and publication record

- computations/check_unsmoothed_moment_A31.js: executed its actual BigInt ECMAScript selftest in the tool isolate. 186 independent prefix power-sum checks, 1170 direct finite residue-sum comparisons, 1170 exact smoothing-identity comparisons, 416 intrinsic-order comparisons with the old extra-precision method, 6 depth-24 consistency tests (including p=37,k=4 order 1; p=31,k=10 order 0; p=101,k=32 order 1). The shallow tests cover odd primes 3 through 37 in the stated list and positive even weights 2 through 26, up to precision 3 subject to the direct-sum size cap. All passed. These are scalar exact finite measure computations with the cohomological order interpretation of CB53/62 and RA75, not numerical Galois cohomology.
- computations/check_unit_transfer_A31.js: executed 15504 integer denominator-inequality checks, 272 rank-three triangular-lattice checks, and 7200 exact finite lattice exterior/reference formula checks; all passed. Three actual symbolic local c_u=0 examples as above use the proved lattice comparison and actual finite intrinsic bottom values. The checks do not certify Fontaine–Laffaille/period-ring theorems or substitute model matrices for general Galois computations. No general Sage/PARI splitting-field run, no new arbitrary dyadic orders, Lean verification or independent expert review.
- A160 proves the specific relative noncompleted freeness and saturated degree-one coefficient statement on the named source inputs; full absolute supported trace still open. A161 uses the named integral crystalline equivalence and previously established absolute Fontaine–Messing estimates; independent review requested of the comparison between unit and nonunit parameter cocycles. A162 does not bound the full weighted high-order residual uniformly. A163 gives an exact integral image test, not the independent global determinant.

## Next steps

1. C-016/A-016: compare the full relative filtered coefficient of A160 with absolute geometric cochains and the specified evaluation/transgression on the nonperfectoid root nerves; use AP99/GT30's chosen unscaled projected and scaled labeled full scalar systems to establish the actual supported ordinary–extraordinary non-strict trace, keeping both Frobenius endpoints and pre-good-field descent. Do not equate compatible scalar classes with a cochain trace.
2. Exploit the new actual lattice theorem for remaining critical/intermediate orders. In particular finish a=1,c_u=0 and a=2,c_u=0 with b=2d-1 by testing the actual primitive classes of (161.3); certify further exceptional dyadic depths and execute a general local splitting-field construction if available.
3. Use CB67's near-linear cutoff and A162's direct intrinsic higher-order tests to bound the remaining weighted tail (including all possible zeros), preserving the same-band abundance and distinct summed-budget obligations.
4. With E-014/D, construct an independently metrized global nonsplit determinant contribution with genuine compensation, retaining the full conductor, actual cyclotomic bottom, affine and moving-relation kernels, two cup defects and the exact optimized global lifting cost. Test CB63.6 and (163.1) on an actual global realization before asserting positivity. No AP4, GP or RAG-P1 promotion.
