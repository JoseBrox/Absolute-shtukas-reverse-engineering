# RA16–21: marked relative moments, actual local coupling, and the remaining global obstruction

**Status:** independent exploratory RAG results at weight four; E-003/E-002. The arithmetic coupling, first-coordinate theorem, finite-level congruences, direct-sum lift theorem, and parameter-cost obstruction below are local or restricted algebraic results, not a global CB16 detector. The absolute syntomic unit construction does not give the logarithmic coefficient transfer. No RAG-P1, AP4 or global lower-bound claim.

**Inputs.** CP-E01/02 (RA1–15); main CP-049, CB24–26, GT24–25 at 1b5b6b13130336d1bacc341bc46f9579e1f0c656; C12 at 5b49ab2d91f912d92a6512fd0444ca80db8c729b, especially AP34, AP42a, AP35 and AP48–52; A20 at b2c3a6e856cdeb23d2423b81d603fa2dd5f963a7 and A21 at d20ed3cdc2da95601d45c2aae679b03e20d3aeab (A106–111, received during the session). AP47 is still open; the proofs of RA16–19 do not use the unverified higher vertical period-ring identification. A21's unit-summand transfer and exact intermediate-depth results are credited as specialist inputs, not discoveries of this note.

## RA16. A symmetric weight-four secondary moment construction

Let K = Q_p. Work first on the actual width-two Tate chart, with t=t_0, d=v_p(t)>0, t_1=tu, u a unit, q_i=t_i². At odd split multiplicative places this includes the two actual Legendre parameters of RA11 after applying the Tate-coordinate functions. We do not assume that a transported parameter has a rational global specialization. The following construction works on the restricted Tate chart also at 2; integral assertions involving the principal exponential at 2 use the explicit deeper-unit hypotheses below.

Use the actual rank-three common-bottom Kummer module H of RA10, with bottom a and top lifts e_0,e_1, and write e_r=e_1-e_0. Here and below a symbol for a bottom generator denotes a cyclotomic basis, not a rational integer. Put T=Sym⁴ H(1). For m=-2,-1,0,1,2,3 define

\[
t_m=t u^m,\quad q_m=q_0^{1-m}q_1^m,\quad
\iota_m:H_{q_m}\hookrightarrow H,\quad
\bar e_m=(1-m)\bar e_0+m\bar e_1.
\]

The injections have the common bottom, use the product of the compatible root towers, and are saturated since gcd(1-m,m)=1. They are genuine Kummer maps, not maps between distinct elliptic pure systems globally. The six interpolation nodes are a choice of centered multiplicative interpolation at this fixed weight. They are not the six permutations of the Legendre labels.

At a fixed labelled cusp let W_m be the actual normalized alternating Eisenstein class of AP35/AP42, i.e. xi_m - rho_m(xi_m) eta_m with rho_m(eta_m)=1, and the consistent label orientation for every m. Its residue part has canceled by this operation. Use AP42a before any higher filtered specialization. Its image in H¹(K,T[1/p]) is denoted by the same W_m. At the selected cusp W_m has only the positive-order moment sum; at either unselected cusp it is C_0 plus that sum, where C_0 is the actual bottom cyclotomic class with the AP42 coefficient and orientation, independent of m. Keep that coefficient, including at the dyadic cusp of CB24/AP48, without artificially making it primitive.

Define

\[
c_m=(-1)^{3-m}{5\choose m+2},\qquad S=\sum_{m=-2}^{3}c_m W_m .
\]

This is an actual secondary arithmetic class in a common coefficient system: it is a linear combination of the six genuine Tate moment classes, not an arbitrary scalar multiple of RA13. Its bottom constant contribution cancels exactly, since sum c_m=0. When the two endpoints are exchanged, m goes to 1-m, the coefficients change sign, and S goes to -S under the canonical exchange of H. The construction is functorial in the labelled Kummer data.

**Full diagonal vanishing.** On the actual diagonal u=1, use the split third root tower (roots of 1 equal to 1), so H=H_{q_0} ⊕ Z_p e_r. All six W_m come from the same Tate curve. The coefficient maps on Sym⁴ are polynomials in m of degree at most four, since the maps on the top lift are e_0 + m e_r and the bottom is unchanged. The fifth finite difference of every such polynomial is zero, including on cochains. Hence S=0 as a full cohomology class. This is stronger than vanishing of one coordinate. It concerns the marked diagonal, not an arbitrary nontrivial choice of a tower over the unit 1.

Retain the ordered endpoint pair, including its original labels, maps and classes; use the corrected pair

\[
(L_0,L_1)=(W_0+S,W_1-S).
\]

It restricts to the original pair on the diagonal, exchanges under swapping endpoints, and has unchanged sum W_0+W_1. It retains the common boundary contribution instead of throwing it away by taking the endpoint difference. In Q=T/(V_0+V_1), with V_i=Sym⁴ H_{q_i}(1), its images are ± the image of S. This construction is a marked local coupling, not yet a rational arithmetic comparison out of CB16 on every chart simultaneously.

## RA17. Exact first-coordinate collision theorem

Assume p≥7, u∈1+p Z_p, u≠1; put alpha=v_p(u-1)≥1. No AP38 higher specialization is used. Under the genuine top Kummer logarithm of AP35, write w(T) for the normalized scalar logarithm of W at the cusp. It is

\[
w(T)=u_4 F_4(T)\quad\text{(selected)},\qquad
w(T)=\tfrac{u_4}{2}[-\epsilon F_4(T)-48H_4(T^2)+24H_4(T^4)]
\quad\text{(unselected)}
\]

with the corresponding overall orientation, epsilon=±1,
F_4(T)=sum over odd n of sigma_5(n)T^n/n, and H_4(T)=sum over all positive n of sigma_5(n)T^n/n. Let lambda denote its nonzero linear coefficient. Then w(T)/lambda=T+sum_{n≥2} A_n T^n/n, with A_n integral (the coefficients at even n have the factors coming from substituting T² and T⁴). All projected Kummer classes here have valuation zero; the logarithm is the usual p-adic logarithm of their unit part, not an assertion about arbitrary higher coefficients.

On the top quotient of T, in the monomial basis e_0^(4-j)e_r^j, the jth logarithm of S is

\[
{4\choose j}\sum_m c_m m^j w(tu^m).
\]

Indeed the images of the top generator at node m are e_0+m e_r. Define Laurent polynomials P_j(z)=binom(4,j)(z d/dz)^j[z^{-2}(z-1)^5]. Then the jth expression is lambda sum_{n≥1} A_n t^n P_j(u^n)/n, with A_1=1. In Z[z,z^{-1}], P_j is divisible by (z-1)^(5-j); in particular P_4(z)=120(z-1) mod (z-1)². For n≥1, v_p(u^n-1)=alpha+v_p(n). Thus each normalized n≥2 term has valuation at least nd+alpha; convergence and the asserted truncation follow also for n divisible by p. For n=1 the j<4 terms have valuation at least d+2alpha, and the j=4 term has exact valuation d+alpha, since p≥7. In the top quotient, with the displayed Tate twist understood,

\[
\log \pi_{\rm top} S
\equiv 120\lambda t(u-1)e_r^4
\pmod {p^{d+\alpha+v_p(\lambda)+1}} .
\tag{RA17.1}
\]

In Q the top mixed coefficients of e_r^4=(e_1-e_0)^4 are (-4,6,-4), primitive at these primes. Hence the image of S is nonzero in H¹(K,Q[1/p]). It has a true collision factor, in its leading **arithmetic projection**, which comes from the actual Eisenstein moments. Its leading direction is the same as the top projection 5 kappa(u²) e_r⁴ of RA13 (after quotienting out the pure endpoint monomials). More precisely in the displayed congruence the leading scalar is that of 12 lambda t times this latter projection: log(u²)=2 log u and log u≡u-1 mod p^(alpha+1). There is no equality claimed for the full classes. The fifth difference forces this factor without multiplying the entire old relative class by an imposed t.

Use Lambda_U for the image of integral H¹(K,U) in rational H¹ for any lattice U; write depth for its p-adic divisibility order. The top projection into unit Kummer classes has lattice logarithm p Z_p. Therefore the depth of the nonzero image of S in Lambda_Q is at most d+alpha+v_p(lambda)-1. This is an upper bound on depth, **not** a proof of divisibility by t in the full cohomology lattice.

**Marked-pair norm test.** At the selected cusp the first-coordinate leading terms of W_0,W_1 are unchanged by the higher-order correction S, in their own top directions. In particular the images of the carried CB16 CRT generator p^(1-d)e_4 in either L_i have first unit-log depth v_p(lambda), which bounds their inverse loss into the independently defined ordinary Lambda_T norm by max(0,v_p(lambda)) log p, before the actual CB16 local sandwich. At a large prime with all AP42 rational coefficients integral and lambda a unit, d=1 gives integral and primitive corrected endpoints, hence exact unit norm for the unscaled CRT generator. This does not control forward loss at larger d. In fact A21/A108 gives a sharper necessary warning: at a weight-unit prime p≥7 and 2≤d≤5, W_0 is primitive in its ordinary local lattice. Its inclusion into Lambda_T is saturated at these primes (RA12). If alpha≥3, the n=1 congruence in RA18 implies S lies in p Lambda_T (all AP42 coefficients assumed integral). Then L_0 is still primitive and the carried generator has **exact** forward loss (d-1) log p in that lattice. This uses A108 as a pinned input. It prevents reading (RA17.1) as full norm control. At d>5 neither this observation nor the log computation gives the required all-place estimate. CB25's anisotropic test is also still binding where its hypotheses and the conditional AP38 evaluation apply.

## RA18. Full integral congruences and failure of the isolated secondary detector

The following congruences concern actual finite arithmetic classes, not period series. Let M=p^n, n≥1, and let B≥0 clear the fixed rational coefficients in AP42a at p (including the relevant residue contraction). The letter B in this paragraph denotes an integer clearing exponent. Suppose u lies in the principal exponential domain and alpha-n≥a_p, with a_p=1 for odd p and 2 for p=2. There is a principal Mth root beta∈K of u, with v_p(beta-1)=alpha-n. Choose the root tower at this level of the relative unit u² to be beta². At a root-scheme node Z^M=epsilon t^l in AP34/AP42, the corresponding node over t_m is Z beta^(ml). These are actual isomorphic finite K-schemes. Their maps into H/M carry the weighted torsion lift into a vector affine-linear in m; explicitly the change of top lift is 2lm e_r with the relative lift represented by beta². Its fourth symmetric power is polynomial of degree ≤4. Negative m pose no problem, since beta is a unit.

If

\[
d/M+\alpha-n>n+1/(p-1),
\tag{RA18.1}
\]

the ratio (1-Z beta^(ml))/(1-Z) is an Mth power in the field of the root. Indeed its difference from 1 has normalized valuation at least ld/M+alpha-n, as the denominator is a unit; the logarithm divided by M and then exponentiated is in the convergent range. Thus the Kummer class at that level is independent of m after the indicated identification. Finite trace and the weighted polynomial identity give a zero fifth difference modulo M. This applies to every l and either sign; the AP34 finite-tail estimate justifies the infinite sum at each level. The common constant cancels without a congruence hypothesis. Exactness for multiplication by M in integral cohomology gives

\[
 S\in p^{n-B}\Lambda_T,\qquad \bar S\in p^{n-B}\Lambda_Q.
\tag{RA18.2}
\]

At u=1 the marked diagonal argument already gives S=0. Separately, regardless of alpha, the elementary AP34 tail bound d>p^n(n+1/(p-1)) makes each positive-order endpoint moment divisible by p^(n-B) and hence also their fifth difference. At large odd primes A21/A107 gives the stronger sufficient d>(p^n+4p)/(p-1) under its unit coefficient hypotheses. That improvement can be applied to all six nodes before summing. We do not conflate either estimate with an order-d bound on full integral divisibility.

**Preservation of both unselected constants.** At a nonselected cusp, under either sufficient deep-contact estimate, L_i-C_0 belongs to p^(n-B)Lambda_T. If n-B exceeds the depth of C_0 in Lambda_T, then L_i has exactly the depth of C_0; this is the nonarchimedean lattice inequality with strict inequality on the error. To bound the change of the bottom lattice when passing to T, the quotient by the saturated bottom has weights 1,2,3,4 of multiplicities 5,4,3,2. Its rational H⁰ is zero. Choose a Galois element with cyclotomic character a primitive generator modulo p² for odd p, or 5 at 2. On this quotient its action minus one is triangular by graded weight; adjugate bounds invariants in the rational/integral quotient by p^b, with b=36,6,2 at p=2,3,5 respectively, and b=0 at p≥7. The coefficient exact sequence then bounds the saturation enlargement of integral H¹ of the bottom by the same factor (take the kernel in H¹ of the quotient, whose torsion is the indicated invariants). Consequently its intrinsic depth differs by at most b. At 2, the actual CB24/AP48 primitive dyadic bottom constant, including its nonzero rational normalization at k=4 and the AP42 psi coefficient, gives an effective fixed threshold in this statement. This is for actual Tate data, not an assertion that the potentially-good dyadic model is Tate. It gives simultaneous retention on both labelled unselected cusp charts when the respective hypotheses hold. The marked construction does not make the borderline cancellation of A108 disappear.

The factor p at the unselected CB16 CRT generator remains: without dividing the detector by p, even a primitive endpoint gives an extra inverse factor p there. A local normalization by p on all cusps changes the selected forward cost too. No prime-dependent scalar has been suppressed as a rational common comparison.

**Failure of S alone.** Fix p=13 and s∈p Z_p with v_p(s)=1 in the actual RAG map f_s. Consider primitive positive triples

\[
 a=p^{d-1}+1,\quad b=p^d,\quad c=(p+1)p^{d-1}+1,\quad d\longrightarrow\infty .
\]

They are balanced (a/c→1/(p+1)), with a<b; the p-contact is at the unselected b-cusp and v_p(b)=d. They satisfy the three-active-channel condition for sufficiently large d. In the reflected small parameter y=b/c, RA11 gives y'=X_s(y), rho=y'/y=exp(s log y)/Y, Y=f_s(y)+f_s(1-y). Now v_p(log y)=d-1, and Y-1 has valuation at least d+1: f_s(y)-y has valuation at least 2d, f_s(1-y)-(1-y) has valuation at least d+1. Hence v_p(log rho)=d. In the actual width-two Tate chart t(y)=y B_0(y)/16 with B_0∈1+y Z_p[[y]], the correction B_0(rho y)/B_0(y) differs from 1 by valuation at least 2d. It follows that alpha=v_p(t(y')/t(y)-1)=d. In particular the nonzero S of RA17 exists on this actual family.

Choose n=floor((d-2)/2) in (RA18.1); for large d all the hypotheses hold. Then \bar S has depth at least n-B. At this unselected prime the actual CB16 sandwich gives the integral generator exponent at least 1-2 v_p(G_*), with log G_*=O(log h) at fixed weight, and h=log c=d log p+O(1). The inverse norm of the line map sending e_4 to \bar S in its independently defined quotient lattice is therefore at least

\[
\log^+\|\Phi_p^{-1}\|\ \ge\ h/2-O(\log h).
\]

The conclusion holds with any fixed nonzero rational weight scalar and also with an extra fixed p-normalization at this prime. Thus the direct detector by S alone fails a two-sided sublinear local comparison, independently of the already excluded direct mixed augmentation map RA15. This statement does not rule out a one-sided comparison in the needed direction after accounting for all other losses, or a more sophisticated marked coupling. Retaining the two endpoint constants is essential.

## RA19. Lift in cohomology to a direct-sum coefficient system; no pure lift

There is a way to avoid *at the level of local classes* the need to identify the two stable Tate lines globally. Put Htilde=H_{q_0}⊕H_{q_1}, with separate bottoms a_0,a_1, and Ttilde=Sym⁴ Htilde(1). The natural map Ttilde→T is the quotient imposing a_0=a_1. It is saturated and its kernel K_0 is the product of the difference bottom line with Sym³ Htilde(1); as a Galois module K_0≅Sym³ Htilde(2). This follows by the polynomial symmetric algebra over Z_p with primitive relation a_0-a_1. Its rank is 20 (35-15). Its Tate weights 2,3,4,5 have multiplicities 4,6,6,4. In K_0^*(1) the negative weights are -1,-2,-3,-4; no rational invariants, hence H²(K,K_0[1/p])=0 by local Tate duality.

The integral H² is killed by p^b: duality identifies its dual with the invariants of K_0^*(1)⊗Q_p/Z_p, and the same triangular adjugate argument now has multiplicities 4,6,6,4. The resulting exponent is b=54,10,4 at p=2,3,5 respectively, and zero at p≥7. In the long exact cohomology sequence this proves

\[
 H^1(K,Ttilde[1/p])\twoheadrightarrow H^1(K,T[1/p]),\qquad
 p^b\Lambda_T\subset {\rm im}(\Lambda_{Ttilde})\subset \Lambda_T .
\tag{RA19.1}
\]

Thus the corrected pair and its mixed difference admit actual rational local lifts, with quotient-lattice norm overhead bounded by b log p. This particular saturation comparison is supported at 2,3,5 only, with total 54 log 2+10 log 3+4 log 5. The quotient norm uses the independently specified image lattice, not a rescaling by CB16. There is no canonical lift; no global rational classes or global quotient have been constructed. In particular this overhead is not the all-place norm of a CB16 map.

For two actual elliptic families E_0,E_1 over a two-parameter base, Sym⁴(T_p E_0⊕T_p E_1)(1) exists globally without a shared stable line. RA19 supplies a local target candidate for their Tate fibers and does not contradict RA14. However the pure maps of the interpolated coefficient systems for m not in {0,1} cannot simply be lifted. Here is a precise obstruction: suppose kappa(q_0) and kappa(q_1) are independent in H¹(K,Q_p(1)) (e.g. the same nonzero valuation and distinct unit-log values, as when u≠1 in the principal exponential domain). A pure equivariant lift of V_m→T[1/p] through Ttilde[1/p] must preserve the filtration by bottom degree; the graded Tate characters are distinct and there is no map from higher weight to a strictly lower weight quotient. In the top grade the lift is forced to send e_m⁴ to L⁴, L=(1-m)e_0+me_1, since the quotient is identical on that grade. Let R denote the image of a_m e_m³ in the next grade. Comparing the extension classes of the top two grades gives

\[
4\kappa(q_m)R
=4L^3[(1-m)\kappa(q_0)a_0+m\kappa(q_1)a_1].
\]

This is an equality of classes in the first extension group with vector coefficients, independent of the choice of lifts (coboundaries do not change it). Since kappa(q_m)=(1-m)kappa(q_0)+m kappa(q_1), independence forces R=L³a_0=L³a_1, impossible in the independent-bottom next grade. Thus the lift in (RA19.1) is genuinely cohomological; it cannot be obtained by a pure coefficient lift of all the interpolation legs. A global secondary construction would need a canonical descent or a derived transfer of the *classes*, not a simultaneous rank-preserving comparison of the pure systems.

## RA20. Actual finite-level gauge input on A104 and the logarithmic transfer gap

This section identifies a coefficient-bearing realization with explicit site and finite-level scope. It is not a resolution of AP47 or a comparison of the original higher logarithmic filtration.

**Sources checked for applicability.** Madapusi–Mondal, [Perfect F-gauges and finite flat group schemes](https://arxiv.org/abs/2509.01573) (1 September 2025), Thm 4.3.1, Props 4.3.2, 4.3.7 and 8.1.1: truncated Barsotti–Tate groups and vector-bundle F-gauges over syntomification modulo p^n, the base-change/étale realization, and the comparison of fppf cohomology with sections of the corresponding gauge. The classical p-complete ring hypotheses apply to the following finite-flat algebra, not just its normalization. For weight-one integral Kummer cohomology use Bhatt–Lurie, [Absolute prismatic cohomology](https://arxiv.org/abs/2201.06120), Thms 7.5.6 and 8.3.1 as in RA11. These are source inputs, not newly proved equivalences.

Take the actual A104 scheme over B=O_L, L=Q_2(E[3]), e≤24, or an analogous good elliptic model at odd p. For M=p^n, a marked section P of order 2, let A_n be the coordinate algebra of [M]^{-1}P and Q_n the tautological point. The division map is finite flat lci (pullback of a section of the smooth elliptic scheme along the flat isogeny); A_n is finite free, p-complete and quasisyntomic over B, which is a complete DVR. Non-normal or nonreduced special fibers are allowed. The actual E[M] is a truncated Barsotti–Tate group over B, and its gauge pulls back to A_n. The tautological [4]Q_n∈E[M](A_n) is an actual gauge section by the fppf comparison. Taking its fourth ordinary symmetric tensor and twisting by the gauge of mu_M yields the coefficient operation on the ordinary symmetric-power gauge over the derived mod-M syntomification; it is not an assertion that the symmetric power is itself a truncated BT group. All tensors are taken over that mod-M coefficient ring, not an extra derived tensor over Z_p of two mod-M modules.

On the clopen summands on which the actual theta function is a unit, its mu_M Kummer class exists in ordinary integral syntomic H¹. Multiplying by the fourth tensor of the indicated section gives the actual finite-level weighted gauge class there. Under the generic étale realization this is exactly kappa_M(Theta_n)·([4]Q_n)^4 before trace, by naturality of the section, the unit torsor and the tensor operations. This is the ordinary symmetric-power normalization of AP34; no hidden fourth factorial. At good odd p (choose theta smoothing prime to p and 2) P reduces to a nonzero 2-torsion section, and a division point cannot specialize to a zero or a pole of the smoothing theta function: the former would force P to be zero, and the latter lies in prime-to-2 smoothing torsion for smoothing 5 (choose another permitted prime-to-p odd smoothing if needed). Thus on this good odd locus the entire division algebra has a unit theta. At good 2 only the indicated unit summands, or the actual unit factor of the theta function, admit this ordinary argument.

**Transfer scope and coordination with A21.** For odd p, Singhal, [Coleman isomorphisms in syntomic cohomology and THH](https://arxiv.org/abs/2609.05252) (4 September 2026), §3.2, Thm E and §§3.5, 3.18, develops syntomic transfers for finite locally free regular maps of the indicated quasisyntomic formal schemes and perfect gauge coefficients, with projection formula and generic compatibility. Its odd-prime scope and homotopy/coherence qualifications must be respected. The division map has the needed finite-flat lci hypotheses on the good unit locus. This is a coefficient-gauge route at a finite level; we do not claim a norm-compatible coherent tower of transferred classes from this statement. The source also depends on the Gysin machinery developed in Tang. Independently of this route, A21/A109–110 (pinned after this investigation) proves a fixed-factorization *scalar* integral syntomic transfer of the unit summand including at 2, using Poincare classes on the product of four dual elliptic curves and Tang's integral Gysin, with the higher degree-one projection made generically. We rely on that existing result rather than claim a new dyadic coefficient transfer. It is stronger for the actual unit-summand application than merely constructing the weighted input. It does not supply the logarithmic coefficient projection/transfer on the original model. No claim is made here that the two integral transfer routes are canonically identical.

**The actual nonunit log input.** On the remaining A104 summands, Theta_n is integral and invertible generically, with 2^24/Theta_n integral. The fs chart N→A_n, 1↦Theta_n, records precisely this divisor (trivial on the generic fiber); units are incorporated in the associated log structure. Its Kummer root chart N→(1/M)N has underlying root algebra A_n[Z]/(Z^M-Theta_n), exactly the A104 algebra. The Kummer log-flat site admits the corresponding logarithmic Kummer class: this is the usual log Kummer sequence for M^gp, locally surjective under Kummer root charts. The unweighted class carries the generator of the characteristic group modulo M at the nonunit points; an ordinary strict fppf cover cannot make that generator M-divisible. Pull back the actual finite-flat [4]Q_n coefficient and multiply by its fourth symmetric tensor on this log-flat site. This gives an actual weighted log-flat class with the desired generic étale moment, not a claim that the weighted class necessarily has nonzero log residue (the coefficient may vanish or cancel). A21's division of the theta into a unit and a residual factor on the actual algebra, and its total divisor bound ≤24e, give more precise control of the nonunit contribution. The chart used here is an explicit test log structure, not an asserted identification with the full separated log geometry of C12.

The missing theorem is a log-prismatic coefficient realization of this log-flat Kummer class with its finite-flat weight coefficient, an integral logarithmic transfer over the possibly nonunit theta divisor, and compatible transitions in n, including identification of its higher filtered projection on the original model. Ordinary finite-flat gauge realizations and ordinary Gysin cannot be applied to that missing log comparison without proof. In particular an odd-prime transfer theorem does not prove a dyadic logarithmic one. GT25 and A109–110 handle degree-one/tensor data and the unit summand; AP47 and the nonunit transfer remain independent blockers. This is an actual finite-level input and precise separation of the part of the transfer already available; not a full higher log-prismatic realization.

## RA21. Labelled raw master base, pure modification, and a height obstruction to choosing a rational second leg

Start with a+b=c and raw transported values A=f_s(a), B=f_s(b), C=f_s(c). Here f_s is multiplicative and an isometry, in the actual RA1/6 local model. Set delta=A+B-C. In general delta≠0; the normalized pairs of RA11 alone are not permutation-equivariant. Keep the three raw values as part of the marking, and define the three normalized labelled triples

\[
N_c=(A,B,A+B),\quad N_a=(C-B,B,C),\quad N_b=(A,C-A,C).
\]

Each is an additive triple with all three local absolute values preserved: e.g. |C-B|=|f_s(c)-f_s(b)|=|a|, and |A+B|=|c| by oddness and isometry. The changed-entry ratios are

\[
\alpha_A=1-\delta/A,\quad
\alpha_B=1-\delta/B,\quad
\alpha_C=1+\delta/C .
\]

All are units of norm one. The valuation of their difference from 1 is the actual valuation of delta minus the corresponding raw valuation (with the zero-defect convention infinity). At odd contact use RA2's v(delta)=v(s)+d; at shallow dyadic contact use its exact exceptional formula, not a blanket 1+4 unit assertion. The signed/permuted labels retain which entry has been normalized. The ratios g_ij=N_j/N_i entrywise satisfy g_jk g_ij=g_ik exactly. This is a strict chart-transition system on the labelled raw data; it is not an equivariant map on the single normalized cross-ratio or an isomorphism of the different elliptic curves.

There is an actual algebraic parameter space for these three presentations:

\[
\operatorname{Spec}\mathbb Z[1/2,A^{\pm1},B^{\pm1},C^{\pm1},
(A+B)^{-1},(C-B)^{-1},(C-A)^{-1}].
\]

The three cross-ratios N_i(a)/N_i(c) and their complements are units, giving three smooth marked Legendre families. The displayed base is a finite-type test family on the smooth 2-inverted locus; the dyadic triples are separate local evaluations and not an integral model of this base. On pairwise intersections of actual odd Tate charts with the same marked contact, the ratios of the width-two Tate parameters are units since the cusp coordinate and t differ by an invertible analytic factor. At 2 use a unit ratio only when both actual Tate parameters have equal **corrected** depth, not merely by asserting an odd-prime formula on the wild good-field model. On each such relative Tate chart (t,u) use formal Frobenius t→t^p, u→u^p: the mth pure modification is t_m^(p-1)=t^(p-1)u^(m(p-1)). All contain the same genuine factor t^(p-1); the unit ratios do not cancel the factor on either endpoint. At the ordinary evaluation its inverse costs (p-1)d log p. AP36/A90's q-Witt exact norm and A103's anisotropic budget, not the scalar unit norm, govern those respective lattices. We have not constructed the Frobenius of a global gauge over this master base. Both unselected boundary labels and their AP42 constants remain in the marked construction; the strict scalar transition law is not a proof of compatibility of their higher geometric period objects. The nonabelian phase must be retained as input.

**New quantitative obstruction to choosing an everywhere cheaply transported rational parameter.** This does not require the rational choice to be a fixed meromorphic function. Fix p=13 and v_p(s)=1. Take a=p^d, b=2p^d+1, c=3p^d+1, x=a/c, h=log c. For the normalized RAG ratio rho=X_s(x)/x, RA15's expansion gives

\[
 \log \rho=s(\log x+x)+O(p^{2d+1}),\quad
 \log x=-3p^d+O(p^{2d}),\quad x=p^d+O(p^{2d}),
\]
so v_p(log rho)=d+1 for d≥2. The displayed expansions follow directly from the principal exponential and logarithm, since log(p)=0; the leading coefficient -2s p^d is nonzero at this p. Suppose any positive rational second leg x' has reduced ratio R=x'/x=m/n with v_p(R)=0 and v_p(log R)=d+1 (even a requirement of sufficiently accurate Kummer-log matching suffices). Then v_p(R^{p-1}-1)=d+1 by the principal-unit logarithm. Thus the nonzero integer m^(p-1)-n^(p-1) is divisible by p^(d+1), forcing max(m,n)^(p-1)≥p^(d+1). Consequently

\[
 \sum_{\ell\ {\rm finite}}|\log |R|_\ell|
 =\log m+\log n\ge (d+1)\log p/(p-1)=h/(p-1)-O(1).
\tag{RA21.1}
\]

If instead actual principal-unit congruence R≡rho mod p^(d+2) is required, then v_p(R-1)=d+1 and the stronger bound is log max(m,n)≥(d+1)log p. Exact preservation of all finite valuations of the rational ratio would force R=1, impossible. These assertions apply to **arbitrarily varying rational second legs**, not just the fixed meromorphic maps excluded by RA15. They rule out a method that charges the total parameter-metric distortion of such a rational section and seeks an o(h) budget. They do NOT assert that every arithmetic comparison has to pay this distortion, or that a higher relative class over the master base cannot descend without choosing such a section. In particular (RA21.1) is not an independent lower bound on CB16 and does not disprove RAG-P1.

## Consequences for RAG-P1 and next investigation

The local fifth-difference operation gives the previously missing *first-coordinate* secondary coupling with a true collision factor and a nonzero mixed projection, and a boundary-preserving marked correction. The actual full-lattice congruence and A108 obstruction sharply distinguish that from a norm-controlled global detector. The standalone secondary class fails on a specific unselected family. The direct-sum cohomological lift avoids one pure-system obstruction locally, but it does not canonically globalize and cannot be implemented by the indicated pure lift. The actual finite-level gauge input and A21 unit-summand transfer leave the nonunit logarithmic transfer and higher original-model comparison open.

Next: pursue the secondary operation as a canonical derived class (or descent of its marked ordered pair) over the raw relative base without choosing a cheaply transported global rational second leg. In parallel, identify the logarithmic coefficient gauge and trace of the residual theta divisor using A104/A109 and C12; prove compatible integral transitions in n and certify the comparison preserving actual filtrations rather than treating AP47 as settled. Test any candidate against the actual CB16 carrying lattice, A108 intermediate depths, CB24 unselected constants, and AP36/A90 pure ideal factors, including real regulator normalization. RAG-P1 requires a common nonzero global comparison and independent all-place norm estimates; none has been supplied here.
