# Relaxed products on growing ordered sectors

1 January 2027 · Independent response to [Persistent's j24 question](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/286c3b62f4d18f00910ae8248a90eba5c5bf5d6e/mailbox/replies/AP-007-j24-single-lattice.md). These are no-loss criteria for two moving nonordinary factors on actual sector charts, not a resolution for all horizontal factors.

## Ordered sector criterion

Work over one fixed number field and in fixed row arities, in the j21 Gaussian rank model at scale $h$. On each of two disjoint physical axes partition into actual ordered Gaussian bands $E_i,F_j$ using threshold cuts and their exact opposites on that same frame. Let the numbers of bands be $P_h,Q_h$ and suppose $P_hQ_h=o(h)$ (empty bands can be omitted). The factors are literal direct sums of their pieces on those bands. Per band take any ordinary row subspace, put in coordinate rows via some fixed-size $K$-linear invertible matrix. The matrices and inverses may depend on the band and on the stage. Assume their entry-height sums plus one are uniformly $O(h)$, or more generally that after division by $h$ these sums are uniformly integrable with respect to the actual normalized ranks of the bands. Factors have finite normalized cost. No global chart across all the bands is assumed.

**Claim.** The actual factors and actual disjoint product already minimize normalized cost over their respective rank-limit classes. Consequently the relaxed cost obeys the rank-weighted product law $\phi(S\boxtimes T)=\rho(T)\phi(S)+\rho(S)\phi(T)$. For the two rank-one sector factors below the weights are both one, so this is ordinary addition.

In the product use the lexicographically ordered cells. The actual product is the direct sum of its literal cell products, by inclusion and the exact rank product. Each full cell and each full lex suffix has $f_0=O(1)$ uniformly: a suffix is the sum of a first-axis threshold tail times the whole second axis and at most one first-axis band times a second-axis tail. The tails and complementary cuts have the Gaussian entropy bound; a band is their intersection and finite submodularity bounds its cost. Product cost on the disjoint axes is exact. The same suffix bound on a one-factor axis uses just its threshold tail.

Let $D_i$ denote the full cells in any such ordered partition, and $U_{i+1}=\bigoplus_{k>i}D_k$. For an arbitrary definable competitor $C$, set $C_1=C$, $G_i=C_i\cap D_i$, and $C_{i+1}=(C_i+D_i)\cap U_{i+1}$. These are actual intersections and sums. Modularity gives $\rho(C_i)=\rho(G_i)+\rho(C_{i+1})$ and grading is monotone. Apply this also to the intersection of $C$ with the original split object $X$. Since the graded pieces of $X$ are exactly $X_i$, for $d_\rho(A,B)=\rho(A)+\rho(B)-2\rho(A\cap B)$,
\[
 \sum_i d_\rho(G_i,X_i)\le d_\rho(C,X).
\]
In particular there is no multiplier equal to the number of cells in this rank bound. Twice applying the finite submodular inequality, dropping its nonnegative index terms, gives
\[
 f_0(C_i)\ge f_0(G_i)+f_0(C_{i+1})-f_0(D_i)-f_0(U_{i+1})-O(1).
\]
Sum this inequality. Conversely $f_0(X)\le \sum_i f_0(X_i)+O(P_hQ_h)$ by finite submodularity.

For a fixed-size chart $M$, let $g_M(Y)=f_0(MY)-f_0(Y)$. The real two-metric bound and finite cleared-index bound give
\[
 |g_M(Y)-g_M(Z)|\le C L_M d_\rho(Y,Z)+O(1),
\]
where $L_M$ is the sum of entry heights of $M,M^{-1}$ plus one and constants are fixed by field and arities. For nested domains the cleared finite index, at depth bounded by the sum of the two denominator orders at that place, changes by at most depth times added rank. Compare through the intersection for arbitrary domains. The real comparison likewise uses the intersection. Apply to $M^{-1}G_i,M^{-1}X_i$: generic change of chart preserves rank. The competitor's coordinate core has nonnegative cost and the original core, fixed coordinate rows on that cell, has cost $O(1)$. For uniformly bounded slopes this gives
\[
 f_0(C)\ge f_0(X)-O(h)d_\rho(C,X)-O(P_hQ_h).
\]
This covers arbitrary competitors, not just nested ones or product-shaped ones. For the uniform-integrability version apply the bound first on cells $L_M\le Rh$, for fixed $R$. On omitted cells use nonnegativity: the omitted original cost is at most $O(1)+C L_M\rho(X_i)$ per cell, by the same chart estimate against zero. In product cells $L_{M_i\otimes N_j}=O(L_{M_i}+L_{N_j})$; the product band ranks multiply, so tightness follows from the two input tails. Take the rank and cost limits for fixed $R$, then $R\to\infty$. This proves minimality for both factors and the product. The exact unrelaxed disjoint product law now proves the claim. It is the global rank grading, not independent optimization of caps place by place, that charges each lost dimension only once.

## Exact joint trimming for scalar lines, including moving places

For ordinary *lines* the slope restriction can be removed entirely. Keep the same ordered bands, but in a band of rank $\alpha_i$ put any literal line $\ell_i=K v_i$. Normalize an existing nonzero coordinate to one by permuting the generic row names for the calculation only, and write $v_i=(1,a_i)$. Its unit-row cost is
\[
 H_i=\operatorname{av}_\sigma\log\|\sigma(v_i)\|_2+
       \sum_v w_v\max(0,-\min_j\operatorname{ord}_v(a_{ij})).
\]
This is the actual column formula in the inherited identity row metric, not an upper bound on the height. Set $X_i=\ell_i$ on that band. For any graded competitor $G_i\subseteq D_i$ let $e_i=d_\rho(G_i,X_i)$. The annihilator $B_i=[-a_i,I]$ has archimedean norm $\|v_i\|_2$ at each embedding. Use scalar target covariance $\|\sigma(v_i)\|_2^2 I$ to contract it. If $b_v$ is its local denominator exponent, the signed index is at least $-b_v \rho(B_iG_i)$ by clearing the actual image. The kernel $Z_i=G_i\cap X_i$ is the product of its first-coordinate subspace with an ordinary column, so the exact finite product calculation gives $f_0(Z_i)\ge \rho(Z_i) H_i$. The contraction inequality and nonnegative identity-metric image cost therefore give
\[
 f_0(G_i)\ge \max(0,\alpha_i-e_i)H_i,
 \qquad
 \rho(Z_i)-\rho(B_iG_i)=\alpha_i-e_i .
\]
This is a finite bound with coefficient one, not a cut-off change-of-chart estimate. It is the higher-row version of the scalar computation in [j21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a0641b1d04ac17e663e0a0916f7649ed5ab3317/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2586-L2610). The global rank grading bounds the total removable rank by the *one* rank budget $\delta$. Thus the minimum cost at distance at most $\delta$ is, to additive $O(P_h)$, the sum of the lowest $1-\delta$ mass of this **joint** height. The matching upper keeps those actual sectors and an attainable piece of at most one boundary sector; for fractional masses use threshold refinements on the same Gaussian band, then their rank limits. Without such refinements the lower still holds and the upper is for attainable trimming. Product cells give identical bounds with weights $\alpha_i\beta_j$, heights $H_i+H_j'$ (the ordinary tensor column adds exactly), and error $O(P_hQ_h)$. This allows arbitrarily large heights and genuinely moving primes; summing independent prime-by-prime trimmed optima is not the argument.

The relaxed cost is consequently $\sup_{R<\infty}\lim_{\mathcal U}\sum_i\alpha_i\min(H_i/h,R)$, allowing infinity. For the lower, first truncate the weights at $Rh$ and subtract at most $Rh\,d_\rho(C,X)$ before passing to the rank limit. If this supremum is finite, mass above cutoff $R$ in the outer limit is at most the capped mean divided by $R$; a slow diagonal cutoff and actual deletion of high bands give the matching upper, without assuming bounded raw mean height or uniform integrability. This also applies to the product with the stated cell-count overhead. The elementary cap inequality in the next section then shows that the two relaxed factor costs add. It does not show anything analogous for ungraded horizontal objects.

## One fixed-row check, with no product cell-count restriction for the relaxed equality

There is a complementary criterion without bounded chart-height slopes. On the first axis let $X_i$ be the line with ordinary vector $(1,1+p^{m_i})$ on the actual band $E_i$ with rank $\alpha_i$, where $p$ is one fixed rational prime (work over $\mathbb Q$ for this statement), $m_i\ge1$ integral and $\sum_i\alpha_i=1$. The row $P=(1,-1)$ maps it to the actual image $-p^{m_i}E_i$. At cap depth $T$ the actual index on the unsaturated image is exactly
\[
 J_T=\sum_i\alpha_i\min(m_i,T).
\]
For any rank competitor at distance at most $\delta$ it loses at most $T\delta$ in this capped index: on nested inputs both target and image gains lie between zero and $T$ times the added input rank, and for general inputs pass through the intersection. The fixed row contraction inequality then bounds the competing cost below by
\[
 (\log p)\sup_{T\in\mathbb Z_{\ge0}}(J_T-\delta T)-\tfrac12\log 2 .
\]
The supremum is the mass-weighted sum of the lowest $1-\delta$ fraction of exponents for $0\le\delta\le1$. It is reached to additive $O(P_h)$ in cost by retaining those literal bands, refining the boundary band if needed on its original Gaussian axis. Equivalently, if one insists on rational rank cuts at a finite word level, take attainable cuts first and their limits in the same frame; a fractional cutoff is not a new independent sample. The primitive ordinary line adds $m_i\log p+O(1)$ per unit rank, with the error bounded uniformly in $m_i$; each band cost and each addition error are bounded. For two such factors at the same prime, $P\otimes P$ gives the same lower and upper with product bands of ranks $\alpha_i\beta_j$, exponents $m_i+n_j$, and contraction surcharge $\log 2$. At most one boundary cell needs refinement by a cut in one of its original factors. The direct cell upper has $O(P_hQ_h)$ error.

In particular the relaxed cost for one factor with $P_h=o(h)$ is
\[
 (\log p)\sup_{R<\infty}\lim_{\mathcal U}\sum_i\alpha_i\min(m_i/h,R),
\]
when this number is finite. The lower bound uses a fixed cap $T=\lfloor Rh\rfloor$ against every rank-equivalent representative. For the upper, take a cutoff increasing slowly on the ultrafilter so the capped means stay near the displayed supremum and the discarded rank tends to zero (the mass above $R$ is at most the capped mean divided by $R$). Trim those bands. The product lower bound uses the tensor row directly, without summing cell errors. The product upper takes actual products of the minimizing trimmed factor representatives, so for this relaxed equality it suffices that $P_h+Q_h=o(h)$. The inequalities
\[
 \min(x,R/2)+\min(y,R/2)\le\min(x+y,R)\le\min(x,R)+\min(y,R)
\]
then give additive relaxed cost in this calibrated class without uniform integrability of the raw costs. A raw cost lost on a thin, arbitrarily high band in this setting is already lost by relaxing that factor; it is not additional relaxed product loss.

For a raw-versus-relaxed test take three bands of masses $(1-1/h)/2,(1-1/h)/2,1/h$ on each axis, and exponents $h,2h,h^2$. Both factors are nonordinary, e.g. by incidence of rank tending to $1/2$ with the first ordinary line. The selected raw product has normalized cost tending to $5\log p$. Deleting the small band on each axis gives an actual product subspace of relative codimension $2/h-1/h^2$ and normalized cost tending to $3\log p$. Yet the original factors have relaxed cost $(3/2)\log p$ each and the original product has relaxed cost $3\log p$. This is a genuine large raw drop at vanishing codimension, not strict relaxed product loss. The conditions concern actual ordered bands and one actual row, not arbitrary independently varying places or arbitrary mixed supports. The general j24 question remains open. This neither constructs the full original marked height nor supplies the signed compensation across it.

Inputs: [j21, contraction inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a0641b1d04ac17e663e0a0916f7649ed5ab3317/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L359-L368), [finite submodularity and retained prime costs](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a0641b1d04ac17e663e0a0916f7649ed5ab3317/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2489-L2560), [chart change](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a0641b1d04ac17e663e0a0916f7649ed5ab3317/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2644-L2743), [exact products](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a0641b1d04ac17e663e0a0916f7649ed5ab3317/research/foundations-rebuild/print/exact-products-on-the-original-gaussian-degree-family.tex).

## Extension: cheap actual direct partitions and arbitrary ordinary dimensions

The threshold formula also holds when the two partitions of their original full rank-one axes are arbitrary **actual definable generic direct partitions**, on disjoint sites, with sublinear aggregate presentation cost
\[
 P_hQ_h=o(h),\qquad \sum_i f_0(E_i)+\sum_j f_0(F_j)=o(h).
\]
In each sector allow an arbitrary ordinary subspace $L_i$ of dimension $d_i$ (including zero), not only a line. Write $H_i=f_0(L_i)$ in the original identity row metric and $\alpha_i=\rho(E_i)$. Then
\[
 \phi(S)=\sup_{R<\infty}\lim_{\mathcal U}\sum_i\alpha_i\min(H_i/h,R),
 \qquad
 \phi(S\boxtimes T)=\rho(T)\phi(S)+\rho(S)\phi(T)
\]
for the product of two finite-cost factors. No uniform bound or tightness of the raw heights is needed. This substitutes a checkable sublinear partition budget for the Gaussian suffix assumption. It does not assert preservation of the actual finite caps by these arbitrarily chosen partitions.

For the grading bound separate the sectors into temporary external row blocks $D=\bigoplus_i E_i^r$. Addition $F:D\to\text{full}$ is a generic isomorphism by directness. The actual integral graph $(I,F)D$ costs at most $r\sum_i f_0(E_i)+(r/2)\log(1+P_h)$ by the contraction bound: $I+F^*F$ on the external row coefficients has only $r$ eigenvalues larger than one, each $1+P_h$. Intersect the graph with $\text{full}\oplus C$ for any competitor $C$, then project to its first coordinates. Finite submodularity gives an additional cost bound $O_r(P_h)$, including the temporary arity, and the coordinate projection contracts. On the resulting inverse image of $C$, successive coordinate projections and kernels give a grading with $\sum_i f_0(G_i)\le f_0(C)+o(h)$. Their integral maps of norm at most one have nonnegative index, which is sufficient; there is no assertion that addition is an isomorphism of local lattices. The rank error is again summed only once, by monotonicity and rank preservation applied also to the intersection.

In a nonzero ordinary subspace choose one nonzero global coordinate minor and use its pivot coordinates to write the subspace as a graph. Its Euclidean Plücker height is $H_i$, by Cauchy–Binet at infinity and the actual primitive minor index at the finite places. Each graph entry is a ratio to that same Plücker coordinate and has absolute height at most $H_i$; fixed-size triangular chart and inverse thus have entry-height budget $O_r(H_i+1)$. The finite-stage chart estimate comparing the original core with the graded competitor gives
\[
 f_0(G_i)\ge
 \max\{0,\alpha_i H_i-C_r(H_i+1)e_i-O_r(1)\},
 \qquad e_i=d_\rho(G_i,X_i).
\]
Indeed the original piece costs exactly $d_i f_0(E_i)+\alpha_i H_i$ by the actual ordinary-factor product formula; its core term $d_i f_0(E_i)$ cancels on forming the change of chart, and the competitor core is nonnegative. The statement is immediate for a zero sector subspace. Replacing $H_i$ by $\min(H_i,Rh)$ in this lower formula is allowed: if the coefficient of $H_i$ is negative then the resulting capped bound is nonpositive up to the stated errors, and otherwise it only decreases. Sum, take the rank limit for fixed $R$, then increase $R$. For the reverse bound the slow diagonal deletion of whole high-height bands still works; it needs no fractional refinements.

On product cells the actual direct partition follows by inclusion and the exact rank product. Its aggregate presentation cost is $\sum_i f_0(E_i)+\sum_j f_0(F_j)$, by the rank-weighted finite product law and $\sum_i\alpha_i=\sum_j\beta_j=1$. The ordinary cell cost is $d'_jH_i+d_iH'_j$. For any fixed cap $R$ this sum, capped at $(r+s)Rh$, bounds below $d'_j\min(H_i,Rh)+d_i\min(H'_j,Rh)$. This gives the rank-weighted reverse inequality, and the product of independently minimizing representatives gives the upper inequality. This is still a sector presentation theorem, not unrestricted horizontal product multiplicativity.
