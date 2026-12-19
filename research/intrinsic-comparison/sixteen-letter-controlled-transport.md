# An integral controlled relabeling on a selected sixteen-letter diagram

**A common integral construction for a specified mixed diagram, with a different score law.** It extends the literal shared bit lattice and realizes an actual nonlinear relabeling on observations from all three pairings. It has uniform finite arithmetic and real comparison bounds on these observations and their fixed scalar rows. It does **not** preserve all the original comparable-pair laws, so it is a candidate for testing a redesigned comparison, not a solution of the original sixteen-letter problem.

## The common lattice and an integral parity flag

Use the [shared bit bases](common-bit-atlas.md) with the same finite even symmetric list of bit scores at each site, of mean zero and variance $h=\log2$, converging to the Gaussian marginal. The top half of each list represents bit 1. Take their literal tensor product with independent private scalar registers. Every pure bit flag and mask is therefore the original shared flag tensored with a free factor.

Fix an edge and a center $b_i+b_j$. In its bit-coordinate basis, sort by decreasing first score. The endpoint exchange reverses the order and the list of second scores. For each reverse pair $e,e'$ assign the higher parity step to the line spanned by $e+e'$ and the lower step to the full plane. Retain the middle line alone if there is one. The parity scores of those two steps are the larger and smaller of the two bit scores. For comparison with either bit, take its own higher coordinate and the parity line $e+e'$. This gives an integral basis in which the two flags are oppositely ordered. Summing over centers gives the exact empirical product histogram of the two scores; it works with either bit. The endpoint exchange fixes the parity flag even though it need not fix a chosen complementary line. Its equivariance is a statement about flags and transported maps, not an extra assertion about a preferred projection.

## Scores and an actual transport

For the unbalanced partition that reads $i$ and also reads $j$ when bit $i$ is zero, use
$$
P_{i;j}=b_i+\frac1{\sqrt2}\begin{cases}b_j& b_i<0,\\ z_i&b_i>0,\end{cases}
$$
where $z_i$ is an independent scalar of the same law as the bit list. For the singleton marking both bits positive, put $\alpha=\mathbb E[b\,1_{b>0}]$, $c_0=-4\alpha/3$, and set $M_{ij}=b_i+b_j$ when both are positive and $c_0$ otherwise. Write $s=H_{\rm bin}(1/4)$. Its variance is $v=h/2+(10/3)\alpha^2$, which exceeds $s$ for sufficiently fine lists. Use
$$
U_{ij}=\frac{s}{v}M_{ij}+\xi_{ij},
\qquad \operatorname{Var}(\xi_{ij})=s-s^2/v
$$
with independent centered scalar registers $\xi_{ij}$ of identical laws, tending to the indicated Gaussian law.

Let $\tau$ swap the complete level indices at sites 2 and 3 only when bit 1 is positive. Also exchange the private $12$ and $13$ refill registers, on every block. This is a permutation of the literal integral coordinates, inducing the controlled permutation on the sixteen words. It fixes $P_{1;2}$, the parity flag of edge 23, and the spectator marks $P_{1;4},U_{14}$. It carries $U_{13}$ to $U_{12}$. It also carries the nonlinear balanced read
$$
T=\begin{cases}b_2&b_1<0,\\ b_3&b_1>0\end{cases}
$$
to the original bit-2 flag. In particular this transport relates an actual nonlinear word partition to a specified original flag. Cycling sites 2,3,4 and the corresponding scalar registers gives a literal cycle of order three. The analogous controlled swap with anchor 3 carries $U_{13}$ to $U_{34}$ while fixing $P_{3;4}$ and parity on edge 14; this does not assert arbitrary compositions of the nonlinear swaps.

## Arithmetic and the real estimate on the selected diagrams

Fix anchor level, scalar variables, spectator bit 4 and the actual center of edge 23. In the negative anchor region $U_{13}$ is constant on that edge and $P_{1;2},T$ are increasing in bit 2. In the positive region $P_{1;2}$ is constant and $U_{13},T$ are nondecreasing in bit 3. The positive-quarter jump is upward. The two spectator marks are constant on these sections. Thus all cuts of the displayed marks split in one of the integral bit-and-parity bases just described. This includes a genuinely unbalanced observation in each matching, not a pairwise comparison of separate lattices. It does not include both $U_{12}$ and $U_{13}$ on the same positive-anchor section; the target contains the transported flags. Nor does it include both the upper cuts of a bit and its literal complementary lower cuts in this same splitting. The private $z_i$ is independent of the incident parity flag; identifying it with that parity would change the comparison.

For any fixed integral scalar matrix $B$ whose columns act on the displayed cuts, each coordinate in this basis sees the same scalar matrix with inactive columns deleted, say $B_I$. The fixed-depth image length is the average, over those coordinates, of
$$
\sum_{d\text{ nonzero Smith factor of }B_I}(a-\operatorname{ord}_p d)_+
$$
at modulus $p^a$. The primes involved in the index are confined to the finitely many $B_I$. For each fixed $B$ the total log index is bounded by the maximum of the log indices for these submatrices; even allowing different thresholds at different primes gives the sum of their finitely supported primewise maxima. Comparison of individual cuts with limiting laws is by convergent empirical lists at continuity thresholds, or by keeping an exact constant step. The physical permutation transports the same scalar maps, not matrices selected with new column labels after the fact.

Use the Euclidean metric on the original word and private-coordinate basis. The physical transport is an isometry. The splitting bases differ from this basis on each reverse pair by an elementary shear of coefficient one or a coordinate permutation. The norm and inverse norm are therefore at most the golden ratio. For a rank-$r$ lattice the log covolume changes by at most $r$ times the log of this constant; the quotient norms obey the same comparison. The coordinate model gives fixed covolumes for the finitely many $B_I$, so the distortion remains bounded after normalization. This is a same-object finite-real bound for the displayed scalar rows, not a functorial degree for every marked expression.

## Which original laws are not retained

The variances of the two types of scores are $3h/2$ and $s$. For $L=b_i+b_j$, $M_{ij}$ is the conditional mean of $L$ when both scores are positive and only the fact of the complement is observed otherwise. Thus $\mathbb E[M_{ij}L]=v$ and by symmetry $\operatorname{Cov}(U_{ij},b_i)=\operatorname{Cov}(U_{ij},b_j)=s/2$. For the crossed comparison $\operatorname{Cov}(U_{13},P_{1;2})=\operatorname{Cov}(U_{13},P_{3;4})=s/2$, so the sum of the two comparison terms has covariance $s$. This is the compatible value in the [merged-quarter test](quarter-product-obstruction.md), rather than the frozen incompatible value.

But $M_{ij}$ has an atom of mass $3/4$, so the limiting $U_{ij}$ obtained by adding independent Gaussian refill is not Gaussian: dividing its characteristic function by the nonvanishing Gaussian refill characteristic function would otherwise make $M_{ij}$ Gaussian. Also, for the literal discrete score $D_{12}=b_1+b_2$,
$$
\operatorname{Cov}(P_{1;2},D_{12})=h+\frac{h}{2\sqrt2}<3h/2.
$$
This loses even that original comparable covariance. The parity construction also gives an exact rank difference: at zero its top lies in the sum of the two literal bit tops on every reverse pair. The three-cut sum therefore has rank $3/4$ at every even symmetric grid, with unit Smith factors, not the original CP120-S value $5/6$. Correct pair histograms do not remove this difference. Thus covariance agreement on the crossed row cannot substitute for the original within-description laws. One must change the construction or prove why revised laws recover the intended comparisons. No full mixed rank law, arbitrary relabeling identity, original Gaussian score system or Frobenius realization follows.

The [finite checks](../../computations/check_sixteen_letter_controlled_transport.js) verify the sixteen-word permutations, empirical histograms, and a sample with Smith factors $(1,6)$. The arithmetic, real bound and failed Gaussian law follow from the preceding proofs.

## A quantitative obstruction to repairing only the local split score

Keep independent $b_1,b_2,b_3\sim N(0,h)$, the actual controlled swap, and an edge-local scalar score $P$ depending on $(b_1,b_2)$ and private data. Assume $b_3$ has conditional mean zero given all those data, not merely that it is marginally independent of a private register. Assume the swap preserves the entire thresholded $P$ flag with its threshold labels and its positive anchor region, so that the joint scalar law on this region is carried to the corresponding law with $b_2,b_3$ exchanged. This holds for literal invariant scalar scores and also when a stage comparison preserves all these joint threshold ranks. Fix $\mathbb E P=0$, $\operatorname{Var}P=3h/2$ and $\operatorname{Cov}(P,b_1)=h$.

Then $\mathbb E[P\,b_2\,1_{b_1>0}]=\mathbb E[P\,b_3\,1_{b_1>0}]=0$. Set $D=b_1+b_2$ and $P_* = b_1+1_{b_1<0}b_2$. With $\delta=3h/2-\operatorname{Cov}(P,D)$, the exact identity
$$
\mathbb E(P-P_*)^2=2\delta
$$
follows by expanding the square: both residuals after subtracting $b_1$ have squared norm $h/2$, and their scalar product is $\operatorname{Cov}(P,b_2)$. In particular the required comparable covariance $\delta=0$ forces $P=P_*$ almost surely. This score gives an actual invariant word-level flag and the exact covariance, but $\Pr(P_*>0)=5/8$, not $1/2$: the additional region $b_1<0,\ b_1+b_2>0$ has probability $1/8$ by angular symmetry.

There is even a positive gap for Gaussian $P$. For $x>0$,
$$
\Pr(0<P_*<x)\le \Pr(0<b_1<x)+\Pr(0<b_1+b_2<x)\le x/\sqrt h
$$
by the two Gaussian density bounds. A centered Gaussian $P$ has $\Pr(P>0)=1/2$. For the 1-Lipschitz function $f(x)=\min(x_+,t)$ with $t=\sqrt h/8$,
$$
\mathbb E f(P_*)-\mathbb E f(P)
\ge t/8-\frac{t^2}{2\sqrt h}=\sqrt h/128.
$$
Cauchy–Schwarz and the identity above give $\delta\ge h/32768$. Thus adjusting a genuinely independent edge-local scalar register cannot approach all of these conditions simultaneously. This is a restriction on the stated scalar realization, not on all noncommuting integral models. For instance, allowing $P$ to depend on the spectator score $b_3$ permits the Gaussian expression $b_1+(b_2+\operatorname{sgn}(b_1)b_3)/2$ with the required comparable covariance and exact controlled invariance. But it is not independent of that spectator, since $\mathbb E[P^2b_3]=h\mathbb E|b_1|>0$, and on the branch-local $U_{13}$ constructed above it restores the incompatible mixed pairing $3s/4$. That does not repair the original product and transport requirements together.

### A bound when the positive branch may read the other bit through the center

A little more remains impossible even if the positive branch is not edge-local. In this paragraph scale the bit variance to one and write $s=H_{\rm bin}(1/4)/\log2$. Keep the constructed $U=\kappa M+\xi_{13}$, with $\kappa=s/v$, independent refill variance $v_\xi=s-s^2/v$, and the prescribed swap of $\xi_{12},\xi_{13}$. Put $(a,b,c)=(b_1,b_2,b_3)$ in these units and $C=b+c$. Allow the centered split score $P$ to have arbitrary conditional residual $R=P-a$ on the negative branch, and on the positive branch to depend on $a,C$ and private slots independent of the bit coordinates. It may depend on the very refill registers used in $U$. Require the original jointly Gaussian pair $(P,a)$, so $\mathbb E[R\mid a]=0$ and $\mathbb E[R^2\mid a]=1/2$. Impose invariance under the actual controlled swap, including the private-slot exchange.

We cannot simultaneously have $\operatorname{Cov}(P,a+b)=3/2$ and $\operatorname{Cov}(P,U)\le s/2$. Here is an explicit bound. Set $F=(\xi_{12}+\xi_{13})/2$. In expectations against $R$, the $b$ test becomes $l_-=b$ on the negative branch and $l_+=C/2$ on the positive branch. The $U$ test, after dropping its conditional mean in $a$, becomes
$$
\chi_-=F,\qquad
\chi_+=\kappa(\Psi_a(C)-\mathbb E[\Psi_a(C)\mid a])+F,\qquad
\Psi_a(C)=\mathbb E[M\mid a,C].
$$
The first replacement uses center measurability on the positive branch. The second uses symmetry of $R$ under the actual swap and independence of the private variables from the bits. The condition on $\operatorname{Cov}(P,U)$ becomes $\mathbb E[R\chi]\le0$. On the negative branch $l_-$ and $F$ are uncorrelated. On the positive branch $\mathbb E[l_+\chi_+\mid a>0]=s/2$: the $cM$ moment comes entirely from that branch and $\mathbb E[cM]=v/2$. Thus Cauchy–Schwarz in each branch, with $t=4/5$, gives
$$
\mathbb E[Rb]\le
\frac{\sqrt{1+t^2v_\xi/2}+\sqrt{1/2-ts+t^2 q}}{2\sqrt2},
\qquad q=\kappa^2\mathbb E[\operatorname{Var}(\Psi_a(C)\mid a)\mid a>0]+v_\xi/2 .
$$

For the variance bound put $\alpha=1/\sqrt{2\pi}$, $c_0=-4\alpha/3$ and $d=a-c_0$ on $a>0$. The function of a standard Gaussian $g$ in $M$ is $c_0+(d+g)1_{g>0}$. Its first two nonconstant orthonormal Hermite coefficients are $1/2+\alpha d$ and $\alpha/\sqrt2$. Conditional expectation on $C/\sqrt2$ multiplies the coefficient of order $j$ by $2^{-j/2}$, by the Gaussian generating function. Consequently, writing $A=\alpha^2$, the mean conditional variance is at most
$$
\frac{3}{16}+\frac{317}{144}A+\frac83 A^2<0.606.
$$
Indeed, the bound is three eighths of the mean square of the first coefficient, plus one eighth of the sum of the mean original variance and the square of the second coefficient; these means are $1/4+(13/3)A+(64/9)A^2$ and $3/4+(37/9)A$. Using $157/50<\pi<22/7$ and $477/588<s<43/53$ gives $v_\xi<0.173$, $\kappa^2<0.621$, and the numerator of the Cauchy bound is less than $1.413<\sqrt2$. The entropy brackets follow from $2^{84}<3^{53}$ and $3^{147}<2^{233}$. Hence $\mathbb E[Rb]<1/2$, contrary to the required comparable covariance. This excludes the center-dependent repair **with the fixed refill construction for $U$**; changing $U$, using additional bit dependence not determined by the center, or using a genuinely noncommuting realization is outside this calculation.

The [symmetric refill construction](sixteen-letter-symmetric-refill.md) goes beyond center measurability and recovers the selected comparable and crossed covariances with a rigorous finite-bin estimate. It still fails the full Gaussian law of the comparable pair and disjoint-factor independence; it is not a solution of the original calibration.

## Independence cannot be restored by a different scalar quarter score

A stronger scalar obstruction no longer fixes $U$, imposes edge locality, or restricts the positive branch to the pair's center. Keep the actual bit scores $a,b,c$ of sites 1,2,3 in variance-one units. Suppose a scalar score $P$ has the original jointly Gaussian pair with $a$, so $R=P-a$ has conditional mean zero and variance $1/2$. Suppose the actual controlled transport preserves the positive anchor branch and carries the joint $P,b$ threshold laws there to those of $P,c$. In particular the two positive-branch moments
$$
t=\mathbb E[Rb\,1_{a>0}]=\mathbb E[Rc\,1_{a>0}]
$$
are equal. Retaining $\operatorname{Cov}(P,a+b)=3/2$ gives $\mathbb E[Rb]=1/2$. If $P$ is independent of the physically disjoint bit $c$, then $\mathbb E[Rc]=0$.

On the negative branch the two orthogonal tests $b1_{a<0},c1_{a<0}$ each have squared norm $1/2$, and the residual on that branch has squared norm $1/4$. Bessel's inequality gives
$$
(1/2-t)^2+t^2\le 1/8.
$$
This forces $t=1/4$ and equality. On the positive branch the analogous inequality is also an equality. Thus the only possible scalar score with the stated covariances is
$$
P_*=a+\frac{b+\operatorname{sgn}(a)c}{2}.
$$
It is invariant under the controlled exchange and has the required scalar Gaussian comparable pairs, but $\mathbb E[P_*^2c]=\mathbb E|a|>0$. It is **uncorrelated** with $c$, not independent of it. Consequently the original comparable laws, the controlled transport and disjoint-factor independence cannot all hold in this scalar realization, regardless of how the quarter score is chosen. The proof uses the actual transported branch and threshold data; agreement at one threshold is not enough. The next result extends it to noncommuting primitive flags for the fixed diagonal transport with both signed spectator comparisons. In the previous fixed quarter model this unique zero-spectator-covariance score also gives the incompatible crossed covariance $3s/4$.

## The diagonal controlled swap also obstructs noncommuting flags

The preceding scalar contradiction extends to arbitrary primitive split flags on the **fixed literal bit carrier**, under a stronger, explicitly signed transport hypothesis. Use variance-one scores $a,b,c$. At each finite stage the three literal bit flags are diagonal in the original product basis. Their joint empirical law tends, with second moments, to three independent standard Gaussians. The controlled involution $\tau$ fixes each $a$-level, and carries the actual complementary projectors of the $c$-flag to those of $c$ on $a<0$ and of $b$ on $a>0$. There is no assumption that the nested primitive $P$-cuts share a basis with the bits. Require that $\tau$ carry each $P$-cut to itself.

Interpret a joint law of two flags by the normalized ranks of intersections of their upper cuts. Assume the prescribed Gaussian $(P,a)$ pair law, with conditional mean $a$ and conditional variance $1/2$, and independence of $(P,c)$. Also require the signed comparison with the **actual** complementary $c$-cuts, in the form $\operatorname{Cov}(P,-c)\to0$. Pair laws and covariances here use the same normalized rank convention with second-moment convergence of marginals. Weak convergence without second-moment control is not enough. The claimed obstruction is that the original comparable covariance $\operatorname{Cov}(P,a+b)\to3/2$ cannot also hold.

**Reduce to cuts that split along coarse spectator bins.** Write $E=P_t$, let $C_s$ denote the literal upper $c$-cut at level $s$, and $C_s^-$ its complementary lower cut. Put
\[
 e_t(s)=r(E)-r(E\cap C_s)-r(E\cap C_s^-)\ \ge0 .
\]
This is the rank of the upper projector on $E$ modulo $E$. By the layer-cake covariance identity, the integral of $e_t(s)$ is $-\operatorname{Cov}(P,c)-\operatorname{Cov}(P,-c)$. Endpoints at score atoms do not affect the integral. The signed hypotheses force this integral to vanish in the limit. At every fixed continuity threshold, the defect itself tends to zero: changing $t$ or $s$ changes the defect by at most three times the corresponding marginal rank jumps. A positive defect at a continuity threshold would therefore give a rectangle of positive integral. This is the step that would fail if only the upper cuts of $c$ were compared.

Choose $K$ coarse equiprobable bins for the Gaussian limit of $c$. Let $\pi_j$ be the actual diagonal bin projectors and $\rho_j=\tau\pi_j\tau^{-1}$. They all commute because of the stated controlled projector transport. Each $\pi_j$ is a difference of two upper projectors, so its rank from $E$ modulo $E$ tends to zero at each selected cut $t$. This is also true of $\rho_j$ by the invariance of $E$. The rank of $\pi_j\rho_k$ from $E$ modulo $E$ is at most the sum of those two ranks: split $\rho_k(E)$ into its intersection with $E$ and a complement. Therefore replacing $E$ by $\bigoplus_{j,k}(E\cap\operatorname{im}(\pi_j\rho_k))$ loses a vanishing normalized rank for fixed $K$ and any fixed finite list of thresholds. The replacement is nested and invariant. On $a<0$ only diagonal pairs of bins occur. On $a>0$ remove these diagonal pairs; the ambient rank removed tends to $1/(2K)$ by the independent product law of $a,b,c$. The remaining cuts split by anchor sign, by the $c$-bin, and on the positive branch also by the $b$-bin. The positive branch is still carried by $\tau$.

**Bound the covariance by an actual scalar distribution.** Order the original product basis by decreasing $a$, and let $V_i$ be the span of its first $i$ rows. At a cut $E$ the increments $\dim(E\cap V_i)-\dim(E\cap V_{i-1})$ are zero or one and are monotone in the cut. For a finite grid of nested cuts they define a scalar score $z$ on each row. Its marginal is the flag marginal, and its joint distribution with $a$ is exact, because every $a$-cut is a prefix. For any diagonal subset of rows, its intersection rank with $E$ is no larger than the sum of the increments over those rows: the corresponding successive quotients inject into the full prefix quotients. Thus the scalar covariance with $a+b$ bounds the flag covariance from above. Where $E$ splits by spectator bins, summing increments on each bin gives its exact restricted rank, and the positive-branch joint rank distributions are carried by $\tau$.

For precision, make this construction with clipped scores and a finite threshold grid. A rank loss $\varepsilon$ changes an intersection with any fixed bit cut by at most $\varepsilon$, hence its clipped layer-cake covariance by at most a constant times $\varepsilon$. Approximation of test scores by the bin scores costs at most their $L^2$ error times the bounded marginal $L^2$ norm of $z$. Take the finite-stage limit for fixed clipping, mesh and bins, then $K\to\infty$, refine the grid and remove the clipping by second-moment convergence. Equivalently take a diagonal sequence and extract a weak limit of the scalar joint distributions, whose second moments are uniformly integrable. The result is a scalar law $(z,a,b,c)$ with the prescribed $(z,a)$ pair law, independent $(z,c)$, and equal positive-branch moments of $z$ with $b$ and $c$. The flag covariance target would give $\mathbb E[(z-a)b]\ge1/2$.

Now apply the preceding scalar argument with $R=z-a$. If the two positive moments of $R$ equal $u$ and $\mathbb E[Rb]=w$, Bessel on the negative branch gives $(w-u)^2+u^2\le1/8$, hence $w\le1/2$. Equality forces $u=1/4$ and then forces $z=a+(b+\operatorname{sgn}(a)c)/2$ on both branches. That score violates the independent $(z,c)$ law. This proves the claimed obstruction without diagonalizing any original $P$-cut.

The assumption on transported projectors is substantive. A unimodular shear within a fixed positive physical word block can add a higher-level row to a lower-level row, increasing both swapped bit scores and leaving the literal upper flags in place. Conjugating $\tau$ by such a shear preserves the Boolean action but need not carry the original complementary fine projectors to the same literal projectors. For instance, shear one row $x$ to $x+y$ and leave its separately swapped partner $x'$, as well as $y$ and its swapped partner $y'$, unchanged. The conjugate sends $x$ to $x'-y'$, which meets two different spectator levels. This is not a calibrated replacement transport. The next section shows that merely changing the carried lower flags is not enough.

## Preserving the upper transports already suffices

The preceding obstruction does not require the controlled involution to carry the fine lower projectors to literal lower projectors. Keep the same native marginal, signed spectator, and covariance hypotheses, but only suppose that the involution preserves the anchor filtration and the $P$-cuts, and that on the positive anchor it carries the literal **upper** $b$-cuts to the literal upper $c$-cuts at the same levels. It may carry the lower cuts to genuinely different subspaces. The claimed combination of native laws is still impossible. The transport hypotheses may also hold with errors tending to zero in normalized subspace distance at all selected continuity levels.

For a finite stage, pass each $P$-cut to its associated graded for the actual anchor filtration. The literal $a,b,c,a+b$ cuts split along the anchor levels. If $E$ is a $P$-cut and $J$ is any such diagonal cut, the associated graded of $E\cap J$ embeds in $(\operatorname{gr}_a E)\cap J$, so the intersection rank cannot decrease. The $a$-pair ranks are unchanged because the anchor cuts themselves are prefixes. For a literal $c$-cut and its complementary lower cut, the *sum* of the two gains is at most the original defect $e_t(s)$; the two graded intersections are disjoint and lie in $\operatorname{gr}_a E$. Therefore the signed spectator hypothesis still makes both gains tend to zero on every continuity grid. The graded flag has the original limiting $(P,c)$ pair law, its signed splitting defects tend to zero, and its covariance with $a+b$ is at least the original one in the limit.

The involution induces a map on the associated graded and carries the original graded upper $b$-cuts to the graded upper $c$-cuts on the positive branch. No assertion about their complementary projectors is needed. Small errors in the transport do not change this assertion in the limiting rank laws: passage to associated graded does not increase subspace distance, since the graded intersection contains the associated graded of the original intersection. Thus the positive-branch covariances of the graded $P$ with $b$ and $c$ agree in the limit. These statements use the induced map from the actual physical transport, not a map chosen independently at each level.

Now split each graded $P$-cut along finitely many coarse bins of the original $c$-flag by taking its intersections with those bins and summing. The loss of rank is bounded by the sum of the bin-projector ranks modulo the cut, which tends to zero by the signed defects. No transported projector is involved in this split. In every exact anchor level and coarse $c$-bin, order the basis rows by decreasing $b$. Read the cut's scalar scores from the zero-or-one prefix rank increments, as above. This time the resulting scalar score $z$ has **exact** pair ranks with $b$ inside each block since every upper $b$-cut is a prefix there. It also reproduces the $a$-pair ranks and the coarse $c$-pair ranks. Refining the spectator bins and the threshold grid and removing clipping, with the same second-moment argument as before, yields a scalar limit with the prescribed $(z,a)$ pair law, independence of $z,c$, and equal positive-branch moments against $b,c$. On the anchor grading, the scalar row identity $a+b$ gives the limit inequality $\mathbb E[(z-a)b]\ge1/2$ from the required covariance. The previous branchwise Bessel argument forces $z=a+(b+\operatorname{sgn}(a)c)/2$, which contradicts spectator independence. Thus changing only the carried lower flags does not escape the obstruction.

For a concrete distinction between the two transport hypotheses, take four positive-word rows $x,x',y,y'$ at a fixed positive anchor level with $(b,c)$-levels $(1,3),(3,1),(5,7),(7,5)$. Let $\tau_0$ exchange primed partners and let the unit shear $S$ send $x$ to $x+y$ and fix the other rows. It preserves all the upper $a,b,c,a+b$ cuts and all cuts of the displayed candidate $a+(b+c)/2$. The conjugate $S\tau_0 S^{-1}$ carries the actual upper $b,c$-cuts to each other. At threshold $4$ its transport of the lower $b$-cut is the span of $x'-y',x+y$, not the literal lower $c$-cut spanned by $x',x$. The difference of the transported and literal projectors has rank two on these four rows, with unit nonzero Smith entries. This fixture can be repeated on equally populated, separated positive level bins, giving a positive normalized difference while preserving the upper-cut transport. It is an escape from diagonal-projector transport, but **not** from the theorem in this section. The candidate score still fails true spectator independence.

The stronger obstruction is still scoped to the literal anchor and sum, the physical upper-cut exchange stated here, and the original signed spectator law. A comparison that proves recovery of the original laws without that exchange, or changes the auxiliary source and target while retaining the intended consequences, is not excluded.

### A quantitative gap

Under the same hypotheses, the upper limit of the comparable covariance is at most $3/2-1/200$ in variance-one units. To see this, take a subsequence realizing the covariance's upper limit and use the scalar reduction above. Write $R=z-a$, $w=\mathbb E[Rb]$, $u=\mathbb E[Rb\,1_{a>0}]=\mathbb E[Rc\,1_{a>0}]$, and $\delta=1/2-w$. The flag covariance is at most $1+w$. Negative-branch Bessel gives
\[
 |u-w/2|\le \tfrac14\sqrt{1-4w^2}.
\]
Putting $z_*=a+(b+\operatorname{sgn}(a)c)/2$ and using $\mathbb E[Rc]=0$, the two residual norms and their inner product give
\[
  \|z-z_*\|_2^2=1-w-2u\le 2\delta+\sqrt{\delta}.
\]
On the other hand, independence gives $\mathbb E[z^2c]=0$ and $\mathbb E[z^2c^2]=3/2$, while direct Gaussian moments give $\mathbb E[z_*^2c]=\sqrt{2/\pi}$ and $\mathbb E[z_*^2c^2]=2$. Cauchy–Schwarz applied to $(z-z_*)(z+z_*)c$ thus gives $\|z-z_*\|_2^2\ge 2/(7\pi)$. If $\delta\le1/200$, the upper bound is at most $1/100+1/(10\sqrt2)<1/11<2/(7\pi)$, a contradiction. All moments in this last step are of the scalar limit with the prescribed Gaussian marginals; there is no assumption of third-moment convergence for the original noncommuting flags.

## Boolean transport alone admits a different construction

There is a complementary example showing why the upper-cut hypothesis cannot be replaced by the action on the sixteen letters. It keeps the comparable covariance, the Gaussian $(P,a)$ pair and the original signed spectator independence, but does **not** carry the fine upper score cuts and does not have a Gaussian $(P,a+b)$ pair.

Let $a,b,c,Z$ be independent standard Gaussians, let $H=|b|$ with cumulative distribution $F_H$, and set $g(H)=\Phi^{-1}(F_H(H))$. Let $M=\mathbb E[Hg(H)]$. If $X$ is standard normal, $H=f(X)$ in the monotone coupling, with $f(x)=\Phi^{-1}((1+\Phi(x))/2)$. Integration by parts gives $M=\mathbb E[f'(X)]$; the derivative is at least $1/2$ on $x\ge0$, and at least $e^{-x^2/2}/2$ on $x<0$. Thus $M\ge1/4+1/(4\sqrt2)>\sqrt2-1$. Choose a private switch with probability $\theta=(\sqrt2-1)/M$. On the negative anchor let $R=b$. On the positive anchor let $R=\operatorname{sgn}(b)g(|b|)$ when the switch is on and $R=Z$ otherwise. Then $P=a+R/\sqrt2$ has the prescribed Gaussian $(P,a)$ pair; it and its actual signed spectator tests are independent of $c$. On the positive branch the covariance of $R$ with $b$ is $\theta M$ and on the negative branch it is 1, so $\operatorname{Cov}(P,a+b)=3/2$.

For a common finite stage use symmetric even mean-quantile lists normalized to variance one. In the switched stratum duplicate each absolute $b$-level using one extra bit; the resulting ordered positions carry the full symmetric normal list $g_n$ in order. Reflection of these positions sends $g_n$ to $-g_n$. On a positive anchor swap the two **signs** at sites $b,c$, retaining the absolute $c$-level. If the switch is on and the signs differ, reflect the absolute $b$-level and its extra bit; otherwise leave those positions fixed. The resulting permutation is an involution, preserves $P$, and has the correct Boolean action. On the negative branch it is the identity. Take rational switch probabilities $\theta_n\to\theta$; with $M_n$ the finite covariance of $|b|$ and $g_n$, multiplying the residual by $(1+\theta_n M_n)^{-1}$ makes the comparable covariance exact at the finite stages. Mean-quantile convergence in $L^2$ gives the claimed limiting laws.

The permutation can be conjugated by a unit shear increasing an absolute $b$-level within the $a>0,b>0,c<0$ word cell and within the unswitched stratum, at fixed $a,c,Z$. This preserves the $P$-cuts and the literal upper $b,c,a+b$ cuts, but the conjugate is genuinely non-permutational: on the sheared row its image acquires its partner's higher row in the other physical word cell. Its lower cuts must be carried by that conjugate, not reset. This does not restore the fine upper exchange. In addition the limiting $\mathbb E[P(a+b)^2]=(2-2\sqrt2)/\sqrt{2\pi}\ne0$, so the comparable pair with $a+b$ is not jointly Gaussian. No unbalanced quarter-score or full relabeling comparison follows.

A [Gaussian tail obstruction](../astra63/G-011-boolean-gaussian-tail.md) shows that the Boolean example cannot recover the missing full Gaussian pair with the literal sum, even without any fine upper or signed spectator transport hypothesis.
