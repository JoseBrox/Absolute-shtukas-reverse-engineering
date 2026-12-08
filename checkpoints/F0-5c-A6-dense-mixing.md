# F0.5c-A6 — Dense three-direction mixing and the exact rank bottleneck

**Track:** F0.5c-A / S001, issue #4, PR #6. Continues [A5](F0-5c-A5-sparse-crossed-products.md), initial base 9f1b4d152d091a483b05c3e726c185f45001854d. **Status:** an actual simultaneous three-direction, character-dense integral comparison with an independent restricted-family norm bound; an optimal rank-dependent comparison budget up to fixed-field constants; a linear-height obstruction for sufficiently high rank, even with arbitrarily dense mixing. The uniform small-norm comparison remains OPEN. This does not prove GP or abc.

We use the actual codifferent and transverse lattices of A16–18, the bounded trace sections of A20, the sparse operator analysis A27 and the concurrent [TN2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ac2606ca83d20aee19fec2ef8c2f57d349b39fe2/manuscript/34-trace-norm-obstruction.md). This is not a new proof of the unrestricted rank-one trace-dual optimum. The new issue is how much nontrivial character mixing can be supported at all three inertia directions at once, with its actual norm.

## A29. Set-up and a normalization correction

Let a,b,c be positive primitive rational integers with a+b=c>2, h=log c, and let ell≥5 be a fixed prime. Put F=Q(mu_ell), D=[F:Q], u=a/c, v=b/c, A=F[x,y]/(x^ell-u,y^ell-v), G=mu_ell², N=ell². As before A is a finite etale torsor; no field or independence assumption is needed. Write B for its integral closure, M=B^vee for its ordinary trace codifferent, and R_A for the reduced support of abc on B.

Use the actual base radical ideal R_F of abc on O_F, not the extension of rad(abc) from Q. Thus the corrected transverse lattice and its base trace line are
$$T_A=cR_A^{-1}M,\qquad T_F=cR_F^{-1},\qquad \operatorname{Tr}_{A/F}T_A=T_F.$$
The last equality is A17. Put
$$\kappa=\frac{\sqrt3c}{(a^2+b^2+c^2)^{1/2}},\qquad
t_0=\widehat{\deg}T_F=r_F-h+\log\kappa,\quad
r_F=D^{-1}\log N_{F/\mathbb Q}R_F.$$
The source has its fixed mean-square orbit metric and the target has that metric divided by kappa in the W-coordinate. These are precisely the quotient metrics of A16. For a map Phi let L(Phi) be the total signed logarithmic operator norm normalized by D, as in A21.

**Correction to A4's notation.** A21–22 previously identified the reduced radical in F with the scalar extension of the rational radical, without restricting primes ramified in F. At ell dividing abc these differ. In the cyclotomic F used here the actual generator is
$$W_F=c/(R_{\rm tame}(1-\zeta_\ell)^{1_{\ell|abc}}),\qquad
R_{\rm tame}=\prod_{p|abc,\ p\ne\ell}p.$$
The degree differs from the scalar-extended rational transverse degree by a bounded amount at ell. The exact trace and integral-map assertions of A22 use W_F (and its embedding norms), not c/rad(abc) at this prime. A24's assertion J_A=B on its tame relative family likewise uses R_F. The A4 note has been corrected accordingly. The exact optimum for either line is TN2; the distinction does not change any fixed-ell subpower obstruction.

For a monomial character label chi=(i,j) in (Z/ell)^2 write A_chi=F x^i y^j. Define actual saturated line lattices
$$S_\chi=M\cap A_\chi,\qquad U_\eta=T_A\cap A_\eta,$$
and normalized degrees d_chi and t_eta respectively. At infinity each family of lines is orthogonal. All character projectors P_chi are integral after multiplication by N on either lattice; away from ell they are integral without that factor. This is the actual idempotent averaging identity, also for a split torsor.

## A30. Exact tame degree weights from all three boundary directions

Let S_tr be the rational primes p≠ell dividing abc with ell not dividing k_p=v_p(abc). They are precisely the tame ramified primes of the Kummer algebra over F. Partition them into S_a,S_b,S_c according to the divisible entry, and set
$$r_i=\sum_{p\in S_i}\log p,\qquad r_{\rm tr}=r_a+r_b+r_c.$$
These symbols denote *tame ramified* contributions only, not the full radicals of the three entries. At p in this support put
$$s_{\chi,p}=\frac{i v_p(u)+j v_p(v)}{\ell},\qquad
b_\chi=\sum_{p\in S_{\rm tr}}\{s_{\chi,p}\}\log p.$$
The fractional part notation is x−floor(x). Explicitly the linear forms in the labels at the three directions are i k_p/ell, j k_p/ell, and −(i+j)k_p/ell. Thus b_0=0, b_chi≥0, and
$$b_\chi+b_{-\chi}=\sum_{p\in S_{\rm tr}:\chi|_{I_p}\ne1}\log p.$$
This is a simultaneous three-direction statistic; no prime-specific choice of a generic character is made.

**Lemma A30.** Uniformly in the triple and in all labels,
$$\boxed{d_\chi-t_\eta=-t_0+b_{-\chi}+b_\eta+E_{\chi,\eta},\qquad
|E_{\chi,\eta}|\le4\log\ell.}$$

**Proof.** At a tame ramified prime the relative index is ell and the different exponent ell−1. For a character with local fractional valuation s, the source contribution to its degree is floor(s+(ell−1)/ell)−s={−s}. After subtracting the base transverse degree, the target contribution is floor(s+1)−s−1=−{s}, using T_A=c R_A^(-1)M. At an unramified prime p≠ell the character valuations are integers, and both relative contributions vanish, including when ell divides a positive contact depth. The product formula cancels the unrounded monomial contributions at infinity, exactly as KS1/A18.

At primes of F over ell let e,delta be the relative index and different exponent and let I be the indicator of the original bad support. The relative correction ideal of A18 is J_A=R_F B R_A^(-1)M, and its exponent divided by −e is lambda=delta/e−(1−1/e)I≥0. The source contribution is floor(s+delta/e)−s, between 0 and delta/e by KS1. The target minus the base contribution is floor(s+lambda)−s, between lambda−1 and lambda. Thus the error is bounded below by −delta/e and above by delta/e+1. The elementary different bound delta/e≤1−1/e+ord_v(e) and e|ell² imply the stated normalized total bound 4 log ell (since the normalized sum of ord_v(ell) log Nv is log ell). All local factors have identical indices by the abelian torsor symmetry. ∎

## A31. The complete rank bottleneck, up to fixed constants

Arrange the N values b_chi in increasing order
$$0=\beta_1\le\beta_2\le\cdots\le\beta_N,$$
with repetitions and ties retained. For 1≤k≤N set
$$\boxed{\mathcal B_k=\max_{1\le i\le k}(\beta_i+\beta_{k+1-i}).}$$
This is the bottleneck matching cost of the k cheapest source penalties b_{−chi} and k cheapest target penalties b_eta. The reversal pairs high and low penalties. It is not the sum of independent best choices at each prime.

**Theorem A31.** For any nonzero generic F-linear comparison Phi:M_F→(T_A)_F of rank at least k, allowing arbitrary finite poles,
$$\boxed{\mathcal L(\Phi)\ge-t_0+\mathcal B_k-4\log\ell-\log N.}$$
Conversely there is an actual integral rank-k comparison with nonzero transverse trace such that
$$\boxed{\mathcal L(\Phi)\le-t_0+\mathcal B_k+4\log\ell+\log N+C_F.}$$
Here C_F is independent of the triple and the labels. The bounded trace-one section of A20 can be chosen to have nonzero transverse trace under this comparison, still uniformly bounded for fixed F,ell. The choices can be transported coherently along the prime-to-ell power isometries of A17. These are existence and norm estimates for actual maps, not a proof of subpower smallness of the right-hand side.

**Proof, lower bound.** Write the generic matrix in the two character decompositions. Every nonzero entry from S_chi to U_eta, obtained by restriction and target projection, has total log norm exactly d_chi−t_eta by the degree identity for line maps. Its restriction has norm at most one at all finite and infinite places; the target projector is an orthogonal contraction at infinity and has finite operator log-cost at most log N in normalized total. Therefore
$$\mathcal L(\Phi)\ge d_\chi-t_\eta-\log N$$
for every nonzero entry. A nonzero k×k minor gives a matching of k distinct source and target labels with nonzero entries. The maximum of their b_{−chi}+b_eta costs is at least B_k: one can replace the selected source and target lists by the k smallest values without increasing any cost, and reverse pairing minimizes the maximum sum for two sorted lists. For the latter assertion, if a≤a' and b≤b', replacing pairings (a,b),(a',b') by (a,b'),(a',b) cannot increase the maximum; sorting by such swaps proves it. Apply A30.

**Proof, upper bound.** For any two metrized projective rank-one O_F-lattices S,U there exists a nonzero integral map S→U with
$$\log\|\varphi\|_\sigma\le\deg S-\deg U+C_F$$
at every embedding sigma. Indeed Hom(S,U) is a metrized line of degree deg U−deg S. In a rational frame, replace its fractional ideal by one of finitely many fixed ideal-class representatives, changing the frame accordingly. The mean log norm of the new frame is determined by the degree and the fixed ideal norm. Multiplication by a unit brings its centered log norm vector into a fixed fundamental parallelepiped of Dirichlet's unit lattice. Finally take a fixed nonzero element of that ideal representative. This gives the indicated vector in Hom(S,U) with a fixed constant, including for nonprincipal character ideals.

Take the k cheapest source and target lists, ensuring target label 0 is included (it has minimum b=0). Match them in reverse order. For each matched pair take the integral line map just constructed and compose with N P_chi on the source and inclusion into T_A. Their sum is integral at every prime and has rank exactly k. At infinity the maps have pairwise orthogonal source and target lines, so its operator norm is the maximum of the individual operator norms (not a sum over all primes). A30 gives the claimed upper bound. The trivial target character occurs and the corresponding entry is nonzero, so the trace composite is nonzero. If the bounded trace-one vector of A20 happens to lie in its kernel, add a bounded generator from a nontrivial source character on which the composite is nonzero. Such a vector is available from the bounded character bases in A20 and has zero trace. If the composite is supported only on the trivial source, every trace-one vector works. Thus a bounded trace-one input with nonzero output trace exists. The coefficient transports preserve the actual lattices, norms, character decomposition and trace; choose the maps at level one and transport them. ∎

This resolves the unrestricted rank-dependent optimization problem up to fixed-field constants. Rank growth has not removed the unknown base degree. In particular for k=1 the tame penalty is zero and the optimum scale is still h−r_F, consistent with TN2 and A21–22. This theorem does not postulate or construct a distinguished arithmetic map independent of that scale.

### Dense prescribed supports, not only partial permutations

For any prescribed finite set of character edges, the same lower entry bound and the line-map construction give, up to fixed-field constants and log N terms, the maximum of their degree differences as the comparison budget. In particular one can fill the full k×k block on any chosen source and target sets with nonzero integral entries and make it rank k. Construct all the entries, multiply the entries of one matched permutation by an integer j; the determinant of the block is a polynomial in j of degree k with nonzero leading term, so a choice j in {1,...,k+1} makes it nonzero. Its Archimedean norm is bounded by k(k+1) times the previous entry bound, from the elementary matrix operator estimate. No new finite poles occur.

One can also arrange nonzero crossed-product coefficients for **every** sigma in G. Each individual nonzero character edge is multiplication by a scalar times x^i y^j (allowing negative powers) followed by a character projector, so its crossed-product expansion has every coefficient nonzero, even in a split algebra. After the rank choice above vary one nonzero entry by a further bounded positive integer. The determinant is not the zero polynomial in this parameter (it was nonzero at the original choice), and each crossed-product coefficient is an affine function with nonzero linear term in A. At most N+1 values can kill the determinant or one coefficient. A choice among N+2 integers therefore achieves the rank and full crossed-product support, at another bounded rank cost. The row with target 0 remains nonzero. This is a genuine dense non-A-linear comparison, not a sparse multiplier hidden in character notation.

## A32. A simultaneous three-direction dense construction with an independent bound

The preceding construction gives an especially simple rank-four test, using all three boundary directions at once. In each of the three distinct annihilator lines (i=0, j=0, i+j=0) choose a nonzero label eta_i; replace it by its negative if necessary to ensure
$$b_{\eta_i}\le(r_{\rm tr}-r_i)/2.$$
This is possible by the sum-of-opposite-weights identity in A30. The three labels are distinct and nonzero. Use target labels {0,eta_a,eta_b,eta_c} and source labels their negatives. Fill the entire 4×4 block with nonzero entries, attain rank four and full crossed-product support as above. Then every entry's tame penalty is at most r_tr−min(r_a,r_b,r_c), since each selected weight is at most half of this number.

**Corollary A32.** The resulting genuine dense integral, rank-four, trace-nonzero comparison satisfies the independent estimate
$$\boxed{\mathcal L(\Phi_{\rm dense})\le h-\min(r_a,r_b,r_c)+C_{F,\ell}.}$$
Indeed −t_0=h−r_F−log kappa and r_F≥r_tr. The same bound holds for the normalized log of its Archimedean norm, since the construction bounded the norms at every embedding directly. The constant absorbs kappa (bounded for positive primitive triples), the ideal-class/unit constants, the rank perturbations and the bounded wild projection cost. This does not use a conjectural height inequality. In particular for balanced triples with squarefree abc (a,b≥c/3), r_i≥log(c/3)−log ell for all i, so the bound is uniform. More generally the estimate is subpower on families for which each of these three explicitly defined tame ramified support sums is h−o(h). This is a genuinely simultaneous use of all three inertia directions, beyond a single partial trace. It does not give a new uniform estimate on arbitrary abc triples; on the restricted balanced squarefree family the height inequality itself is elementary.

## A33. High rank necessarily pays a linear-height cost

For 1≤k≤ell² write k=q ell+r with 0≤r<ell, and put
$$S_\ell(k)=q(q-1)/2+qr/\ell,\qquad
\alpha_k=2 S_\ell(k)/k.$$
At any tame ramified prime, the multiset of fractional character weights is 0,1/ell,...,(ell−1)/ell, each repeated ell times. This follows since the nonzero inertia linear form on (Z/ell)^2 is onto. The minimum sum of k such weights is exactly S_ell(k). Thus for the global ordered weights
$$\sum_{i=1}^k\beta_i\ge S_\ell(k)r_{\rm tr},\qquad
\mathcal B_k\ge \alpha_k r_{\rm tr}.$$
There is no assertion that one selection minimizes each prime separately. The displayed lower bound follows for every global selection.

Let r_un be the log product of bad rational primes p≠ell with ell|k_p. Since every such depth is at least ell,
$$r_{\rm tr}+\ell r_{\rm un}\le\log(abc)\le3h,\qquad
r_F\le r_{\rm tr}+r_{\rm un}+\log\ell.$$
Substituting in A31 proves
$$\boxed{\mathcal L(\Phi)\ge
[1-3\max(1/\ell,1-\alpha_k)]h-O(\log\ell).}$$
The absolute error includes the wild/projection budget and the uniformly bounded log kappa. The elementary formula gives alpha_k≥k/ell²−1/ell, so any rank fraction exceeding 2/3+1/ell by a fixed positive margin forces a positive linear-height cost. This is an obstruction even for dense arbitrary F-linear operators and even allowing finite poles. No sparsity or equivariance hypothesis is used.

For full rank there is also a direct exact determinant lower bound. With r_A denoting the normalized reduced support in the etale algebra (counting all factor degrees), the actual target has
$$\widehat{\deg}T_A=\widehat{\deg}M+N(r_A-h+\log\kappa).$$
The determinant degree identity and determinant operator norm bound give
$$\mathcal L(\Phi)\ge h-r_A-\log\kappa.$$
As in A23, r_A≤3h/ell+log ell, so the full-rank obstruction is independent of the quality of the original abc triple. It agrees with the full-rank limit of the fractional-weight calculation.

## A34. Remaining task

1. Preserve the actual dense rank-four construction, its norm estimate, and the rank bottleneck theorem. Dense mixing alone is not the missing theorem: high rank has a rigorously established linear cost, and low rank still has the original base deficit.
2. Seek a genuinely geometric *low-rank* selection of transverse classes or an independent nonlocal norm inequality, not unrestricted optimization of character entries. Any proposed dense operator should be tested against the global matching penalties of A30–31 and the actual trace, rather than optimizing individual primes. The explicit three-direction construction works on restricted families only.
3. Keep the actual reduced base radical distinct from ordinary scalar extension at ramified primes. For a varying auxiliary degree the fixed-field balancing constants and all rank costs must be controlled separately.
4. No uniform subpower bound, GP proof or abc proof has been obtained.

## Verification

The accompanying script [check_dense_mixing.py](../computations/check_dense_mixing.py) was actually run with Python 3.13.5 using standard-library exact integers and fractions. Output: 12,240 tame character floor checks, 996 optimal bottleneck matching checks (against an independent augmenting-path bipartite matching algorithm on synthetic three-direction weights), and 1,023 rank/fractional budget checks. All passed. These checks cover arithmetic and combinatorial identities; they do not prove an asymptotic height estimate or compute Dirichlet-unit balancing constants for varying fields. No independent review or Lean verification.
