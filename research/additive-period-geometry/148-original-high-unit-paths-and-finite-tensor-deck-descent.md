# AP224–226 — Original high-unit vertical classes, exact simultaneous root-path obstruction, and finite tensor deck descent

C50 / C-049, F0.5c-C, F0.7b-T restricted marked native comparison, G-Amp. Start Main CP094 5424fb5f2cf12c26c53321631d9df8d22c049423, C49 eb3d2310e1c04dd82e24ff97e72ccfad67030d28. Direct inputs AP125–126/164–166/171/177/197–199/203/214–223, T17 at 56a40e7d2a7cdd0fa1b05982a791f29061b3e2c0, CP093-P and [CP094-P](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5424fb5f2cf12c26c53321631d9df8d22c049423/research/intrinsic-comparison/finite-precision-spectrum-and-equivariance.md), E37 at 3c27f9d9a22d711433ffa152efd579efe1e1429a, T06 at 4f00ec085b2ba9b843d31b3e7d8278aee5a777bd. Credit AP223 for the finite form line, T17/CP093-P for the actual canonical finite precision/W path and its detector, E37/CP094-P for the absolute vanishing chamber.

We construct an actual finite vertical class on the ORIGINAL high Cartier row, with its ordinary integrated trace zero, and compute an exact obstruction to simultaneously trivializing it on the common inverse source and its original high W cover. This obstruction is independent of every rechoice of those two nullhomotopies, and independent for the two actual endpoint rows. We then realize AP223's primitive form tensor by actual Kummer tensors and prove a new obstruction to their high-root deck descent, including when attached to the canonical finite supported vertical path of T17. These are scoped marked constructions/obstructions, not an identification of the original two independently prescribed theta/pure source-ideal and Frobenius homotopies.

## AP224. Primitive original high-unit Kummer classes and their actual inverse-order trivializations

### Actual raw and inverse monic rows

At the marked value of the actual p=5 AT-1 channels take M=5^n, r^M=5, n>=3, root DVR O=Z_5[r]/(r^M-5), and the actual p-flat coefficient base B with the prescribed finite free splitting roots (on each channel T_M^M=u^2 with its own unit u). In particular use the two original distinct Frobenius endpoint rows of depths v=2 and v=5, with their actual own units u_v and moving signs eps_v. Do not equate their endpoint values. The formulas also work for one actual v=1 row when the inequality below holds. We work with the actual high index 2M-1 on each channel. Define

    a_v=eps_v u_v,
    C_hi,v=B[X_v]/(X_v^M-C_v), C_v=eps_v(5^v u_v)^(2M-1),
    U_hi,v=1-X_v.

Use the actual fixed geometric strict precision pair G>h>=5, G/h=k, L_2=M/G, L_1=M/h, Gv<=M on the selected rows. For g=G or h put L=M/g. AP199/214's actual inverse monic order for this row is

    C_(v,g)=B[Y_v,Z_v]/(Y_v^L-a_v, Z_v^g-r^(vg)Y_v),
    H_(v,g)=r^(v(2M-g)) u_v^2 Y_v^(-1) Z_v^(g-1),
    H_(v,g)^M=C_v, H_(v,g) Z_v=5^(2v)u_v^2.

The map C_hi,v->C_(v,g), X_v->H_(v,g), is the actual high-coordinate map, not the low raw variable. It is an injection: after inverting 5 it is an isomorphism by the displayed inverse relation and Y_v=Z_v^g/r^(vg); both rings are finite free over B, hence p-flat. It is compatible with the actual precision arrow Y_(v,G)->Y_(v,h)^k, Z_v fixed. All root actions, the original high equation and the high/inverse distinction are retained.

Let A be the tensor over B of the selected original raw row rings (one row or both distinct rows), C_g their corresponding tensor of inverse monic orders. The products here are actual common-base products of the two scalar endpoint test charts; we do not assert that this product is the full original marked Frobenius diagram. A->C_g is still injective and generically an isomorphism by the preceding argument. Keep the actual inverse W_v with W_v^M=1-Z_v, and write

    E_g=C_g[W_v for the selected rows]/(W_v^M-1+Z_v).

All are finite free monic extensions; completions are the indicated p-completions. All units and signs are actual. We will also use the two independent ORIGINAL high roots W_hi,v^M=U_hi,v on the raw side, and their genuine pullbacks to the common inverse source; they are not W_v.

Take a finite coefficient c=5^N with 1<=N<=n (so c|M). Write S_(w,c) for the actual finite syntomic coefficient complexes, and K_c(U) for the weight-one Kummer class. We use Bhatt–Lurie, [Absolute Prismatic Cohomology](https://arxiv.org/html/2201.06120v1), Theorem 7.5.6 (p-completed animated units comparison), Theorem 7.6.2 and Remark 8.4.16 (natural Hodge comparison and dlog). The primary HTML statements were checked in this round. On an ordinary p-complete ring S, the weight-one finite comparison gives H^0=mu_c(S) and the injection S^*/S^{*c} -> H^1(S_(1,c)(S)). Indeed derived finite reduction of the completed complex agrees with that of the uncompleted units complex shifted by [-1]. For the unit Kummer classes the space of nullhomotopies, when nonempty, has components the actual c-th roots of that unit, a torsor under mu_c(S). This follows from the same natural coefficient triangle of the units complex; one may use the two-term cone of multiplication by c on units in degrees 0,1. No assertion that all higher weights are generated by weight one is used.

### Exact primitive raw classes, independent at the two endpoints

On A there is an injective homomorphism

    (Z/c)^(number of selected rows) -> H^1(S_(1,c)(A)),
    e=(e_v) -> P(e)=K_c(product_v U_hi,v^e_v).                (224.1)

In particular both original high-unit classes have exact order c, and neither can be canceled by the other with nonzero coefficients mod c.

Proof: take representatives 0<=e_v<c. If the displayed product were a c-th power, reduce modulo 5. The raw ring then has the actual free monic presentation

    A/5=(B/5)[X_v]/(X_v^M).

Specialize all X except one to zero, which is an actual map of this ring. For e_v nonzero write e_v=5^a e', 5 not dividing e'. In characteristic five, the first nonconstant term of (1-X_v)^e_v is -e' X_v^(5^a), a unit coefficient on a nonzero basis monomial, with 5^a<c<=M. Every c-th power in that ring has all nonzero exponents divisible by c, even if B/5 is not reduced. Contradiction. Thus no nonzero vector is a c-th power in A. The weight-one comparison gives (224.1). This argument uses the full original high raw equation, not a normalized row or a generic splitting. It needs no new arithmetic assumptions on the units.

### Actual analytic roots on the inverse monic source

Suppose on each selected row

    x_v= v(2M-G)/M = 2v-v/L_2 > N+1/4.             (224.2)

Then U_hi,v has an actual integral c-th root on C_(v,G) and C_(v,h), with the canonical precision compatibility. Explicitly take

    R_(v,g,c) = sum_(j>=0) (-1)^j binom(1/c,j) H_(v,g)^j.       (224.3)

The actual H_(v,g) belongs to r^(v(2M-g)) C_(v,g), with the remaining factor a unit times the specified monic basis element Z_v^(g-1). The coefficient of H^j has v_5 equal to -Nj-v_5(j!) for j>=1 (the factors ci-1 are units). Since v_5(j!)<=j/4, the terms are integral and tend to zero r-adically by (224.2), which also holds for h<G. The formal binomial identity, after inverting 5 and by convergence, proves R^c=1-H. Equality is integral by p-flatness. This proves an actual principal-unit root on the monic order, not an analytic root only on the saturation. It is natural under the actual strict arrow since H maps to H and the convergent formula is the same. The same holds after the common monic inverse-root extensions. This is a sufficient chamber; we do not assert necessity at its boundary.

Actual examples:
- First strict pair M=125, G=25, h=5, L_2=5, L_1=25, k=5. At v=2, x_v=18/5; at v=5, x_v=9. Thus (224.2) holds even for c=M on both original endpoint rows and for their actual true coefficient c=L_1. The entire high W torsors split as actual mu_M torsors on the common inverse orders using (224.3) at c=M. This is not a split-point substitution for the original raw high W roots.
- In the E37/CP094-P chamber take n=10,N_2=8,N_1=9, G=25,h=5,k=5, v=5. At c=L_1=5^9 the inequality (224.2) holds, since x_v=10-5/5^8>9+1/4. Here N_2=2(n-N_2)+4. Thus there is an actual high-unit analytic root at the true coefficient on this row even in the reviewed absolute-vanishing chamber of the *different* low phase cup. We do not claim (224.2) for the depth-two row in this second example.

The genuine raw Kummer class (224.1) is therefore vertical: it is nonzero on the original raw row, zero on the actual C_g by (224.3), hence has zero generic restriction because A[1/5]->C_g[1/5] is an isomorphism. Its actual chosen trivialization on C_g gives a lift to H^1 of the restriction fiber S_(1,c)(A)->S_(1,c)(C_g), compatible with the specified precision arrows. Nonzero of this lift follows from its raw class. This is a genuine original-source finite vertical construction, not a primitive reverse of the ordinary trace.

On each individual original high divisor of P^1_B the scalar oriented regular-Cartier LOG residue realization AP125–126 (on its named flat-qsyn tests, as used in IR36/41) carries this nonzero raw degree-one weight-one class to degree three, twist two of the original logarithmic supported scalar object. This is at the original high equation, not a base-changed thin section. It uses the actual Thom shift on the stipulated scalar realization; we do not infer a new log comparison theorem on arbitrary animated rings or injectivity of forgetting log support. Its normalized ordinary integrated scalar trace is exactly zero:

    Tr_(C_hi,v/B) K_c(1-X_v)=K_c(1-C_v)=0.            (224.4)

The determinant norm is the actual monic product (AP165), and v_5(C_v)=v(2M-1)>N+1/4 gives an integral c-th root of 1-C_v on B. In particular this new class is a genuine vertical SECONDARY class, not the independent primary integrated inverse-factor class. We retain the latter separately with its actual weight and monic norm path AP177/197/199, IR40/41. We have not identified (224.1) or its supported scalar class with the original higher weighted comparison.

## AP225. Exact all-choice obstruction to the simultaneous two restriction paths

There is a stronger actual square test on these original raw classes. Set

    A^+=A[W_hi,v]/(W_hi,v^M-U_hi,v),
    E_g^+=E_g[W_hi,v]/(W_hi,v^M-(1-H_(v,g))).

Here and in the formulas the independent root is adjoined for each selected endpoint. These are the genuine high W roots of the original raw row, together with the separate inverse roots on the common inverse side. The square A -> E_g, A^+ -> E_g^+, with the vertical high-root maps, is the actual common monic base-change square (also derived, because the high-root extensions are finite free). All four rings are ordinary p-flat monic charts; no replacement by their generic point sets.

Inside E_g^+ the actual intersection of the images is

    A^+ intersect E_g = A .                           (225.1)

Indeed E_g^+ is free over E_g on the actual monic high W basis, indexed by exponent vectors 0<=j_v<M. The injection of A^+ is coefficientwise under A->E_g. Its image can belong to E_g only when every nonconstant high W basis coefficient is zero, giving exactly the image of A. This works WITH all independent inverse W roots on the common side; it does not require the inverse roots to descend to the original raw order.

For every e as in AP224 the raw class P(e) has the following two actual nullhomotopies, separately:
- On E_g, use the c-th root R(e)=product_v R_(v,g,c)^e_v of (224.3).
- On A^+, use W(e)=product_v W_hi,v^(e_v M/c), also a c-th root of the same high unit.

Their difference on E_g^+ is the actual torsion point

    delta(e) = W(e)/R(e) in mu_c(E_g^+).              (225.2)

This is the actual root-torsor quotient of the two chosen paths, not a rational division on a cohomology class. It is multiplicative in e; changing e by c changes delta by the identity, since delta(e)^c=1. It is compatible with the genuine precision arrows. Crucially this difference cannot be corrected by ANY rechoice of either of these two separate nullhomotopies:

    (Z/c)^(number of selected rows)
       -> mu_c(E_g^+) / (im mu_c(A^+) im mu_c(E_g)), e |-> delta(e)
    is injective.                                   (225.3)

Proof: if delta(e)=a b with a in the first image, b in the second, then W(e)/a=R(e)b belongs to both A^+ and E_g. By (225.1) it is a unit of A (its c-th power is a unit of A, so it is a unit there). It is a c-th root of the original high-unit product. AP224 implies e=0 mod c. This proves the claimed exact order, including for all multiples of the primitive classes. No hypothesis on generation by weight one is needed because this is precisely a weight-one path calculation.

Equivalently take the genuine homotopy pullback
    P_g^square = S_(1,c)(A^+) times^h_(S_(1,c)(E_g^+)) S_(1,c)(E_g).
The image of P(e) under S_(1,c)(A)->P_g^square is the Mayer–Vietoris boundary of delta(e) (up to the fixed cone sign). Indeed the weight-one Kummer triangle represents the two paths by the displayed roots; their difference is (225.2). The map from the cokernel of H^0 of the two arms to H^1 of the pullback is injective by the long exact sequence. Thus (225.3) computes an actual obstruction in this H^1, not merely a failure to match one particular path. The whole subgroup (224.1) meets the image of H^1 of the full two-restriction fiber only in zero. This supplies an exact finite two-mark obstruction on two actual independent high W torsors, including arbitrary separate changes of the two scalar Kummer nullhomotopies. At the first strict pair and c=25 its independent two-channel subgroup is (Z/25)^2. The required rational-prime scalar to kill both primitive obstructions is 5^N=c; that scalar also kills the raw classes. Its local log clearing cost is N log 5. This is not a nonzero arithmetic return or a real Hodge metric calculation.

The two maps tested here are the actual high-to-common inverse-order restriction and the original high W cover. They are necessary tests for an operation claiming those actual root trivializations with compatible paths. They are not a theorem identifying these two maps with the two original independent theta/pure source-ideal/Frobenius marks of the project. If an original higher supported operation has this scalar square as a required realization, the obstruction applies there; otherwise it must construct and justify a different realization. This is distinct from AP220's ordinary-residue trace multiplicity hypothesis and uses no such trace/base-change hypothesis. It also does not contradict the low-factor absolute saturation of E37: U_hi=1-X or 1-H here is not U=1-Z.

## AP226. Genuine finite high-form tensors fail high-root deck descent, even on the canonical vertical supported path

### Actual Kummer realization of AP223's primitive form line

On the ordinary E_g^+ above consider its genuine high-root deck algebra

    E_g^{++}=E_g^+ tensor_(E_g) E_g^+
           = E_g^+[Theta_v]/(Theta_v^M-1).
    p_1(W_hi,v)=W_hi,v,  p_2(W_hi,v)=W_hi,v Theta_v.

The inverse W roots are kept fixed. These are the actual independent nonreduced mu_M torsors, not split geometric points. The relative cotangent of E_g^+/E_g has the free monic presentation with high normalized conormals q_v and forms omega_v=dlog W_hi,v, differential q_v -> M omega_v. At c|M its finite derived reduction has zero differential. The surviving form of AP223 is w_hi,v=(1-H_(v,g)) omega_v, a unit multiple of omega_v, not an arbitrary scalar function. Its line has a genuine syntomic tensor realization: take the actual weight-one class K_c(W_hi,v), whose natural Hodge image is omega_v. Do not multiply a syntomic class by an arbitrary coherent unit; we use the unit multiple only to identify the form LINE.

For b>=1 and any ordered word of selected channels v_1,...,v_b use the external ordered tensor of these b actual Kummer classes, in the degree-b cohomology of the derived tensor over Z/c of b weight-one syntomic complexes on E_g^+. There is the natural map of this derived tensor to the tensor over E_g^+/c of the finite relative Hodge complexes, induced by the weight-one comparison and the tensor balancing map. These are genuine finite tensor operations, not the exterior/cup power of a one-form. In particular pure high-form tensor words are detected on the tensor of the relative free form lines. A nonzero Z/c-linear combination of ordered words has the corresponding nonzero pure form projection; a primitive word has exact scalar additive order c.

On the high deck double cover, project relative cotangent to that relative to the FIRST E_g^+ factor. Its normalized deck conormals have differential M dlog Theta_v, zero at c. Thus projection onto the pure deck form tensor is a genuine chain map after finite reduction. It sends p_1^*(omega_v) to zero, and p_2^*(omega_v) to dlog Theta_v. If using the w_hi normalization, the latter coefficient is the actual unit 1-H times dlog Theta_v. On ordered tensors the second projection sends distinct high words to distinct ordered deck words, with unit multipliers. Coefficients pull back by p_2, which is faithfully flat. Therefore any nonzero pure high-form tensor projection has a nonzero deck-difference projection. This also applies to an arbitrary tensor class with that projection: by transitivity the p_2-relative deck form projection factors through the relative high-root form projection just used, so other terms with zero pure high-form projection cannot cancel it. A primitive projected word has exact order c in the defect detector. These assertions compare the two ACTUAL ring maps; invariance of a grade in a relative-linear module presentation is not equality of the cotangent pullbacks including deck differentials.

It follows that the primitive AP223 form tensor line cannot be the restriction of a tensor class downstairs which glues along the high W torsor; already the two pullbacks disagree in cohomology. The exact rational-prime scalar necessary to remove a primitive pure form signal is c, which kills it. Different high endpoints cannot cancel each other's ordered deck words. The proof does not say that every finite native tensor operation has this nonzero projection, nor that an independent high W mark is required to descend in every proposed original higher realization.

There is also a concrete norm check on precisely these actual Kummer factors. The degree-M normalized monic trace of K_c(W_hi,v), independently on its own high W torsor over the common inverse order (or with other root factors retained), equals K_c(1-H_(v,g)), since M is odd and Norm(W_hi,v)=1-H_(v,g). This is AP165's ordinary normalized trace, not trace divided by M. In (224.2) it is zero by (224.3). Thus independent actual norming of these Kummer tensor sites kills their entire tensor signal in that chamber, even though the finite pure form line upstairs is primitive. This uses the genuine ordinary norm maps on these separate sites; it is not a theorem that every derived transfer of a joint tensor is their tensor product. The inverse-factor's independent actual norm and deck path, used in its primary trace, are different from these high W norms.

### Attach the high-form tensor to the actual canonical vertical supported path

The preceding test has a genuine path-sensitive version on the AP216/T17 vertical object, not just ordinary deck forms. Use any one of the actual low inverse rows v=1,2,5, with the strict pair G>h, k=G/h and the actual animated K_G->K_h. Use a single coefficient inclusion k|c|M, in particular c=L_1. Retain the actual inverse W path (W_v^M=1-Z) in the two-restriction total fiber. Adjoin the independent original high W_hi by the actual common monic base change of both vertices and of the inverse W square. On the high projective ambient of AP216 let Vtilde_(j,c), j=1,2,3,4, denote T17's genuine canonical supported two-path class at coefficient c, weight j+2, degree three. Its prescribed precision path and inverse-root path are the ones in AP216/T17, not the original two independent Frobenius/source maps. T17.3 proves its nonzero relative detector including the high W base change. We do not require the absolute cup itself to be nonzero.

At every vertex of this actual supported square take the ordered tensor (not cup) with b>=1 copies of the genuine weight-one class K_c(W_hi) on its base. This gives an actual finite tensor class Ttilde_(j,c,b) in degree 3+b of the total fiber of the corresponding diagram of derived tensor products over Z/c of the supported cochain factor with the b weight-one factors (keep the separate weights). To see coherence, the unit W_hi is a common unit pulled from the genuine monic C_G^hi and its restriction to C_h^hi; its Kummer class gives a natural shifted coefficient morphism on the whole square, with the same actual inverse-root restrictions. Tensor this morphism with the supported diagram and apply exact total fiber. Thus the original two specified paths and their compatibility are retained; we do not choose a new nullhomotopy after forgetting the path.

Make the genuine high-root deck double cover of this diagram over its pre-high-root diagram. It is at each vertex the independent monic extension by Theta^M=1, including on the animated vertices because the high-root cover is an actual finite flat monic extension. Both projections on Vtilde are the same pullback of its actual pre-high-root construction (the relative Chern class of the high linear section is independent of W_hi). The two projections on the added weight-one factors are K_c(W_hi) and K_c(W_hi Theta). We now detect the difference on this full two-path tensor object, not by an absolute cup nonvanishing inference.

For the necessary detector forget the inverse-W direction of the square, retaining the actual precision path in the first supported factor. At the actual diagonal over the high deck ring D^hi[Theta]/(Theta^M-1) the new deck cotangent complex is the independent monic relation/form pair (q_Theta,M dlog Theta); project it away in the first Hodge factor. This is compatible with the actual precision maps. In that factor use exactly T17.2–3's genuine relative Hodge chain projection, including its high W_hi contraction (H is divisible by Z^h), and the primitive projective-chart dx/x Cech coordinate after forgetting support. The additional deck extension is finite free, so the resulting detector is over D^hi[Theta]/(Theta^M-1,c), with the same value as T17.4:

    a_j=(c/Z^h) eta_j Z mod c,   eta_j a unit as in T17.       (226.1)

For each added tensor factor apply the natural weight-one Hodge projection on the same actual vertices, the derived diagonal pullback, and the relative-to-first-high-cover cotangent projection to the single free deck form line. These line projections are actual chain maps at c|M because M vanishes; their base change to the common diagonal is compatible with every precision arrow. The relative Hodge comparison and tensor balancing give the map of actual tensor diagrams to tensor products of these chain detectors over that common diagonal. The projected b line factors are constant free modules (with the degree-one shifts); their tensor commutes with the finite precision fiber and the first factor's chain projections. No splitting of the whole syntomic or animated complex is assumed, and the W-square and support are retained before this necessary forgetful detector.

The first pullback of the tensor class has zero pure deck-form factor in this detector, while the second has (dlog Theta)^{tensor b}. Hence the high deck difference on the genuine supported tensor comparison has image

    a_j (dlog Theta)^{tensor b}.                     (226.2)

It is nonzero with exact scalar additive order five in the detector: the coefficient has depth MN-(h-1)v, where c=5^N, strictly less than MN and within one rational-prime layer, and the deck extension preserves the monic free lattice. This is valid for all four sectors, all three low contacts, every b>=1 and every single inclusion k|c|M. At adjacent k=5 the difference itself has exact order five, since the originating canonical two-path class is killed by five and the external tensor product preserves this scalar annihilator. At general k only the projected order is asserted. In particular at the actual high precision sample of AP224 where CP094-P makes the absolute larger cup zero, (226.2) still detects the actual prescribed relative/W path. One must not replace the first factor by the absolute zero class in this test.

Thus the particular genuine finite tensor amplification of the canonical supported vertical class cannot descend through the actual high W torsor with its specified precision and inverse-root paths: its two pullbacks already differ in cohomology of the tensor path diagram. At adjacent precision every scalar clearing of this defect is divisible by 5 and kills the signal. This is a new path-specific obstruction to using AP223's primitive form line to obtain a marked return, rather than an application of the null exterior comparison. It does not show that arbitrary further corrections outside the projected component, or different tensor operations with zero pure high-form projection, cannot yield a different original marked comparison. The actual original endpoint/source-ideal/Frobenius maps are not identified by this construction. It also does not say that the unamplified Vtilde fails high-root descent; the extra high deck factor is the obstruction.

## Status, costs and next task

AP224 gives actual original raw vertical Kummer classes and their canonical compatible trivializations on the common inverse orders; on the stipulated original scalar log Thom realization these are nonzero supported classes with zero ordinary integrated trace. AP225 computes an exact independent all-choice path obstruction for those classes in the actual high-root and inverse-order restriction square. AP226 realizes the finite AP223 form line by actual Kummer tensors and detects its high deck defect on the supported canonical two-path class, including true L1 in the absolute-vanishing chamber. Neither the new raw classes nor the extra tensor line are equated with the independent primary inverse trace.

The finite scalar costs for killing the indicated primitive root/path obstruction and the adjacent supported tensor defect are exact (c and 5 respectively, on those signals). Their clearing annihilates the corresponding signals; no nonzero same-output return or independent true real/Hodge metric is obtained. Preserve AP199/207/214/219/221's actual monic, wrapped and high-conormal costs and all conductor Tor. AP220 remains scoped to its derived base-change/multiplicity trace compatibility. We have not proved that the original independent source-ideal/Frobenius maps force any of these particular restriction diagrams, nor constructed both original marked homotopies. E37/CP094-P's absolute vanishing and E's target corrections remain distinct. The next comparison needs an actual operation with different marked information, rather than identifying a primitive high deck form with the primary inverse norm path. Original-logistic AP196 scarcity was not improved; it remains separate from A residual.

Verification: node research/additive-period-geometry/check_c50.js. The corresponding exact function was executed in V8 and committed for standalone Node replay (not claimed Node execution). It checks actual analytic roots modulo 5^P, P=1,2,3, using exact rational binomial coefficients reduced in the genuine monic basis r^M=5, Z^g=r^(vg)Y, Y^L=eps u with u formal unit; actual strict-order root compatibility, raw char-five powers, independent high W basis coordinates and ordered deck words, and the finite relative detector depth. It includes the first strict pair and the high-precision chamber example. Exact counts and ranges in CP-C50. The all-choice Kummer obstruction and tensor path detector are proved by the actual unit and Hodge comparisons above, not numerical syntomic computation. Essential BL primary statements 7.5.6, 7.6.2, 8.4.16 and Variant 8.4.17 checked; earlier AP125/164/165 and T17/CP093-P/E37 used at reviewed scopes, not independently re-certified. Independent review and kernel verification pending. No qualifying major breakthrough.
