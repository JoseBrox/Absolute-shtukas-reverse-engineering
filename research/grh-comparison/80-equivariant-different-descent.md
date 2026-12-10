# CP-070 — Equivariant orientation and uniform different-controlled descent (FL23–24)

Base CP-069 bfe1ce221cf81bbbf6f6f9b85a89849e10cdf73b. Inputs AP118/AP125–126, AP132, AP138–139, FL12/17/20–21. Distinguish the actual equivariant comparison over the good model, evaluated B-linear complexes, and intrinsic coarse log-prismatic descent. The last is not established by this note.

## FL23. Exact projective different, and a smaller bound on the full good field

Use the normalized Legendre parameter lambda=2^d u, u a 2-adic unit, d=1,2,3. Write L_pr for the projective 3-division field and L for the full 3-division field, as in FL20. Their ramification indices are respectively (4,12,12) and (8,24,24). Let delta denote the different exponent with the valuation of a uniformizer normalized to one. Then
\[
 \delta(L_{\rm pr}/\mathbf Q_2)=
 \begin{cases}6&d=1,\\14&d=2,3,\end{cases}
 \qquad
 \delta(L/\mathbf Q_2)\le
 \begin{cases}21&d=1,\\53&d=2,3.\end{cases}
\]
In particular 4 belongs to the projective different and 8 belongs to the full different at all three depths. The latter is a uniform annihilator, not a claim of optimality for every full field.

Proof. Retain the monic quartic of FL20
\[
 f(X)=X^4-4(1+\lambda)X^3/3+2\lambda X^2-\lambda^2/3.
\]
Let X_i be its roots, and Y_i=X_i^2/2^d-1. From the shifted Newton polygon in FL18, v_2(Y_i)=(4-d)/4 when d=1,3; for d=2 the roots X_i/2-1 have valuation 1/4. Hence the four values
\[
 U_i=\begin{cases}2/Y_i&d=1,\\X_i/2-1&d=2,\\Y_i&d=3\end{cases}
\]
all have valuation 1/4. They are distinct: no two X_i can be negatives, since the nonzero cubic coefficient and zero linear coefficient would force a common opposite-root pair to be zero. Their monic polynomial is Eisenstein, since all its nonleading coefficients have positive integral valuation and the constant has valuation exactly one. Thus any one U_i generates a totally ramified quartic subfield of the projective splitting field and is its uniformizer. It generates the whole ring of integers over Z_2 by the usual uniformizer expansion in a totally ramified extension of complete DVRs.

The quartic discriminant is -256 lambda^4(1-lambda)^4/27 (direct expansion or the cubic resolvent of FL20). Its valuation is 8+4d. For a monic quartic with coefficients (a,b,c,e) below the leading coefficient, the product of the six pairwise sums of its roots is abc-c^2-a^2e (expand the three products of complementary pair sums in elementary symmetric polynomials). Here c=0, so that product has valuation 4+2d. Therefore
\[
 v_2\left(\prod_{i<i'}(Y_i-Y_{i'})^2\right)
 =8+4d+2(4+2d)-12d=16-4d .
\]
In depth one, changing Y_i to 2/Y_i adds 12-6 v_2(prod Y_i)=12-18 to this exponent. In depth two, changing X_i to X_i/2-1 subtracts 12. Thus the discriminant/different exponents of the quartic fields are 6,4,4. The projective splitting field over that quartic has ramification index 1 or 3 by FL20. It is tame there, even if it has an additional unramified degree. Transitivity of the different gives 6 or 3*4+2=14.

The full field is quadratic over the projective field, and totally ramified by FL20. For a totally ramified quadratic extension of a local field of absolute ramification e', the different exponent is at most 2e'+1: write the Eisenstein polynomial of a uniformizer as T^2+aT+b. The derivative terms 2T and a have valuations of different parity, so its valuation is at most 2e'+1. Transitivity gives the asserted 21,53. All bounds concern the actual two division fields, not every extension of the specified degree. The pure even coefficient can use the projective field only with the twist/cancellation restrictions of FL20; the full marked comparison uses the full field.

## FL24a. Equivariant orientation over the good model

The following upgrades the AP126 and FL12 constructions in the category of equivariant objects. Its hypothesis is the actual oriented functor package used there: proper base change, transverse regular Cartier Gysin and the projective-bundle equivalences are natural maps, the excision squares are cartesian, and the additive Chern class is the functorial orientation (including the homotopy c_1(L^m)=m c_1(L) and the canonical null for a trivialized line). The flat-test comparison of AP125–126 must likewise be a natural comparison of the joint endpoint diagram. These are the named geometric inputs; we do not independently establish a six-functor theorem for singular log syntomifications.

Let G=Gal(L/Q_2) act semilinearly on the good model, with the original rational point P and the multiplication division schemes S_a. On the stabilized charts the actual ideal equality I_D=I_T^24 holds as in AP88/FL21. The thin section is the zero section on the indicated component, with base R=B/(z_P), where (z_P) is the pulled-back zero ideal at P. These ideals and the thin identifications are G-stable. Since D_a is killed by that base ideal, p_a:D_a->T=Spec R is its structural map; i_a is the thin immersion. Hence the boundary correspondence p_h^*i_j^* is equivariant, including over S_n for h>=n+5 by FL12. On an empty component use the ordinary map.

Here is the weighted Cartier calculation inside the equivariant stable category, rather than a lift of a homotopy selected after forgetting the action. The action on the auxiliary projective parameter is trivial. For an invariant pair T,D with I_D=I_T^m, form the two compact blowups W_T,W_D with strict transforms V_T,V_D and exceptional normal lines E_T,E_D, as in AP126. The canonical morphism Q of FL21 covers s->s^m. Over the thin center the induced normal lines satisfy N_D|_T=N_T^{tensor m}; this is induced by the equality of ideals, so uses their actual equivariant line structures. On the projective normal line the power map pulls back the line of the zero section, with its infinity trivialization, to the mth power of the corresponding source line. This follows in local homogeneous coordinates, or from the same ideal power equality. No trivialization of the normal line equivariantly is assumed.

Restrict the two Gysin constructions of AP126 to the fibre
J_1=fib(K(W_T)->K(V_T)). Both factor through it by the natural disjointness nullhomotopies, since the supported centers miss V_T. Their images in J_2=fib(K(E_T)->K(E_T intersect V_T)) agree: transverse base change identifies them with cup by the oriented relative zero-section class, and the power identity for its line gives the multiplier m. The restriction to infinity splits by structural pullback, so the equality holds in the fibre, not just in the ambient projective-line cohomology. Every step is in the equivariant category: cartesian squares and projective-bundle equivalences there are tested after forgetting equivariance, because the forgetful functor is conservative and preserves limits; natural maps and their homotopies lift along the action diagrams. The same proof allows nontrivial normal characters. Blowup excision identifies fib(J_1->J_2) with the hyperplane summand J_0 on the trivial auxiliary P^1. The difference of the two supported maps factors through J_0 in this category. The restriction J_0->K(X) at parameter 1 is null in the equivariant category, by the equivariant trivialization of O(1) at the fixed point 1. Restricting the two maps at 1 now proves
\[
 g_D=m\,g_T i^*
\]
as an equality of homotopy classes **in the equivariant category**. This argument does not use faithfulness of the forgetful functor on homotopy classes, which would be false in general. It also works in the full joint test-diagram category on AP126's natural comparison inputs, with the original oriented twists retained.

The ordinary thin pointed square of AP118 has a discrete mapping space on the universal section (weight-zero mapping group Z_2); the point-normalized arrows are natural under the action, and agree there with a unique homotopy. The fixed section and the unique homotopy give the equivariant thin square. After its actual pullback to the division schemes and proper pushforward to S_n, combine it with the multiplicity identities just proved and i_h^*p_h^*=1. Taking cofibers gives an integral equivariant good-field transfer with the same boundary, ordinary pointed generic arrow, and both endpoint maps. This uses no averaging and no division by m. Adjacent arrows over S_(h-5) can be chosen in the equivariant category and then composed. Push and reduce those same arrows to all earlier bases and precisions; the FL17 cofinal diagonal argument is now an equivariant coherent cochain limit. On the underlying good-field diagrams the prescribed moving marked classes and theta normalization are those of FL12, by the continuous weight-one generic injectivity and the projection formula. This proves an equivariant cochain comparison on the named orientation/flat-test hypotheses. Equality of specified equivariant lifts of the marked cohomology classes themselves, if required beyond the underlying class identities, still needs the equivariant version of that injectivity or an explicit equivariant class homotopy. In particular invariants of underlying H^1 are not asserted to equal equivariant H^1.

This settles the **formal equivariant orientation step on those inputs**, not the descent to the original coarse wild log model. The exact ramified tensor nerve of FL21 cannot be replaced by its normalization, and the singular original model is not obtained by merely taking invariants of the good scheme. The B-linear approximation below is a different, evaluated statement.

## FL24b. A natural different inverse on the entire evaluated tower

Let A,B be complete DVRs as in FL21, with finite Galois fraction fields and group G, different D in B. For a complex M of semilinear B-modules let N(M)=M_(hG) be derived coinvariants over A[G], using its skew group module structure. FL21 constructs the norm comparison
\[
 \beta_M:B\otimes_A^{\mathbf L}N(M)\longrightarrow M .
\]
For every d_0 in D, there is a **natural** B-linear map alpha_M in the reverse direction such that beta alpha=d_0 and alpha beta=d_0. Moreover multiplication by d_0 on the comparison cone has a natural chain nullhomotopy. In particular, if d_0 is a base scalar in A intersect D, this annihilator is retained under homotopy limits of the entire coherent evaluated diagram; the square-of-the-different allowance used in FL21 is unnecessary here.

Proof. Choose an A-basis b_i of B and its trace-dual basis b_i^vee in D^{-1}. On an actual semilinear module put
\[
 \alpha(x)=\sum_i b_i\otimes[d_0 b_i^\vee x],\qquad
 \beta(b\otimes[x])=\sum_{g\in G} b\,g(x).
\]
The first formula is integral. Over the fraction fields the separability element sum b_i tensor b_i^vee corresponds to (1,0,...,0) under the Galois tensor decomposition. Therefore after multiplication by d_0 its two scalar actions agree already in B tensor_A B, which is torsion-free; this proves B-linearity of alpha. Beta is well-defined on coinvariants. Using sum b_i g(b_i^vee)=delta_(g,1) gives beta alpha=d_0. For the other composite move g from g(x) to the other factor in coinvariants:
\[
 \alpha\beta(b\otimes[x])
 =\sum_i b_i\otimes[\operatorname{Tr}_{B/A}(d_0 b_i^\vee b)x]
 =d_0 b\otimes[x].
\]
The last equality is the trace-dual basis identity. The formulas commute with every B-linear equivariant morphism and do not depend on basis.

Apply them degreewise to a functorial semifree resolution P over B#G; a free skew group module is free on restriction to A[G], so its coinvariant complex computes the derived functor. B is finite free over A. The two identities are strict chain identities, with the cone of beta naturally homotopic to zero after multiplication by d_0: in the convention cone(beta)=P direct sum (B tensor P_G)[1], the homotopy sends (x,y) to (0,alpha(x)). Its differential sum is exactly multiplication by d_0. This natural nullhomotopy is available on strict diagram resolutions, hence defines a nullhomotopy in the diagram category before taking the limit. Taking homotopy limits preserves it. Tensor by finite free B commutes with limits, so the limit comparison is still B tensor lim N(M_i)->lim M_i, with cone killed by d_0, not just by d_0^2. The same argument applies to derived completions. No assumption of perfection of an infinite tower is used. It applies to evaluated endpoint objects and maps when these form a genuine B-linear equivariant diagram (twist the domain before treating a semilinear arrow as linear); it is not an assertion that the raw prismatic coefficient rings admit a B-linear Frobenius.

For finite free M the actual invariant lattice M^G maps to M with B-span containing D M; this follows from the same trace-dual calculation. The generic comparison is an isomorphism by ordinary Galois descent. Thus the determinant index of this inclusion is at most rank_B(M)*delta in B-length. Normalize by e for base log costs. In the actual full fields FL23 gives the uniform bound 8 on comparison cones and at most 21/8 or 53/24 per rank in normalized different exponents. Projective bounds are 6/4 or 14/12 per rank. These are lattice budgets, not independent lower bounds on the real determinant of the carried object.

For already equivariant B-linear marked maps B->M[i], the marked unit in the coarse derived complex can be carried using a trace element rather than the group order. With pi_A a uniformizer of A, the trace ideal is pi_A^{floor(delta/e)}A: by the trace-dual definition, Tr(B) subset pi_A^m A exactly when pi_A^{-m} belongs to D^{-1}, i.e. em<=delta. Choose b with trace a generator, and use the morphism A->N(B) defined by its class in degree zero (the canonical coinvariant map from the underlying module). Under beta_B this sends the unit to Tr(b); composing with N of a marked map gives the corresponding normalization. Thus an allowance 4 works on these evaluated marked maps for the full fields, 2 for the projective fields. This is a linear simultaneous marking construction, not a multiplicative algebra map or an unscaled lift of arbitrary invariant cohomology classes. Any cup map with a B-linear equivariant source diagram is retained by naturality with its actual input objects and twists; multiplication on derived coinvariants is not inferred.

**Remaining intrinsic descent test.** On the actual original pre-good-field log model one must construct a comparison with the ramified qsyn Čech nerve and identify the original supported coefficient (including the theta source and pure ideal) with the descent or controlled enlargement. Neither a G-action over B nor beta/alpha on evaluated modules supplies that identification. For finite free evaluated stages the FL21 exact interpolation criterion remains a valid effective test; for a genuine higher gauge one must also test its native maps and actual comparison to the original model, not just underlying modules. The different bound eliminates a cumulative-error shortcut, but does not pass the intrinsic coarse descent or AP4 gate.

**Verification scope.** The independent CP070 checker tests exact discriminants and Eisenstein coefficients in 195 rational cusp examples (including odd denominators), and the algebraic formula is proved above. No independent execution of a prismatic stack or full equivariant six-functor package is asserted. Retain the source hypotheses of AP118/AP125–126 and FL12/17/20–21.
