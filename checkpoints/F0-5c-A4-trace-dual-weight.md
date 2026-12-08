# F0.5c-A4 — Trace-dual optimal comparisons and a linear loss for every Kummer multiplier

**Track:** F0.5c-A / S001, issue #4, PR #6. Continues [A3](F0-5c-A3-ramified-transverse.md), initial base df00ca865e5bc03ecfa793df582568ce9cf29cb2. **Status:** a uniformly bounded integral section of the uncorrected codifferent trace; an exact optimum for nonzero trace-dual maps to the transverse line; actual trace-nonzero weight-changing maps to corrected cohomology with exact norm accounting; and an unconditional linear-height obstruction for every A-linear multiplier. The independent subpower estimate on the constructed comparison remains OPEN. This is not a proof of GP/abc.

We use the minimum quotient slope and saturated character degree theorems KS1–3 of [Chapter 30](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c95017c57c1aa3aabd4a2844e2d9ac1e47eb8cd3/manuscript/30-kummer-codifferent-slopes.md), and the actual transverse cohomology and trace of A16–18. We distinguish scalar extension to F, the actual reduced-denominator complex over the etale algebra, and the uncorrected trace codifferent.

**Normalization correction (A6).** In A21–24 below use the actual reduced base radical in the cyclotomic field, rather than ordinary scalar extension of the rational radical at a ramified bad prime. This affects exact finite integrality and trace surjectivity, but only a fixed-field bounded degree term. TN2 gives the same optimization theorem for any target line.

## A20. A small integral section of the codifferent trace (weight zero)

Fix a number field F containing the ell-th roots of unity, with ell a fixed prime at least 5, D=[F:Q], and the finite etale algebra
$$A=F[x,y]/(x^\ell-u,y^\ell-v),\quad N=\ell^2,$$
for nonzero u,v in F. No independence of the Kummer classes is required. Write B for its integral closure, M=B^vee for the ordinary trace codifferent, and use the mean-square orbit metric of KS1 at infinity. All lattices are the actual modules, not freely normalized choices. Let Tr be the unnormalized algebra trace.

**Theorem A20.** There is an alpha in M with Tr(alpha)=1 and
$$\|\alpha\|_\sigma\le C_{F,\ell}$$
at every embedding sigma, independently of u,v. Thus the integral section O_F→M of trace has a uniform Archimedean operator bound. For the prime-to-ell power transports of A3 it can be chosen coherently by transporting one such element along the algebra isometries. This assertion is for fixed degree N; it does not give a rank-independent bound in arbitrary Kummer towers.

**Proof.** By KS1 every saturated character line in M has nonnegative normalized degree. A rank-one projective metrized O_F-lattice of nonnegative degree, over this fixed F, has a Z-basis with uniformly bounded norm at every embedding. Here is the precise argument. Write its ideal in some rational frame as a I_j, where I_j ranges through a fixed finite set of fractional ideal class representatives. The degree condition says that the geometric mean of the Archimedean norms of the rescaled frame a is at most (N I_j)^(-1/D). By Dirichlet's unit theorem, multiplying a by a unit brings its logarithmic norm vector, after subtracting the mean, into a fixed bounded fundamental parallelepiped in the hyperplane of weighted sum zero. Thus every rescaled frame norm is bounded by a constant depending only on F and the fixed representatives. Multiplying by the elements of a fixed Z-basis of I_j proves the claim. This proof includes nonprincipal character ideals.

Let Lambda be the direct sum of all saturated character lattices in M. The characters are orthogonal at infinity, and the usual character projectors have denominator dividing N, so
$$N M\subset\Lambda\subset M.$$
Indeed M is stable under every Kummer automorphism and the coefficients of N times a projector are integral roots of unity. By the preceding paragraph Lambda has a Z-basis of ND vectors, each of norm bounded by a fixed constant C_F at every embedding.

Trace M→O_F is onto (KS3 or the local different trace formula A17). Choose alpha_0 with trace 1. Its coordinates in a Z-basis of Lambda lie in N^(-1)Z. Subtract an element of Lambda to obtain a representative beta in M whose coordinates are in [0,1). Then ||beta||_sigma≤ND C_F. The difference 1−Tr(beta) belongs to Tr(Lambda), which is N times the trivial saturated character lattice: the trace of every other character vanishes. Thus
$$\alpha=\beta+\frac{1-\operatorname{Tr}\beta}{N}\in M,\qquad \operatorname{Tr}\alpha=1.$$
Since |Tr beta|≤N||beta|| in the mean-square metric, ||alpha||≤2ND C_F+1/N at every embedding. The finite section is integral. This is the independent norm estimate. ∎

The theorem uses only class group finiteness, Dirichlet's unit theorem, and the actual nonnegative character degrees. It is not a small section of the corrected transverse trace T_A→T_F, and it does not choose an element of the transverse quotient. This distinction is essential below.

## A21. Exact optimum for every F-linear comparison into the transverse line

Return to positive rational primitive triples a+b=c, c>2, u=a/c, v=b/c, R=rad(abc). In A21–24 take F=Q(mu_ell) and let T_F be the actual reduced-denominator transverse line of A16. It is principal in its W-coordinate. With R_F the reduced radical ideal of abc in O_F and R_tame the product of rational bad primes other than ell, put
$$T_F=W_F O_F=cR_F^{-1},\quad W_F=c/(R_{\rm tame}(1-\zeta_\ell)^{1_{\ell|abc}}),\quad
\|W\|_\sigma=|\sigma W|/\kappa,\quad
\kappa=\frac{\sqrt3\,c}{(a^2+b^2+c^2)^{1/2}}.$$
Thus its normalized degree is minus the mean of log(|sigma W_F|/kappa); it differs from log R−log c+log kappa by at most log ell. This is the relaxed quotient, not the potentially smaller prime-Leibniz lattice of Chapter 18. The latter has a known effective subpower saturation factor. The sharp lower slope for the relaxed quotient already contains abc. For an arbitrary fixed F and an arbitrary nonprincipal target, use the general frame-and-ideal proof TN2 in Chapter 34.

For any nonzero F-linear map f of the specified metrized lattices, write
$$\mathcal L(f)=\frac1D\left(\sum_{\sigma:F\hookrightarrow\mathbb C}\log\|f\|_\sigma+
\sum_v\log\|f\|_v\right).$$
At finite places the operator norm is the ideal-norm convention: it is (Nv)^(-m) where m is the largest integer such that the source lattice maps into pi_v^m times the target lattice. This definition allows arbitrary finite poles, and is invariant under scaling a map by a nonzero F-scalar. Embeddings include both complex conjugates. Infinite operator norms are Hermitian norms; no averaging trace is silently substituted for ordinary trace.

Write A=prod_i E_i, with E_i/F of degrees d_i, and put d_min=min_i d_i. In the actual Kummer algebra all d_i are equal, but the next theorem does not require that.

**Theorem A21 (trace-dual minimization).** Among all nonzero F-linear maps M_F→(T_F)_F, including ones with finite poles, the exact minimum of the total normalized logarithmic operator norm is
$$\boxed{\inf_{f\ne0}\mathcal L(f)= -\widehat{\deg}T_F+\tfrac12\log(Nd_{\min}).}$$
An integral map attains this minimum, even when A is split or F has nontrivial class group. In particular for an actual Kummer field of degree N the constant is log N, whereas for a split algebra it is (log N)/2.

**Proof.** By nondegeneracy of the trace pairing, every such map uniquely has the form
$$f_z(w)=W_F\operatorname{Tr}_{A/F}(zw),\qquad 0\ne z\in A.$$
At a finite prime v let m_v(z) be the largest integer with z in pi_v^m_v B_v. Equivalently it is the minimum over nonzero components and primes w above v of floor(v_w(z)/e_w), with zero components ignored. Since B and M are exact trace-dual lattices, the trace functional Tr(z·) on M has image ideal pi_v^{m_v}O_{F,v}. Thus the finite log norm of f_z is -m_v log Nv. At an infinite embedding,
$$\|f_z\|_\sigma=(|\sigma W_F|/\kappa)N\|z\|_\sigma.$$
This is equality by Cauchy–Schwarz in the mean-square metric, choosing the input proportional to the complex conjugate of the orbit values of z (all embeddings here are complexified). The same formula holds in the real case with conjugate-compatible inputs.

Choose a nonzero component z_i in E_i. At each sigma its d_i absolute values satisfy the arithmetic/geometric mean inequality for squared norms. The full RMS norm is at least sqrt(d_i/N) times their geometric mean. By the product formula in E_i and v_w(z_i)≥e_w m_v at all w, summing over sigma gives
$$\frac1D\sum_\sigma\log\|z\|_\sigma
\ge \tfrac12\log(d_i/N)+\frac1D\sum_v m_v\log Nv.$$
Indeed the finite valuation sum for E_i is divided by d_i, and sum_w e_w f_w=d_i. This proves the claimed lower bound after cancellation of the finite terms. Take z equal to the idempotent of a smallest-degree factor, 1 in that factor and zero elsewhere. Every m_v is zero, the infinite norm is sqrt(d_min/N), and equality holds. ∎

If the map is equivariant for the Kummer group, with trivial action on T_F, then trace duality forces z∈A^G=F. For any nonzero scalar z the product formula cancels its norm and content exactly. In that case the minimum, indeed the value of every nonzero equivariant map, is -deg T_F+log N. The theorem covers arbitrary F-linear maps, not just character projectors, and explicitly accounts for zeros among split factors. It strengthens the general KS2 lower bound for this specific source and target by an exact constant.

## A22. Actual trace-nonzero weight-changing maps and their sharp scale

The corrected transverse cohomology of A16–18 is
$$T_A=W_F J_A,\qquad J_A=R_F B R_A^{-1}M,\qquad B\subset J_A\subset M.$$
Its mean-square quotient norm is ||W||_sigma/kappa. The ordinary trace T_A→T_F is integral and onto, has operator norm exactly N at infinity and exactly one at all finite places. It commutes with the power transports in A17.

Consider **all** F-linear maps Phi:M_F→(T_A)_F with Tr∘Phi nonzero. From A21 and submultiplicativity,
$$\mathcal L(\Phi)\ge-\deg T_F+\tfrac12\log(d_{\min}/N).$$
There is an actual construction with the opposite bound up to the fixed rank constant. Choose e the idempotent of a factor of minimum degree d_min and let
$$\boxed{\Phi(w)=\frac{W_F}{N}\operatorname{Tr}(e w)\cdot 1_A.}$$
This has nonzero trace and satisfies Tr∘Phi=f_e, the optimal map in A21. It is obtained by composing the optimal f_e with the section j:T_F→T_A, w↦w/N. That section has infinite norm 1/N and finite norm at most |1/N|_v, since 1∈J_A. Consequently L(j)≤0 by the product formula, and
$$\mathcal L(\Phi)\le-\deg T_F+\tfrac12\log(Nd_{\min}).$$
If finite integrality is required rather than bounded poles at primes dividing N, use instead
$$\Phi_{\rm int}(w)=W_F\operatorname{Tr}(e w)e.$$
This is integral (both idempotents belong to B), its trace is d_min f_e, and its infinite norm is (|sigma W_F|/kappa)d_min. Thus L(Phi_int)≤-deg T_F+log d_min. The scalar invariant version e=1 is also integral and equivariant, with bound -deg T_F+log N. These maps transport coherently along the prime-to-ell coefficient isomorphisms; the trace, idempotents (transported once), actual lattices and RMS norms are preserved. In particular the bounded section A20 makes it possible to give an explicit source element of uniformly bounded norm that produces a nonzero transverse trace for the invariant version.

For fixed F and ell, these are genuine weight-changing maps with the exact scale
$$\log(c/R)+O_\ell(1)$$
as an upper bound and the same expression as a lower bound for the best possible map. They are small on any family already known to have subpower c/R. They are NOT an independent proof of this smallness. The finite denominator cost of j is at most log N, and is canceled in its total norm by the factor 1/N at infinity; there is no hidden normalization loss. The unresolved estimate is precisely the height-minus-conductor excess, not the existence of a trace-nonzero map or the size of the trace splitting of M.

This is why we cannot promote a map construction by lattice optimization to a proof of the cornerstone. An additional geometric constraint on a map must establish its norm independently, not merely identify the best scale. For a varying auxiliary degree the log N terms must also be accounted for.

## A23. A much stronger obstruction: no A-linear multiplier can be the small comparison

Now fix F=Q(mu_ell) and the actual Kummer algebra of the primitive rational triple above. Let E be any factor field, of degree d over F. Its reduced support r_E is the normalized sum over primes of E above primes dividing abc, not its own pointed-curve conductor. Consider an arbitrary nonzero A-linear map M_F→(T_A)_F. In their W-coordinate these are both rank-one A-modules, so the map is multiplication by a fixed element g∈A. It is not assumed integral; finite poles are permitted and included in L. Its ordinary trace composite is nonzero automatically by trace nondegeneracy.

**Theorem A23.** Every such map satisfies
$$\boxed{\mathcal L(g\cdot)\ge \log c-r_E-\log\kappa
\ge (1-3/\ell)\log c-\log\ell-\tfrac12\log3.}$$
Here the first inequality holds for any factor in which g is nonzero; all Kummer factors have the same normalized reduced support. This excludes the entire A-linear multiplication approach for fixed ell≥5, even on triples for which the desired abc inequality is easy. It is stronger than the lower bound involving c/R in A21–22.

**Proof.** At w over v let e_w be the ramification index. The lattice of M there has exponent -delta_w and of T_A=c R_A^(-1)M has exponent e_w v(c)-1_(v in S)-delta_w. Thus the largest integer m_v with gM_v⊂pi_v^m_v T_A,v is the minimum of
$$\left\lfloor\frac{v_w(g)-e_w v(c)+1_{v\in S}}{e_w}\right\rfloor$$
over nonzero components. The different cancels exactly. In particular v_w(g)≥e_w(v(c)+m_v)-1_(v in S). At an infinite embedding the operator norm is the maximum of the absolute orbit values of g divided by kappa. Use the geometric mean of the values in any one nonzero factor as a lower bound for that maximum. The product formula in that factor, with the displayed finite lower bounds, then gives
$$\frac1D\sum_\sigma\log\|g\cdot\|_\sigma
\ge\log c-\log\kappa+\frac1D\sum_v m_v\log Nv-r_E.$$
Cancel the finite norm term to obtain the first inequality.

At a rational prime p different from ell, write k=v_p(abc)>0. The base cyclotomic F is unramified there, and the Kummer ramification index is 1 if ell divides k and ell otherwise (K1). The contribution to r_E is log p/e. Since ek≥ell, it is at most (k/ell)log p. The contribution at ell is at most log ell by degree normalization, even in the wild case. Thus
$$r_E\le\frac{\log(abc)}{\ell}+\log\ell\le\frac{3\log c}{\ell}+\log\ell.$$
Finally kappa≤sqrt3. This proves the second inequality. ∎

The proof allows g to depend arbitrarily on the whole tuple, on all primes simultaneously, and on the chosen Kummer field. It does not impose that g be a monomial or have bounded rational-map degree. In particular raising the auxiliary root degree makes this specific obstruction worse rather than better. Any subpower comparison must be genuinely non-A-linear; mere multiplications by periods, saturated monomials or arbitrary integral scalars cannot work. This does not exclude a new F-linear map using an independent arithmetic operation, nor a genuinely new derived construction whose metric budget is not that of the above multiplier.

## A24. Integral trace sections after the correction can be large

A20 gives a bounded integral trace-one element of M. One might try to transfer it to J_A by a bounded projection preserving trace. The following explicit family prevents a uniformly integral version of that strategy. This is an obstruction to **integral** trace-one sections; bounded finite pole costs are allowed in A22 and do not suffer this obstruction.

Fix ell≥5, F=Q(mu_ell), choose an arbitrarily large rational prime p>ell² and a prime q with p<q<2p (Bertrand's postulate). Choose 1≤m<ell² with m q≡p mod ell², and set
$$a=\ell^\ell p,\quad b=mq,\quad c=a+b.$$
These are primitive: m is a unit at ell, p is larger than m, and p≠q. Also c is comparable to p with constants depending only on ell. At p and q the two Kummer argument valuation pairs are respectively (1,0) and (0,1). Therefore the two Kummer classes are independent, A is a field of degree N=ell² over F, and the corresponding two tame inertia subgroups generate its Galois group. At ell, u=ell^ell p/c and v=b/c are both ell-th powers in Q_ell: p/c and b/c belong to 1+ell² Z_ell, which consists of ell-th powers by the elementary p-adic logarithm (or Hensel on (1+ell t)^ell). Thus A splits locally at ell. All ramification is tame and lies over S. By A18, J_A=B on this family.

An integral trace-one section of the actual transverse trace, in W-coordinates, corresponds to alpha∈J_A with Tr(alpha)=1. Here alpha is an algebraic integer and cannot belong to F, since a scalar of trace 1 would be 1/N. The subfield E'=F(alpha) is therefore nontrivial, Galois over F, of degree d' between ell and ell². At least one of the inertia groups at p,q acts nontrivially on E', so it ramifies tamely with index ell at that prime. If p' denotes this p or q, its normalized relative discriminant satisfies
$$D^{-1}\log N_{F/\mathbb Q}\mathfrak D_{E'/F}^{\rm disc}\ge d'(1-1/\ell)\log p'.$$
Indeed at each base prime above p' the tame relative discriminant exponent is d'(1-1/ell), and F is unramified at p'.

The integral minimal polynomial of alpha over F has discriminant divisible by the field discriminant. At sigma, all its conjugates have absolute value at most sqrt(d')||alpha||_sigma (the orbit metric is the same RMS on the subfield because every value repeats equally often). Hence the absolute value of its discriminant is at most (2 sqrt(d')||alpha||_sigma)^{d'(d'-1)}. Comparing norms gives
$$\frac1D\sum_\sigma\log\|\alpha\|_\sigma
\ge\frac{1-1/\ell}{d'-1}\log p'-\log(2\sqrt{d'})
\ge\frac{\log c}{\ell(\ell+1)}-O_\ell(1).$$
Thus the Archimedean log norm of any integral trace section grows at least linearly with height on this explicit family. In particular A20 cannot be transferred to the corrected source by a uniformly Archimedean-bounded integral trace-preserving map. The rational section w↦w/N of A22 still has bounded finite pole cost and does not contradict the statement.

## A25. Refined remaining task

1. Preserve the actual trace-dual map and its exact norm scale. A21–22 solve the existence and unrestricted optimization problems, including nonzero trace and all finite normalizations. They leave the independent norm inequality equivalent to sharp abc. A20 shows that a small trace-one section on the uncorrected semipositive source is available without assuming the target.
2. Do not seek the missing weight-changing map as multiplication by an element of the Kummer algebra: A23 excludes all such maps, without integrality or bounded-degree hypotheses. Integral trace-preserving splittings of the corrected source also face A24. Investigate an operation coupling different Kummer characters or a genuinely nonlocal cohomological map, beyond ordinary multiplication and trace. Any such operation must supply an independent inequality for its actual norm, not merely the already optimal scale c/R.
3. For possible geometric constructions, use the bounded trace sections of M as independent test vectors and verify that the transverse trace of their images is nonzero. One must still estimate the image norm by exp(epsilon h+C_epsilon); bounded norm of the input or of the weight-neutral power transport is not enough. Keep all auxiliary rank and field-degree costs explicit.
4. Neither the sharp lower slope of the transverse quotient, GP, nor abc is established here. The B/S021 track remains independent.

## Verification

The accompanying script [check_trace_weight.py](../computations/check_trace_weight.py) was actually executed locally with Python 3.13.5. Output: 710 trace-dual functional checks and 5,680 multiplication-norm checks using exact arithmetic in the monogenic local models pi^e=p, 767 primitive triples with 11,460 local support inequalities, and 283 checks of the explicit trace-section obstruction family's valuations and local ell-power congruences. All passed. These checks complement the proofs; they do not prove any asymptotic abc estimate, calculate ideal class representatives, or certify every field discriminant numerically. A20 uses the standard finiteness of the ideal class group and Dirichlet unit theorem; A23 uses K1 and the product formula; A24 uses the standard different and discriminant-index identities. No independent review or Lean verification.
