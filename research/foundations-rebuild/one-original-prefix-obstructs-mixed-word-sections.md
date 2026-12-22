# One original prefix cut obstructs the growing two-band word witness

**AP-007.25y.2.** This is one part of the AP25Y source-filtration result family. It is an obstruction for retaining the actual AP25X witness (or a positive fraction of it), not a universal obstruction to other witnesses. The distinction between the primitive source, the split raw output, and a fresh solution is essential.

## 1. Preserve the two aggregate endpoint cuts, all-prime arithmetic and real comparison

Use the paired primitive section on \(A\boxtimes B\) and \(B\boxtimes A\) from [the AP25X certificate](a-two-word-section-across-opposite-tied-bands.md). Its pure \(AB\) words are \(HL,KH\), pure \(BA\) words \(MH,HK,KM\), and mixed words \(LL,LK,MM\) have graph pairs \((3,-1),(13,8813),(5,-9)\) in the two ordered patterns. Take \(N\) disjoint copies; order the \(2N\) original physical sites from the start as first sites \(1,\ldots,N\) and their corresponding second sites \(N+1,\ldots,2N\). Pair \(j\) with \(N+j\). Work on the actual disjoint products of the scalar supports in the same original signed frame, with the original named source for each ordered word. The physical swap acts within each pair, not by changing names.

For any sequence of named words, the total right and left scores are, respectively, sums of
\[
 X_{j,1}+X_{j,2}+t_i+t_k,\qquad
 Y_{j,1}+Y_{j,2}+2t-t_i-t_k
\]
for the corresponding pair name \(ik\). They are identical on every graph branch after the literal physical swaps. Consequently the same selected domains may be restricted by either endpoint, or by their intersection, without changing the graph map relative to that common primitive scalar restriction. The same holds for any subtotal over whole pairs. Neither statement says that the score of just one of the two physical sites is preserved.

Let \(E=A\boxtimes B\), after the physical identification of its two copies. Each of the \(8^N\) named tensor words initially carries the same scalar domain \(E^{\boxtimes N}\). On the whole paired product quotient the coefficient matrix is the tensor power of the actual AP25X integral matrix. The normalized determinant stays a unit over \(\mathbb{Z}\); at \(p=2,7\) the Smith exponent polynomial is \((2+4z+2z^2)^N\), so the raw depth-\(h\) charge per unit scalar rank is \(\sum_j [z^j](2+4z+2z^2)^N\min(h,j)\). No other prime contributes. This is the raw image of the same word maps, not a reconstruction from separate local rank data. Under separately clipped endpoint cuts the original witnesses remain valid, with the lengths in the selected primitive rational image obtained by weighting each word's exponent by its admitted rank; the whole-cell projected Smith lists are not being asserted for arbitrary different clips.

The tensor Euclidean metric is also unchanged. Tensor the one AP25X complementary-minor choice giving normalized determinant \(5649809\) on eight pure offers of distinct fixed word names. It is a single legal Cauchy–Binet term on the repeated paired product with arbitrary positive prices on the combined named words. After their price monomial is divided out, the term is
\[
 q^{2N8^N}(5649809^2)^{N8^{N-1}},\qquad q=14,
\]
while the square of the selected integral determinant times the squared product of its source graph covolumes is
\[
 q^{2N8^N}(82329286280)^{N8^{N-1}}.
\]
Thus the same real budget works throughout this actual sequence of tests. These statements concern the paired product quotient with its original unit nuisance rows, not a reconstructed unrelated whole flag.

## 2. One genuine primitive earlier source prefix

Choose positive \(c\) small enough that the physical intervals centred at \(X=-u+c\) and \(X=-u-c\) fit inside the two original AP25V bands. Restrict \(A,B\) to these right bands of the same half-width \(\eta<c/16\), with the same allowed positive left band. Both have positive scalar rank; their product and its reversal have equal rank by the disjoint-product law. This merely clips the existing original physical score and does not change any coefficient row or prime-depth map.

Let \(P\) be the actual prefix cut in the original order:
\[
 \sum_{j=1}^N (X_{j,1}+u)\ \ge\ 0.
\]
It is one affine test in the original signed frame on the first \(N\) physical sites, with the primitive disjoint opposite cut on a null-safe convention. It is independent of the source labels. All same-frame interval and sum constraints use the original primitive towers (see [AP5c](primitive-products-at-every-depth.md) and [AP11e](scalar-disintegration-from-residue-ranks.md)). The argument needs only strict bounds on the displayed physical product bands, in particular on the two extreme paths below; all inequalities have linear margins at fixed \(N\). No claim of a uniform prelimit approximation is needed.

In a given named tensor word let \(n_A\) count its two kinds of pure \(AB\) pair, and \(n_B\) its three kinds of pure \(BA\) pair. Call it typical if
\[
 n_A\le 3N/8,\qquad n_B\le 7N/16.
\]
Uniform counting over the \(8^N\) equally ranked named words and Hoeffding’s inequality show that the atypical fraction is at most \(e^{-N/32}+e^{-N/128}\). Indeed the expectations are \(N/4\) and \(3N/8\), and the deviations are \(N/8\), \(N/16\). This is only counting the ranks of the complete identical scalar domains; no independence after an arbitrary endpoint trim is assumed.

On a typical named word force all its mixed pairs to their \(AB\) branch. The resulting original path has \(N-n_B\) first sites in \(A\), hence every point of that path obeys
\[
 \sum(X_{j,1}+u)\ge c(N-2n_B)-N\eta\ge N(c/8-\eta)>0.
\]
Force all mixed pairs to their \(BA\) branch instead: the path has only \(n_A\) first sites in \(A\), so every point obeys
\[
 \sum(X_{j,1}+u)\le c(2n_A-N)+N\eta\le N(-c/4+\eta)<0.
\]
Each of these is a literal coefficient summand of that same selected tensor graph, not an available offer chosen after the cut. Its coefficient is a product of the original graph entries; it is nonzero and odd. The two paths therefore remain injective marked copies of the original shared scalar domain at **every ordinary dyadic depth**, with no division by a nonunit.

## 3. Exact consequence for the retained source

Let \(W\) be the original selected source and \(\pi_P\) the original prefix projection coming from the primitive complementary cuts, **before** the marked coefficient map. On a typical named word, both \(W\cap P\) and \(W\cap P^c\) vanish generically: the excluded extreme path is a nonzero multiple of the entire graph parameter. At \(2^h\) both intersections still vanish even if computed fresh, since that coefficient is a unit. In contrast the two endpoint aggregate restrictions are genuine primitive domain restrictions by §1, and the raw **output** of the whole graph already has both local Smith controls of AP25X. A split output does not imply a split source in its original marks.

Hence imposing this single additional original prefix by keeping the corresponding two pure source restrictions loses at least
\[
 1-e^{-N/32}-e^{-N/128}
\]
of the original selected rank, with the same normalized bound for length at every \(2^h\). This is also a sharp cost for repairing, rather than discarding, that witness. On a typical named word the two projected copies \(\pi_P W\) and \((1-\pi_P)W\) are split injective at \(2^h\), detected by their respective full extreme path coordinates. Their direct sum contains the original \(W\) diagonally, and its quotient is exactly one copy of the admitted scalar domain. The smallest prefix-projector-invariant enlargement of \(W\) is \(\pi_P W\oplus(1-\pi_P)W\). Thus the additional length normalized by the original full selected length is at least \(1-e^{-N/32}-e^{-N/128}\), and at most \(1\), at every dyadic depth. In particular closure under just one original prefix asymptotically doubles the selected rank and length.

Both extreme path arguments remain true on any joint endpoint rectangle admitted by a given word, as they are uniform on the original physical bands. For a trimmed section of rank at least \(\alpha_N>0\) times the complete selected rank, the total fraction that survives both pure restrictions is at most \((e^{-N/32}+e^{-N/128})/\alpha_N\). This does not grant a claim about a rectangle retaining only atypical labels, or about any replacement of \(W\) by a different selected witness.

As a separate exact check within this same family, impose all the original first-site band projectors \(1_{\{X_{j,1}>-u\}}\) instead of one macroscopic prefix. A named word with \(k\) mixed pairs has one graph parameter supported on all \(2^k\) marked paths; its raw projector closure is the direct sum of the actual coefficient multiples on those paths, not their saturation. This has rank inflation \((11/8)^N\) over all labels. At finite depth the exponent polynomial on these raw source projections is \((9+z+z^2)^N\) at \(3\), \((10+z)^N\) at \(5,7,13,1259\), and constant \(11^N\) at other primes, since \(8813=7\cdot1259\) and all other nontrivial graph entries are \(3,13,5,-9\). This supplementary comparison tracks actual marked source loss and must not be confused with the good output Smith law in §1.


## 4. Sharp threshold dependence for this same family

The centre/width restriction in §2 is unnecessary for describing the exact phase. Take any two genuine scalar bands \(A,B\) on their respective sides of the switch \(X=-u\), so every \(A\) coordinate is greater than every \(B\) coordinate. For any one original named tensor graph, its smallest and largest prefix sums are achieved by the two actual paths choosing every mixed pair \(BA\) and every mixed pair \(AB\). Call them \(S_N^-\) and \(S_N^+\). This follows pointwise because the other sites do not change, and each actual physical choice substitutes the retained \(B\) or \(A\) coordinate from the same paired scalar domain. The two extremes are actual affine sums in the original shared frame, not sums of independently optimized ranks.

For the primitive original prefix \(P_\tau=\{\sum_j(X_{j,1}+u)\ge N\tau\}\), the original graph intersection with \(P_\tau\) is precisely the scalar domain \(S_N^-\ge N\tau\), and its intersection with the opposite is precisely \(S_N^+<N\tau\). Unit evaluation of the corresponding extreme branch proves this literally on the same reductions at every \(2^h\); the complementary inclusions follow from the pointwise order of the actual affine cuts. On the defect region \(S_N^-<N\tau\le S_N^+\), each cut projection retains the entire unit extreme on its side. Thus the repair quotient at \(2^h\) is one copy of this primitive defect domain, and the exact normalized defect on the complete untrimmed paired section is
\[
 D_N(\tau)=\Pr(S_N^-<N\tau)-\Pr(S_N^+<N\tau).
\]
Here probabilities are normalized scalar ranks by the disjoint-product laws, counting each of the eight selected names with equal weight. The same formula with the admitted rank of each intersected cut applies before normalization under general endpoint trimming; the ensuing unconditional asymptotics below refer only to the whole paired section.

Let \(\mu_A,\mu_B\) be the actual conditional scalar laws of \(X+u\) on \(A,B\). For each pair the marginal law of the minimum contribution is \(\mu_-=\tfrac14\mu_A+\tfrac34\mu_B\), and that of the maximum is \(\mu_+=\tfrac58\mu_A+\tfrac38\mu_B\), as respectively two and five of the eight original names take an \(A\) site in these extreme paths. The original copies are disjoint, so either sum has the corresponding independent convolution law. Write \(m_\pm,\sigma_\pm^2\) for the means and variances, with \(m_-<m_+\) and \(\sigma_\pm^2>0\). For fixed \(\tau\) strictly between the two means, \(D_N(\tau)\to1\); outside the closed interval, \(D_N(\tau)\to0\). For bounded bands these tend exponentially by Hoeffding, and at either endpoint the limit is \(1/2\) by the central limit theorem. More precisely \(D_N(m_-+a/\sqrt N)\to\Phi(a/\sigma_-)\) and \(D_N(m_++a/\sqrt N)\to1-\Phi(a/\sigma_+)\). Thus the depth-uniform failure or success of the single prefix on this fixed witness has an exact threshold law, despite identical aggregate endpoint tests and the preserved joint raw and real comparisons.
