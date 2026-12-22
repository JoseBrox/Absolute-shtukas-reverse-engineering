# Cofinal depth for a marked two-cut carry image

**AP-007.25v.1, companion.** This note gives one native example, not a general assertion for all AP-007.24c supporting windows. It uses the actual primitive chart, both actual affine cuts, the same raw marked image at every depth, and one fixed real metric. The conclusion contrasts the ordinary untruncated determinant with depths growing jointly with the number of sites. The exact Boolean calculation at the end is a separate control within this example.

## 1. Original cuts, carry, and raw quotient

Use the physical charts of [AP-007.20d, §§1–2](rational-projective-heights-inside-one-row.md) on \(N\) disjoint original blocks. On each choose one signed score and its opposite pair. Write its sign axes in distinguished chart order with bit \(1\) **negative** and bit \(0\) positive. Let \(D=2^N\), let \(A_N\) be the actual common residual object of rank \(D^{-1}\), and use the original graph chart \(A_N^D\simeq M\). Number its axes by the binary words \(0,\ldots,D-1\), low bits first. The signed scores, normalized on these disjoint blocks, have the independent centered Gaussian laws \(N(0,\sigma^2)\); the sign decomposition and opposite thresholds within their own pair have the original pure reductions at every depth. The use of a common frame for *these selected sign and affine cuts* is the ordinary one-frame/disjoint-support law; compare [scalar disintegration](scalar-disintegration-from-residue-ranks.md) and [primitive products](primitive-products-at-every-depth.md). No assertion is made that magnitude flags on the two zero axes agree after graph transport.

Partition the sites into \(J_1,J_2\), with \(n_j=|J_j|\) and \(n_j/N\to\theta_j\in(0,1)\). Assume both groups are nonempty. Let \(C\) be the true rectangle in which the sum of the signed scores on \(J_j\) is nonnegative, for \(j=1,2\). Its rank is \(r(C)=1/4\). Its complement \(P\) is the union of the two opposite failures, with null ties given either convention. These are actual complementary primitive predicates, not an arbitrary lattice complement: \(P\oplus C=A_N^D\), including on their ordinary reductions. Indeed all these conditions and the actual sign atoms are in the same signed-frame law, and the sum of the ranks and lengths of the disjoint pieces is the whole. Thus
\[
 C=\bigoplus_{\eta=0}^{D-1}e_\eta C_\eta,\qquad
 P=\bigoplus_{\eta=0}^{D-1}e_\eta P_\eta,\qquad
 C_\eta\oplus P_\eta=A_N
\]
on the generic point and on the indicated primitive towers. Here each \(C_\eta\) is the pullback of the true cut in that sign atom by the original graph; it is not the intersection of two independently chosen finite realizations. The projector \(\pi_C\) is the actual graph with witnesses \(w=c+p,\ c\in C,\ p\in P\), and the analogous primitive equations at the ordinary depths. It preserves the coordinate summands and is not presumed orthogonal for the real metric.

Let \(S_N e_u=e_{u+1}\) for \(u<D-1\) and \(S_N e_{D-1}=0\). This is an ordinary integer coefficient map in the original chart. It is assembled from a fixed local menu: sum the \(N\) carry tensor words with \(E_{0,1}\) in all positions below the first changed zero bit, \(E_{1,0}\) at that bit, and the identity above it. Let \(q=14^N\) and \(A=qI-S_N\); the diagonal is the tensor of \(14I\). Take the **original raw image** in the quotient by \(P\),
\[
 I_p=(\Lambda_p P+A\Lambda_p C)/\Lambda_p P
        \ \subseteq\ \Lambda_p(A_N^D)/\Lambda_p P \simeq \Lambda_p C.
\]
At every depth use the image of this presentation (and the same primitive \(P,C\)); do not compute a new unconstrained solution or saturate this image. Equivalently \(I_p\) is the image of \(qI-T\) on the primitive domain \(\Lambda_p C\), with \(T=\pi_C S_N|_C\). In the indicated word order \(T\) moves a position one step higher; \(T^D=0\), regardless of the intersections of the residual \(C_\eta\)'s. The inverse after clearing denominators is the finite sum \(q^{D-1}I+\cdots+T^{D-1}\), so the map is injective on the torsion-free tower and the cokernel \(K_p=\Lambda_p C/I_p\) is killed by \(q^D\). It is zero at primes outside \(\{2,7\}\). Suffix word intervals form an actual invariant filtration, and on each one-coordinate grade the map is exactly multiplication by \(q\) on the unchanged primitive \(C_\eta\). The exact kernel–cokernel sequences along this filtration give
\[
 \ell_p K_p=N r(C)\quad(p=2,7).
\]
There is no assertion of additivity of clipped lengths on the grades. Purity of the target identifies its depth-\(h\) raw deficiency with \(\ell_p(K_p/p^hK_p)\). The discarded tail is therefore \(\ell_p(p^hK_p)\). These statements can all be computed at finite depth: the map and all filtrations have fixed finite presentations for each \(N\), and the cokernel at \(p=2,7\) is already read at precision \(ND\) or any greater precision, with the original witnesses. All bit-block, graph, and scalar box tests in what follows are likewise finite for each chosen \(N,h\).

## 2. Two bounds on the same raw image

For an aligned partition into blocks of \(L=2^m\) consecutive words, put
\[
 G_m=\frac{L}{r(C)}\sum_{\mathcal{B}} r\!\left(\bigcap_{\eta\in\mathcal{B}}C_\eta\right),
 \qquad
 B_m=\frac{L}{r(C)}\sum_{\text{boundaries }\eta}r(C_\eta),
 \qquad
 T_h=\frac{\ell_p(p^hK_p)}{N r(C)} .
\]
In \(B_m\) use the last source word before each boundary; one can instead use the smaller of its rank and the next target rank. If \(L=D\) the boundary sum is empty. At \(p=2,7\),
\[
 T_h\ \ge G_m(1-h/(NL))_+ \quad\text{for all }h,\qquad
 T_h\ \le \min\{1,(h/(NL))B_m\}\quad\text{for }h\ge NL.       \tag{1}
\]
Both bounds are on \(K_p\) from §1, not on two surrogate raw images.

For the lower bound first take a single block in the suffix filtration. On the common actual primitive residual \(U=\bigcap_{\eta\in\mathcal{B}}C_\eta\), the internal carry is the literal ordinary shift on \(U^L\), since every internal target projector is the identity on \(U\). This remains true for any smaller common primitive subobject. Its raw cokernel has precisely the one invariant factor \(p^{NL}\) on \(U\): the shift has a unit minor of size \(L-1\), and the determinant is \(q^L\). This cokernel injects into the block cokernel: the quotient by \(U^L\) is torsion-free before the map, and \(qI-\overline T\) there is injective by the nilpotent inverse identity. The block cokernels are successive quotients of the full cokernel by exact kernel–cokernel sequences. For \(0\to K_1\to K\to K_2\to0\), multiplication by \(p^h\) gives a surjection \(p^hK\to p^hK_2\) whose kernel contains \(p^hK_1\). Thus discarded lengths are superadditive, and the displayed lower bound follows. This argument makes no identification of a fresh finite intersection with a reduction of the generic meet.

For the upper bound suppress the boundary arrows *only for the estimate*. The resulting block map \(qI-T'\) has the same uncapped index and cokernel killed by \(p^{NL}\). At depth \(h\) the image of the difference \(T-T'\) has length at most \(h\sum_{\text{boundaries }\eta}r(C_\eta)\), by its actual primitive boundary source. Each of the two raw images is contained in the sum of the other with this difference image; modularity bounds their length discrepancy by the same amount. For \(h\ge NL\) the block image reads its full determinant, proving the upper bound for the original image.

## 3. Affine cuts: lower and upper cofinal scales

Here are the actual primitive subobjects giving a lower bound for \(G_m\), without imposing a common radial law. In a low slot, use the pullbacks to the common residual of the two magnitude-at-most-\(s\) predicates in their respective sign axes. Let \(L(s)\) be their *generic intersection*, carried with its actual primitive lift. This is a nested increasing chain. Its relative deficient rank is at most twice the half-normal tail by modularity, so its rank CDF has a comparison variable of mean at most \(2\mu\), \(\mu=\sigma\sqrt{2/\pi}\), and a uniformly bounded positive exponential moment near zero. This statement concerns ranks of this single chain; it does not posit any joint law of the two transported magnitude flags.

For the low \(m_j\) sites in \(J_j\), form the lower-total gate by taking the generic sum and then the primitive lift of the boxes \(\boxtimes L(s_i)\) with \(\sum s_i\le Bm_j+b_N\), where \(B>2\mu\) is fixed and \(b_N=N^{1/4}\). It suffices to take a finite grid for each \(N\). The ordinary rank of such a box sum is exactly the corresponding independent lower-event probability, up to arbitrarily small grid error. To see the rank calculation, in the first chain write the sum as \(\sum_i A_i\boxtimes B_i\) with \(A_i\) increasing and \(B_i\) decreasing; the intersection of the new term with the preceding sum is \(A_{i-1}\boxtimes B_i\) by the two containments. Modularity and the disjoint product rule compute the increments. Induct in the other chains. A Chernoff bound, with \(B\) fixed above the mean bound, puts the relative rank of the two combined lower-total gates at \(1-o(1)\); the additive \(b_N\) also covers bounded \(m_j\). Each box lies in the permitted low-total-magnitude condition in **every** low sign leaf, by using only the actual one-frame scalar laws on that leaf. On the fixed high sign word require both actual high sums to be at least \(B m_j+b_N\). Tensoring this high cut with the common low gate gives a primitive \(U\) lying in every actual \(C_\eta\) in the block. The ordinary high sign decomposition and disjointness now give
\[
 G_m \ \ge\ (1-o(1))\prod_{j=1}^2
 2\overline\Phi\!\left(\frac{B m_j+b_N}{\sigma\sqrt{n_j-m_j}}\right) .       \tag{2}
\]
Here the square roots concern the regime \(m=O(\sqrt N)\), so the high part of each group is nonempty for large \(N\).

For the upper bound, every boundary source word has *all* low signs negative, since it is the last binary word of its block. Summing its original pure section rank over the high sign words gives
\[
 B_m \ \le\ \frac{1}{r(C)}\Pr\!\left(
  Z_j\ge \sum_{i=1}^{m_j}W_{ji}\text{ for }j=1,2
 \right),                                                               \tag{3}
\]
where \(Z_j\) are the independent high centered Gaussian sums of variances \(\sigma^2(n_j-m_j)\), and \(W_{ji}\) are independent half-normal magnitudes from the negative low signs. This is a direct use of the original scalar sign law, with no transport between positive and negative magnitudes.

If \(\log_2^+(h/N)=o(\sqrt N)\), choose \(m\to\infty\), \(m=o(\sqrt N)\), and \(m-\log_2^+(h/N)\to\infty\). Equations (1)–(2) give \(T_h\to1\), so the clipped loss per site and retained rank tends to zero. If \(\log_2^+(h/N)/\sqrt N\) is bounded along a subsequence, choose \(m=c\sqrt N\) with \(c\) larger than that bound. The same lower bound stays strictly positive there. Conversely, if \(\log_2(h/N)/\sqrt N\to\infty\), take \(m=\lfloor\log_2(h/N)\rfloor\) when \(m<N\); then \(h/(NL)<2\). Some \(m_j\ge m/2\gg\sqrt N\), so its half-normal sum is of order \(m_j\) with probability tending to one and its high Gaussian sum, of variance at most \(N\sigma^2\), cannot cover it with nonvanishing probability. Thus (1) and (3) give \(T_h\to0\). If \(m\ge N\), the exponent bound gives exact recovery. These implications also allow independently chosen depths at 2 and 7. At bounded nonzero \(\log_2(h/N)/\sqrt N\) this proof supplies lower and upper bounds, not an exact true-affine profile.

## 4. The fixed metric and order of limits

Keep \(Q_N=Q^{\otimes N}\), the original determinant-one metric of [AP-007.20e](a-product-degree-on-independent-four-letter-blocks.md), in the single transported coefficient chart. The split degree of [AP-007.20c](an-absolute-product-degree-for-split-relations.md) gives zero at identity to \(C,P,A_N^D\): all are actual coordinate splits in this chart, with arbitrary named residual labels. In [AP-007.20b, (7)](relative-real-determinants-and-changes-of-integral-model.md), even after every rational congruence, each projected rank for a subobject of \(A_N^D\) is at most \(2^{-N}\). The centered tensor log singular spectrum of the change to \(Q_N\) has variance \(N(\log3)^2/16\); the weighted Cauchy bound is \((\log3/4)\sqrt{N r(S)(1-r(S))}\) for a marked state \(S\). Thus the chosen primitive determinant-line difference \(f^0(A_N^D)-f^0(P)-f^0(C)\) is \(O(\sqrt N)\) at this one metric and zero at identity. Adding the actual raw charge gives the untruncated marked rate \(\log14\) per retained rank and site, with an \(O(N^{-1/2})\) error. This is an anchored split determinant-line identity for these states, not identification with a general absolute degree or the Jacobian of an arbitrary pp quotient. Before the quotient the ordinary map is even close to real scalar: \(q^{-1}A=I-q^{-1}S_N\), and the \(Q_N\)-operator error is at most \((\sqrt3/14)^N\); AP-007.20b and the inverse bound apply to this ordinary injective row map.

The order of limits is substantive. First fix \(N\) and construct the original named cuts and every finite ordinary witness in their represented geometry. Equations (1)–(3) then hold for each finite pair \((N,h)\); the uncapped calculation is exact for each \(N\), not an asymptotic interchange. Only then substitute the cofinal depths \(h=h_p(N)\). Taking the untruncated limit at each \(N\), and taking polynomial or other sub-stretched cofinal depths, yield different normalized costs. Nothing here asserts that an unspecified finite approximation in the underlying reconstruction converges uniformly for varying \(N,h\).

## 5. Separate exact Boolean control

For a coordinate mask \(C\) (actual primitive sum of named sign cells), the compressed carry is a shift on each maximal consecutive retained run. A run of length \(\ell\) contributes one Smith exponent \(N\ell\) at each of 2 and 7, and all its other factors are units. Thus the raw depth sum is exactly \(\sum_{\rm runs}\min(h,N\ell)\), multiplied by the common residual rank.

A particularly small all-marginal check uses three tested bits, with numerical masks \(J=\{0,1,4,5\}\), \(K=\{0,2,3,4\}\), \(K'=\{0,1,2,6\}\). Here \(K'\) is the site swap fixing the middle-bit cut \(J\). The one-filter run multisets for \(K,K'\) coincide, but \(J\cap K\) has two singleton runs and \(J\cap K'\) a length-two run. Put these three bits just above \(k\) ignored low bits and repeat over the remaining high bits. All run lengths multiply by \(2^k\) and there is no wrap between octets. At depth \(N2^k\) the two joint clipped costs per site and retained rank are \(\log p\) and \((\log p)/2\), although all single-filter depth profiles, joint ranks, and untruncated real determinants agree. The site swap transports the same \(Q_N\) primitive corrections exactly. These derived Boolean masks are not asserted to be elementary affine cuts. Independent modular-image replay checked 2,184 cases for \(N\le3\), and the aligned-block/run inequalities were checked on 656,928 finite comparisons.
