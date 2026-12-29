# Arbitrarily weighted finite source copies preserve the named law

**G2880.** In any model satisfying the pinned Gaussian-model interface, a finite family of disjoint named copies of the same profile, with nonnegative weights of squared sum one, has exactly the original scalar step law. On a common coefficient frame, applying the same weights and copy placements to any finite collection of profiles also preserves every pairwise distance of their filtrations. A single finite matching permutation at each stage works for the whole collection. This is not a finite \(n\)-ary symmetry claim or an ordinary independent scalar convolution.

## 1. What the source supplies

A source coefficient frame has finitely supported signed coefficients \(\xi\) at sites \((q,l)\), where \(q\) is the site alphabet size. [Global binary rotation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Copies.lean#L240-L305) puts each site into two disjoint copies with nonnegative weights \((\sqrt{1-t},\sqrt t)\) for \(0\le t\le1\); it duplicates the **whole** profile, not a branch picked by the user. A [Gaussian model](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Basic.lean#L66-L87) makes the resulting named action equivariant on filtrations, positively homogeneous, and additive by cone sum on a common coefficient frame. [The symmetries act by isometric embeddings of filtrations](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Laws.lean#L32-L56), preserving the dimension of each step by their valued rank-module action. In particular every actual binary rotation preserves the full scalar law.

A finite alphabet-preserving injection between site sets extends to a local site permutation: extend the finite partial bijection on each alphabet separately to the union of its domain and range, and fix all remaining sites. The [source implementation of finite site permutations](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Copies.lean#L125-L155) realizes such a relabelling on the sample space. Two profiles with disjoint supports in a common frame can be moved by one such permutation to opposite copies of the site space; then [the source copy orthogonality theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Rotation.lean#L89-L122) gives zero cone inner product. This argument also applies to the sum of any subset of a disjoint list against the remaining profile. Thus the squared norm of the filtration of a sum of disjoint weighted blocks is the sum of their squared norms, using [the norm of a cone sum](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Basic.lean#L226-L235). We do not assume bilinearity of the cone inner product.

For finitely many vectors \(\xi_\alpha\) in one common frame choose one finite union \(D\) of their supports. Use the same alphabet-preserving injections \(j_i:D\to\operatorname{Sites}\), with pairwise disjoint images, and the same weights \(a_i\ge0\), \(\sum_i a_i^2=1\), to form
\[
  \eta_\alpha=\sum_i a_i(j_i)_*\xi_\alpha.
\]
Ignore zero weights. For a single profile \(x=g\cdot\operatorname{ofCoeffs}\xi\), the same conclusion applies to its literal disjoint copies: take \(D\) also to contain the finite support of \(g\), and realize the copies of \(g\) simultaneously on the separate blocks, with identity elsewhere. This is one local permutation, as in the [source copying of local permutations](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Copies.lean#L175-L205). A common frame transform, when used, can likewise be copied on all blocks. The proof below treats the coefficient vectors themselves.

## 2. A matching built only from allowed binary rotations

Set \(w_i=a_i^2>0\), \(t_i=w_i/(1+w_i)\). Choose an integer \(m\ge1\). Apply the **same, whole-profile** sequence of rotations to \(\xi_\alpha\) and to \(\eta_\alpha\): for each \(i\), repeat the rotation at \((\sqrt{1-t_i},\sqrt{t_i})\) exactly \(m\) times in a fixed order. The descendants of distinct original sites and distinct binary words in each comparator are disjoint: at a fixed alphabet \(q\), after \(r\) rotations their site indices have the form \(2^r l+d\), \(0\le d<2^r\), with unique quotient \(l\) and remainder word \(d\). There may be coincidences *between* comparators, which do not matter.

Group words by the vector \(\mathbf k=(k_1,\ldots,k_N)\) of counts of 1 in the \(N\) rotation groups. Each such block multiplies \(\xi_\alpha\) by \(\sqrt{p_{\mathbf k}}\), where
\[
 p_{\mathbf k}=\prod_i (1-t_i)^{m-k_i}t_i^{k_i},
 \qquad B_{\mathbf k}=\prod_i\binom m{k_i}.
\]
The factor formula for \(p\) can be used algebraically on all integer indices; \(B\) is zero outside the cube \([0,m]^N\). Since \(p_{\mathbf k+\mathbf e_i}=w_i p_{\mathbf k}\), the rotated weighted comparator has \(\sum_i B_{\mathbf k-\mathbf e_i}\) blocks at the same factor \(\sqrt{p_{\mathbf k}}\), indexed by the initial copy and its word. Label groups by these indices even when factors for different groups coincide.

For each group, match as many blocks as possible. Match **whole** copies of \(D\) by original site, not separate coefficients. Send every unmatched block on the weighted side to fresh sites disjoint from all rotated base blocks. This is one finite alphabet-preserving partial injection from weighted-site labels to target labels, hence extends to a finite local permutation even when the domain meets the range. It is independent of \(\alpha\). Its action makes the two comparators share exactly the matched blocks, with remaining coefficient blocks disjoint within each remainder.

The unmatched total squared weight on either side is
\[
 \delta_m=\operatorname{TV}\Big(P,\sum_i w_i P(\,\cdot-\mathbf e_i)\Big)
 \le\sum_i w_i \operatorname{TV}(\operatorname{Bin}(m,t_i),\operatorname{Bin}(m,t_i)+1),
\]
where \(P(\mathbf k)=p_{\mathbf k}B_{\mathbf k}\). Details: the shifted mass from arm \(i\) is \(p_{\mathbf k}B_{\mathbf k-\mathbf e_i}=w_iP(\mathbf k-\mathbf e_i)\); all other coordinates retain their original marginal and factor independently in the formula for \(P\). The adjacent-shift TV for a binomial equals its maximum single value because the probabilities first increase and then decrease; it tends to zero as \(m\to\infty\) for each fixed \(t_i\in(0,1)\), for instance by Stirling's bound at the mode. Consequently \(\delta_m\to0\). The parameters \(t_i\) are squared **coefficient weights**, not changes of the uniform site probabilities.

## 3. Exact consequence from approximate alignment

For each \(\alpha\), each remainder has filtration norm \(\sqrt{\delta_m}\,\|F(\xi_\alpha)\|\), by disjoint-copy orthogonality and positive homogeneity. The common matched part is a common cone summand, and [adding a common summand contracts distance](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Basic.lean#L292-L305). Thus the distance between the rotated base and the rotated-then-rematched weighted comparator is at most \(2\sqrt{\delta_m}\,\|F(\xi_\alpha)\|\).

The actions on the base family and on the weighted family are respectively common isometric embeddings. The triangle inequality and the preceding error bound therefore give, without taking any limit of the original profiles,
\[
 d(F(\xi_\alpha),F(\xi_\beta))=d(F(\eta_\alpha),F(\eta_\beta))
\]
for every \(\alpha,\beta\). Including the zero profile also preserves the norms and the cone-polarized pairings.

The scalar step law is determined by the call observables \(\mathbb E[(X-b)_+]=\operatorname{mean}(F\vee b)-b\), where \(b\) denotes the constant filtration and dimension is normalized to one. This identity follows by the [difference-of-means formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Basic.lean#L290-L300) and the threshold dimensions. Joining a common constant contracts distance by the [sorting inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Metric.lean#L364-L374); the mean is [pairing with the top indicator](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Metric.lean#L394-L397), which is [Lipschitz in the other argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Basic.lean#L327-L329). For any fixed \(b\), the two actions preserve their own step laws throughout, so their fixed call values must agree by the same error bound. Equality of calls for all \(b\) implies equality of survival probabilities at every threshold (use left derivatives for the inclusive convention). In particular no data at atoms is lost.

## Consequence for the CP397 test

At every fixed finite length, including the odd square lengths in [G2870](cp397-sign-tensor-aggregate.md), the **source** equal-copy profile has the original named source law, not automatically a central-limit convolution. A **native** scalar CLT alone therefore cannot match that named source observable unless the original source law is already the corresponding Gaussian. This argument neither asserts that the concrete source law is non-Gaussian nor identifies it as Gaussian. It does not construct an exact finite \(n\)-ary action, transport native raw caps or lattices, or establish an equality across independent source frames. The proof uses pinned Lean definitions and theorems; no new Lean formalization is claimed.

## Addendum: quantitative alignment and the finite-orbit obstruction

The matching used above can be bounded uniformly in the weight tuple for fixed number \(N\) of positive weights. For \(0<t<1\), ordinary finite Fourier inversion and
\[
 |1-t+te^{i\theta}|^m
 \le e^{-2mt(1-t)\sin^2(\theta/2)}
 \le e^{-2mt(1-t)\theta^2/\pi^2}\qquad(|\theta|\le\pi)
\]
give \(\max_k\Pr(\operatorname{Bin}(m,t)=k)\le\sqrt{\pi}/(2\sqrt{2mt(1-t)})\). The first inequality uses the squared modulus \(1-4t(1-t)\sin^2(\theta/2)\); the second uses the elementary chord bound for sine. With \(t_i=w_i/(1+w_i)\), the sum in the total-variation bound is at most \(\sqrt{\pi N/(2m)}\), since \(\sum_i\sqrt{w_i}(1+w_i)\le2\sqrt N\). The filtration alignment error above is therefore at most \(2\|F(\xi)\|(\pi N/(2m))^{1/4}\). This is an error after \(Nm\) global rotations and one matching; it is not a bound for a direct finite \(N\)-ary action.

In fact an explicit profile cannot be reached by any finite word in these literal generators. For a profile \(x\), let \(N_+(x)\) be the number of classes at all sufficiently small *positive* coefficient thresholds: it stabilizes for finitely supported coefficients by the [source site-partition definition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Basic.lean#L95-L145), and is invariant under every local permutation. A global binary rotation with two positive weights squares \(N_+\) because the two independent halves of the product sample then have the product partition at small positive threshold. A zero-weight endpoint leaves \(N_+\) unchanged, by the [exact partition formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Copies.lean#L280-L305). Starting at one positive binary site, the possible counts along any such finite word are \(2^{2^r}\), \(r\ge0\). Three disjoint positive binary copies have eight classes, which is not of this form. Their named scalar law still agrees with the original by the theorem. Thus equality of that law is strictly weaker than being reached by a finite forward word in local permutations and global binary rotations.
