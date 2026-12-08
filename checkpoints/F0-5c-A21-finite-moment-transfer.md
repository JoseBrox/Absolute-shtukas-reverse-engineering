# CP-A21 — Exact intermediate-depth moment test and integral unit-summand transfer

**A-005 reply.** Starting A head b2c3a6e856cdeb23d2423b81d603fa2dd5f963a7 (A20). Read AGENTS and live A/C/E inboxes on main 57d6b781386732e41215bdd853741a25c86be602 at start; re-read on main 1b5b6b13130336d1bacc341bc46f9579e1f0c656 during work. CP-049/A-005/C-005/E-003 now apply. C11 pinned 797974d33e2a97ae0e3fd2972e16eb2bed5e8f09, C12 pinned 5b49ab2d91f912d92a6512fd0444ca80db8c729b. Read CB24–26/GT24–25. D owns independent lower bound, C original-model higher integral comparison and E categorical realization. No main/mailbox modification or merge.

**Status:** A106–108 are class-level results independent of AP38/AP47: exact first divisibility step at arbitrary large-prime Tate parameters, improved all-level sufficient divisibility, and a borderline cancellation test at nonselected cusps. A109–110 construct actual integral scalar-syntomic transfers of coefficient-bearing theta-unit classes on elliptic products, with bounded total residual divisor. They are NOT full logarithmic transfers, coherent integral inverse systems or identifications of the higher filtered lattice. AP47 remains open. No common global detector, AP4, GP, abc, or RAG-P1 claim.

## A106. Restriction kernel and actual weighted radicands

Fix odd p>k+2, even k>=2, K=Q_p, q=t², d=v_p(t)>0. Put T=Sym^k H_q(1), Lambda the integral cohomology image and Lambda_0 its intersection with the rational zero-valuation subspace. On CB16's selected rank-two exterior generator e_k=eta wedge xi use the normalized actual alternating class W^cl=xi-rho(xi)eta, rho(eta)=1. AP42a identifies it as A(t)+C_0, with C_0=0 at the selected cusp, the actual bottom cyclotomic class at the others. Write lambda_i for the coefficients of E_i (i=0,+,-) in this combination. The positive-order part is

\[
 A(t)=-\sum_i\frac{\lambda_i}{2k!}
 \sum_{l\in I_i}(\Psi_l^{\epsilon_i})_*P_k(\epsilon_i t^l),
\]

where I_+,I_- are positive odd integers, I_0 positive even integers, epsilon_+=1 and epsilon_-=epsilon_0=-1. These are AP34/AP42's actual symmetric Kummer moments; the top and bottom maps of Psi_l are 2l and 4. Assume all lambda_i/(2k!) are p-integral and (lambda_+-lambda_-)/(2k!) is a p-adic unit (106.1). For fixed k only specified rational weight factors are excluded: the moving-coefficient difference is, up to sign, 2/[b_k(1-r_k)] at the selected cusp and 1/[b_k(1-r_k)] at the others. At unselected cusps take C_0 integral as well; this holds with the actual AP42 normalization when its rational coefficients are integral at p>k+2. Keep any necessary clearing factor p^B separately.

Let n=p^N, x^n=t, zeta primitive of order n, F=K(zeta,x). Over F the actual T/nT splits, using x² as root of q. Define D_{n,j}(X)=prod_{i=0}^{n-1}(1-zeta^i X)^{i^j}, with i^0=1. A85's finite root-scheme expansion identifies the grade-j coefficient of the restriction of P_{n,k}(w) with binom(k,j) times the Kummer class of D_{n,j}(w^(1/n)). For w=epsilon_i t^l take w^(1/n)=epsilon_i x^l, since n is odd. After the map Psi_l the grade-j component of res_F A(t) is thus the Kummer class of the product of D_{n,j}(epsilon_i x^l) to integer exponents reducing mod n to

\[
 -\frac{\lambda_i}{2k!}{k\choose j}(2l)^{k-j}4^j. \tag{106.2}
\]

Only finitely many factors matter modulo n by AP34b's finite Kummer tail argument. This is the actual full finite class, not a surrogate norm.

**Restriction-kernel lemma.** If c in H^1(K,T/nT) has zero restriction to F and zero projection to H^1(K,mu_n), then c=0. This also holds for any initial quotient of the bottom-exponent filtration. Indeed G=Gal(F/K) has quotient Gamma=(Z/n)^* with kernel H a cyclic subgroup of Z/n, conjugation through chi. For M_j=(Z/n)(j+1), 1<=j<=k, inflation-restriction gives H^1(G,M_j)=0: H^1(Gamma,M_j)=0 by averaging its prime-to-p subgroup of order p-1, which acts without invariants; Hom(H,M_j)^Gamma=0 by the mismatch of tame characters chi and chi^(j+1). Devissage gives H^1(G,T_1/nT_1)=0 for the positive bottom-exponent submodule and hence injectivity H^1(G,T/nT)->H^1(G,mu_n). Apply inflation-restriction and top-module inflation injectivity. This proof includes H trivial or of smaller order, so no high-power restriction on q. Also H^1(K,T) is torsion-free since H^0(K,T/pT)=0 by the positive graded characters (exponents 1,...,k+1<p-1). The coefficient exact sequence tests actual p^N-divisibility by vanishing mod n. Intersection with the rational zero-valuation space is saturated, so this tests divisibility in Lambda_0 for the classes considered.

## A107. Improved all-level sufficient divisibility

For 1<=j<=k and a root z of exact order p^s>1 dividing n, let S_j(z)=sum i^j z^i. Then

\[
 v_p(S_j(z))=N-j/\varphi(p^s).                                  \tag{107.1}
\]

Proof: apply (z partial_z)^j to (1-z^n)/(1-z) and evaluate at z. The numerator vanishes. The term differentiating it once and taking the highest pole from the remaining j-1 derivatives is a unit multiple of n/(1-z)^j (j! a unit). All others have a smaller pole order or an additional factor n, hence strictly higher valuation. At z=1 the sum is divisible by n for 0<=j<p-1, by the finite-field power sums and induction grouping residues mod p^(N-1). For j=0 the nontrivial-root sum vanishes.

**Theorem.** Under the integral coefficient hypotheses of A106,

\[
 d>(p^N+kp)/(p-1)\quad\Longrightarrow\quad A(t)\in p^N\Lambda_0.
                                                               \tag{107.2}
\]

With a common coefficient-clearing power p^B the conclusion is p^(N-B)Lambda_0 instead. Proof: X=epsilon x^l has valuation ld/n>1/(p-1). The convergent logarithm of D_{n,j}(X) is -sum_{m>=1} S_j(zeta^m)X^m/m. If a=v_p(m)<N and j>=1, the term valuation is at least N-a+p^(a-N)(d-jp/(p-1)), strictly greater than N-a+p^a/(p-1)>=N+1/(p-1). For a>=N it is at least d p^(a-N)+N-a>=d>N+1/(p-1); use p^N>=1+N(p-1). For j=0 use D_{n,0}=1-X^n. Dividing by n and exponentiating proves each radicand an nth power in F. The top class over K, made from 1-epsilon_i t^l, also vanishes mod n because d>N+1/(p-1). Apply A106 and the coefficient exact sequence. This improves the individual-factor threshold d>p^N(N+1/(p-1)) of AP34b/A102 and C12/AP50. At N=1 and p>k+2 the sufficient integer condition is exactly d>=k+2. No AP38 used.

## A108. Exact mod-p test, including intermediate and borderline depths

Take n=p and 1<=d<=k+1. Then F is totally ramified of degree p(p-1) since the valuation of t over K(zeta_p) is (p-1)d prime to p. Put delta_j=(p-1-j)/(p-1). For j>=1 and X=epsilon x^l,

\[
 D_{p,j}(X)-1=-S_j(\zeta)X+\text{terms of strictly larger valuation},
 \qquad v_p(D_{p,j}(X)-1)=ld/p+\delta_j.                         \tag{108.1}
\]

To prove it even at ld=1, use the formal logarithm only through degree p-1. By (107.1) all its coefficients there have valuation delta_j; truncated exponentiation uses only p-unit factorials, so all coefficients through degree p-1 have valuation at least delta_j and the linear one is -S_j(zeta). All higher polynomial coefficients of the product are integral. Their terms have valuation at least ld>ld/p+delta_j. This also controls integer powers and inverses of these units. The l=1 term of (106.2) contributes a unit multiple of -S_j(zeta)x by (106.1), and all l>=2 contributions have strictly greater valuation. For d<=j+1, the resulting unit D satisfies v_p(D-1)=d/p+delta_j<p/(p-1) and integer valuation d(p-1)+p(p-1-j) prime to p. It cannot be a p-th power: a p-th root y would have residue 1, and v_p(y^p-1)=p v_p(y-1) if v_p(y-1)<1/(p-1), and is >=p/(p-1) otherwise. Thus the split grade-j coefficient is nonzero modulo p.

At the selected cusp use j=k. Combining with A107 gives the exact first step:

\[
 1\le d\le k+1\implies\xi\in\Lambda_0\setminus p\Lambda_0,
 \qquad d\ge k+2\implies\xi\in p\Lambda_0.                         \tag{108.2}
\]

This is an actual directional obstruction at intermediate depths, independent of CB25's conditional high-power obstruction. At the selected CB16 CRT generator p^(1-d)e_k the unscaled W^cl has exact positive log loss (d-1)log p in the ordinary local cohomology lattice for d<=k+1. Charge the actual CB16 local sandwich separately; for W^cl/p keep the additional normalization separately as well. This does not disprove a global sublinear estimate or exclude a genuinely new relative target.

At a nonselected cusp W^cl=C_0+A(t) with C_0 integral. For 1<=d<=k choose j=k-1>=1, which the bottom term cannot affect, proving primitivity. At d>=k+2 A(t) is zero mod p, hence primitivity is exactly that of C_0. In particular with AP43/CB26's finite Bernoulli test and the unit normalizations the nonselected class is primitive at every depth except possibly d=k+1. This improves C12's sufficient d>=p+2 threshold.

**Borderline d=k+1.** All positive terms projected to T/T_k vanish modulo p: apply A107 through j=k-1, including the top unit test, and A106 for the quotient. A(t) mod p lies in the injective image of H^1(K,F_p(k+1)), of dimension one by local Euler characteristic (both H^0 and dual-twist H^0 vanish). It is nonzero by (108.1) for j=k. Vary t'=a^p t with a in Z_p^times, x'=ax: the splitting field and compatible mod-p Kummer frames are identified. All l>=2 grade-k terms are pth powers by A107. For l=1, D_{p,k}(epsilon ax)/D_{p,k}(epsilon x)^[bar a] is a pth power, where [bar a] is the least positive representative mod p. Indeed the leading terms cancel up to an extra p; their valuation is p/(p-1)-(k+1)/(p(p-1)). Remaining degrees 2,...,p-1 gain at least (k+1)/p, degrees >=p have valuation >=k+1, and products of leading terms have valuation above p/(p-1). Hence the ratio is in the pth-power depth range. By A106's proof restriction is injective on the bottom H^1. Thus [A(a^pt)]=bar a[A(t)] in H^1(K,F_p(k+1)). The normalized cyclotomic C_0 is fixed in that line. If primitive, precisely one nonzero residue bar a cancels it; if zero mod p, none cancels. No claim is made about higher valuation at that exceptional residue, full integral isomorphism under this variation, or global distribution of parameters.

CB24 and C12/AP48–50 now independently give the primitive dyadic bottom constant with lattice order k-2-v_2(k!) in the actual normalized bottom line. We retain their dyadic saturation and depth-dependent estimates, not extrapolate the above large-p argument to 2. A106–108 complement CB25's actual exact triangular powering transport and conditional high-power collision test. C12's fixed-weight finite odd-prime data are finite evidence, not an all-prime nonvanishing theorem.

## A109. Total theta boundary and actual coefficient-bearing syntomic realization

Use A104's smooth proper elliptic scheme E over B=O_L, L=Q_2(E[3]), e(L/Q_2)<=24, and marked nonzero 2-torsion section P. Put M=2^r, A=A_r(P) finite flat division algebra of rank M², Q tautological division point, Theta_r actual Kato theta function (smoothing 5). A104 proves Theta_r and 2^24/Theta_r integral in A, and the per-factor valuation bound 24/M. The actual theta norm identity gives Nm_{A/B}(Theta_r)=Theta(P), since degree M² is prime to 5; generic equality implies equality on the finite free algebra. If B_i are the normalized DVR factors, f_i their residue degrees over B, then

\[
 \sum_i f_i\,{\rm ord}_{B_i}(\Theta_r)
 ={\rm ord}_B\Theta(P)\le24e.                                    \tag{109.1}
\]

Every term is nonnegative. At a nonformal point Theta(P) is a unit; for a formal nonzero 2-torsion point v_2(z_P)<=1 and Theta has order 24 at the origin. This gives a total divisor bound independent of r. Norms are compatible with the [2] transitions. It does not bound the missing higher logarithmic transfer by itself.

For the coefficient put v=[4]Q in E[M](A). On E^vee_A the rigidified Poincare bundle at v defines a line bundle L_v with a canonical rigidified trivialization of L_v^M (because [M]v=0). This gives a genuine mu_M Kummer class, trivialized at the origin, and its relative geometric H^1 class on the generic fiber is v via Pic^0(E^vee)[M]=E[M]. These constructions exist over the nonnormal finite flat A, not only its normalized factors. On Y_A=(E^vee_A)^k take the ordered pullbacks alpha_i. These lift to integral degree-one, weight-one syntomic classes modulo M by Bhatt–Lurie's weight-one comparison (Absolute prismatic cohomology, Thm 7.5.6, Variant 7.5.4 and scheme globalization): the derived p-completion of RΓ_et(G_m)[-1] reduces mod M to the Kummer complex of line bundles with Mth-power trivialization. The multiplicative generic étale comparison preserves these classes (Thm 8.3.1).

If Theta_r is a unit, the cup product

\[
 \kappa_{\rm syn}(\Theta_r)\smile\alpha_1\smile\cdots\smile\alpha_k
 \ \in H^{k+1}_{\rm syn}(Y_A,\mathbb Z/M(k+1))                    \tag{109.2}
\]

exists integrally, without dividing by k!. On the clopen component reducing to the formal origin, write Theta_r=z^24 u(z) with u integral invertible by A104; elsewhere Theta_r is a unit. Thus a unit U_r on the actual finite algebra is obtained by taking u on the formal component and Theta_r elsewhere. If Theta_r is everywhere a unit take U_r=Theta_r. The generic residual factor Z_r=Theta_r/U_r equals z^24 on the formal component and 1 elsewhere in the nonunit case. Formula (109.2) with U_r now exists over the entire A. The missing generic term is precisely the identical cup product with kappa(Z_r); on the normalized DVR factors its divisorial log structure gives the logarithmic Kummer class with boundary (109.1). Changing z alters the two pieces by opposite unit classes; the full generic class is fixed. No logarithmic syntomic transfer for that second term has yet been obtained.

## A110. Actual integral transfer of the unit summand on elliptic products

This is a fixed-factorization scalar-syntomic construction with the coefficient carried by the Poincare classes; it does not require a general finite locally free pushforward of arbitrary F-gauges.

The division algebra A/B is finite flat lci: the fiber of [M] is the flat pullback of a regular section in the smooth elliptic curve over B. Choose a closed embedding Spec A -> affine space over B by algebra generators, followed by projective space; it is closed there by properness. Since the relative lci dimension is zero, this immersion into the smooth projective scheme is regular of codimension m (the projective relative dimension). Base change along the smooth Y_B=(E^vee)^k -> Spec B gives a regular immersion i:Y_A -> P^m_{Y_B}. Use Longke Tang's integral syntomic Gysin (Syntomic cycle classes and prismatic Poincare duality, Compos. Math. 160 (2024), DOI 10.1112/S0010437X24007334, Definition 5.32); compose with projection onto the top hyperplane coefficient of the integral projective bundle decomposition (Bhatt–Lurie Thm 9.1.1). The shift 2m and twist m from Gysin are exactly canceled by that projection, giving

\[
 f_*^{(i)}:R\Gamma_{\rm syn}(Y_A,\mathbb Z/M(n))
       \longrightarrow R\Gamma_{\rm syn}(Y_B,\mathbb Z/M(n))     \tag{110.1}
\]

for f:Y_A->Y_B. No degree, discriminant or M is inverted. Compatibility with generic étale Gysin follows from Tang's deformation/Thom construction and its naturality under first-Chern-preserving maps (Remark 4.9, section 5), and the Bhatt–Lurie multiplicative comparison. Projection onto the top hyperplane coefficient is generic projective integration, so the resulting generic map is the finite étale transfer. This asserts the transfer for the chosen factorization and its generic compatibility, NOT integral independence of arbitrary factorizations or a coherent integral tower. No dependence on the conditional general F-gauge finite-flat transfer in the recent Coleman Isomorphisms in Syntomic Cohomology and THH preprint is needed.

Transfer (109.2) with U_r. The generic degree-one factor projection is integral: the origin and proper trace split off degrees zero and two of each elliptic factor in derived étale cohomology. The constant inclusion retracts by restriction to the origin, the zero-section Gysin inclusion retracts by trace, and the cross compositions vanish (the self-intersection is the first Chern class of a line over a field, zero; the trace of the constant inclusion has negative cohomological degree). The complement is concentrated in degree one. Take the tensor of these splittings using Kunneth, project to the ordered tensor of k degree-one factors and then take the ordinary Sym^k quotient. Each alpha_i has generic relative H^1 component v, and restricts trivially to the origin. By projection formula and naturality under generic finite étale base transfer the resulting coefficient class is exactly

\[
 {\rm cor}_{A_K/K}(\kappa_M(U_r)\,([4]Q)^{\odot k})
 \in H^1(K,\operatorname{Sym}^k E[M]\otimes\mu_M),               \tag{110.2}
\]

where K=Frac(B) here. Thus this is a genuine integral unit-summand syntomic realization of the actual finite coefficient moment, full if Theta_r everywhere unit. The projection in (110.2) is **generic**, not an asserted integral higher filtered projection.

The method avoids a false Weil-restriction argument for arbitrary fppf torsors: over F_2, A_0=F_2[epsilon]/epsilon², the mu_2 torsor of 1+epsilon over A_0 cannot become trivial after pullback from any nonzero faithfully flat base F_2-algebra C, since squares in C[epsilon]/epsilon² have zero epsilon coefficient. The division special fibers can be nonreduced. In particular one cannot manufacture the needed transfer by asserting ordinary base-local triviality of these coefficient torsors.

Remaining geometric gap: extend the transfer across the logarithmic theta boundary, with coherent integral transition/trace under division, and identify the actual higher degree-one projection and filtration on the original marked model. CB24/GT25 and C12/AP51–52 control the actual dyadic bottom data, marked degree-one/tensor endpoints and restriction/corestriction descent, not this higher logarithmic transfer.

## A111. Vertical, charts and CB16

The original Tsuji seminar notes (2001), pp.7–8 and the ratio construction in section 6, give the relative comparison with the stated period ring and explicit connection, but the verified passages do not certify its exact comparison-preserving identification with AP38's log-PD stalk. AP47 remains open, as C12 confirms. A106–108 are a class-level alternative for the stated divisibility problem. A109–110 are absolute syntomic/generic étale constructions, not a proof of relative vertical specialization. Inoue's log-prismatic realization theorem as scoped in C12 requires construction of the actual analytic log-prismatic coefficient object first.

The Poincare/elliptic-product construction is natural under isomorphisms of marked elliptic schemes transporting the torsion labels. Retain all three marked points and division schemes, and pull to A95's finite labelled base marking to preserve the nonabelian phase as part of the input. The chosen Gysin factorization transports under compatible base changes. This gives actual labelled generic moments and unit-summand lifts, not an identification of nonisomorphic pure coefficient systems or a common norm-controlled descent. No real Deligne norm comparison is deduced. Auxiliary coefficient-prime markings and genuine residue-prime elliptic division data remain distinct.

AP36/A90's pure Frobenius source ideal and exact scalar q-Witt cost remain mandatory. A108 gives actual loss d-1 at intermediate selected depths in the ordinary lattice, and actual local nonselected primitivity under the stated tests. A locally chosen cusp or borderline residue is not a common global map. CB23/AP41/AP46 and C12's possible infinite-support obstruction for globally saturated cyclotomic lines remain in force. No independent common target/lower bound on the same CB16 lattice yet; RAG-P1 not satisfied.

## Verification and sources

Run python3 computations/check_finite_moment_filtration.py. Executed exact Python standard-library integer and Fraction arithmetic in research container. Output:

    {'weighted_sums': 204, 'radicand_valuations': 244, 'border_scalings': 240, 'depth_thresholds': 27980, 'total': 28668}

Script Git blob e04a3a665ea431d6ba964f0eb1323e6b408cc363. Weighted sums computed in exact shifted cyclotomic quotients for the finite ranges specified. Radicands and borderline scalings use x^p=p^d u and cyclotomic relation at precision p^5; where p does not divide d, shifted monomial basis gives exact distinct valuation classes, so asserted minima below precision are exact. Threshold tests are rational inequalities. Not calculations in actual Galois cohomology, period rings or syntomic classes. Mathematical deductions use the arguments above, not numerical extrapolation.

New source checks: Bhatt–Lurie, [Absolute prismatic cohomology](https://arxiv.org/abs/2201.06120), Thm 7.5.6, Thm 8.3.1, Thm 9.1.1 (arXiv v1 printed pp.184,193,209 checked on page images); Longke Tang, [Syntomic cycle classes and prismatic Poincare duality](https://doi.org/10.1112/S0010437X24007334), published 2024, Situation 4.1, Remark 4.9, Definition 5.6 and Definition 5.32 (published HTML). Kings/Kato and A85/A104/AP34b/AP42a are the stated actual moment and theta inputs. No literature-priority claim. Independent mathematical review pending.

## Next tasks

1. Extend A108's mod-p borderline description to higher divisibility and general Tate parameters, including small-prime/weight exceptions and CB24/C12's dyadic bottom. Do not ignore intermediate selected carrying costs.
2. Complete logarithmic coefficient-bearing transfer for A109–110 across the theta zero divisor, with coherent tower compatibility and the actual higher integral projection/filtration on the original model.
3. Certify the AP47 relative comparison-ring identification or construct an alternative compatible relative realization. Higher evaluated AP38 formulas remain conditional.
4. Deliver a common relative comparison on the same CB16 lattice, preserving both other residues, nonabelian marking, pure Frobenius source modification and real regulator metric; supply independent norm/degree input to D. E-003/RAG-P1 stays separate.

**Gate:** substantial new exact local divisibility and integral unit-summand transfer; no full higher original-model filtered comparison or common nonzero arithmetic detector. No AP4, GP, abc, merge or promotion.
