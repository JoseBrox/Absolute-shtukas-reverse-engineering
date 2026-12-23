# An interior aperture in separately generated supporting images

For the three original readings \(A<C<B\) specified below, requiring the middle raw image after generating the two endpoint images costs \(o(N6^N)\) in intrinsic ordinary length at every fixed prime, at depth \(\lceil N^{5/4}\rceil\). The strict product has a genuine extra middle digit at two slots, but its rank-average cost is sublinear. The proof transfers an upper bound from the strict product to the actual supporting windows without identifying their raw images.

This is the post-generation operation in [Nested aperture subdivisions and simultaneous supporting cuts](nested-aperture-subdivisions-and-simultaneous-cuts.md), not a simultaneous restriction of one marked input. The [one-word incidence comparison](one-word-incidence-after-separate-window-generation.md) treats that different operation. The original columns and the supporting means come from [Three companion apertures on the cyclic rectangular orbit](three-companion-apertures-on-the-cyclic-rectangular-orbit.md).

## 1. The original readings and the intrinsic cap

Keep the original cyclic right columns with plus columns
\[
 (1,2,0)^t,\qquad(1,1,1)^t,\qquad(1,0,3)^t
\]
and minus columns \(e_1,e_2,e_3\). Use right quantiles \((2/3,3/4,5/6)\) at the common normal scale \(\sigma\), and left quantiles
\[
 (a_V,a_U,a_W)=(2/3,5/6,17/20),\qquad
 (a_A,a_C,a_B)=(404,405,406)/480,\qquad a_t=\Phi(t/\sigma).
\]
Here \(\Phi\) is the standard normal distribution function. In reading \(s\in\{A,C,B\}\), right pairs \(1,2,3\) have left apertures \(A_{1,s}=W,A_{2,s}=s,A_{3,s}=U\). Retain the same original four left columns \(e_1,e_2,e_1+e_2,e_1+q_re_2\) on each right name \(r\), with \(q=(2,7,7,2,2,7)\) in pairwise plus/minus order. For both original names of pair \(j\), the actual uncentered left list is
\[
 (S_1+U+2c_{j,s},\ S_2-U,\ S_3-V+c_{j,s},\ S_1+V+c_{j,s}),
 \qquad c_{j,s}=A_{j,s}-U.
\]
Only the left scores of pair 2 change. In particular its same original right name carries the same integer \(q_r\) in all three readings.

Use the actual supporting means of each reading:
\[
\begin{aligned}
 \alpha_R &= \tfrac13\sum_{j=1}^3 \mathbb{E}|S_R+t_j|,\\
 \alpha_{L,s}
   &=\tfrac12\mathbb E|S_L+V|
     +\tfrac16\sum_{j=1}^3\mathbb E|S_L+A_{j,s}|
     +\tfrac13\sum_{j=1}^3 c_{j,s},
\end{aligned}
\]
where \(S_R,S_L\) are the centered normal marginals. On each original unpadded \(N\)-slot word impose only the right and left cuts of reading \(s\), at \(N(\alpha_R-\eta_N)\) and \(N(\alpha_{L,s}-\eta_N)\). We use a common tolerance \(\eta_N\to0\) with \(\eta_N\ge 2N^{-1/8}\), as in [the supporting-direction construction](rectangular-cuts-at-one-supporting-direction.md). The argument allows the original label-frequency tolerance in each separate reading. Denote the ordinary image by \(I_s\) in the common target \(X_N\). Put \(M=6^N\) and \(h=h_N=\lceil N^{5/4}\rceil\).

For an ordinary inclusion \(L\subset J\), let \(C_{p,h}(J,L)=\operatorname{len}_p(J/(L+p^hJ))\), with lengths and ranks in the same normalization as \(M\). Thus the cap is read in the intrinsic endpoint lattice, whether or not its rank is full. For \(J=I_A\cap I_B\), our assertion is
\[
             C_{p,h_N}(J,J\cap I_C)=o(NM)                       \tag{1}
\]
at each fixed prime \(p\). This differs from subtracting two clipped lengths in \(X_N\). All intersections in (1) are ordinary intersections before reduction.

## 2. A strict anchor and its conductor

Let \(S_s\) be the image of the full strict product for reading \(s\), without its supporting cuts. At \(2\) and \(7\) the fixed original right section is invertible over \(\mathbb Z_{(p)}\): the actual primitive right triples have determinants \(-1,3,3,1\), and their original graph spill is triangular. The same change is used for all readings in this full-target index calculation. It is not a change of the marked row projection or of any real metric.

For each original right name use the [simultaneous strict left frame](nested-left-aperture-chain.md) on its actual marked apertures. Within each gap, the two paired axes have equal physical rank. As the aperture crosses the gap, the multiplier \(q_r\) moves from one axis to the other. The remaining paid axes are constant. On the first gap \(A\to C\), each sign of the one-slot exponent difference \(E_C-E_A\) has mass \(r_p(a_C-a_A)/6\), where \(r_2=1/4\) is the rank of the pair-2 minus name and \(r_7=3/4\) is the rank of the pair-2 plus name. Elsewhere this one-slot difference is zero. Tensor exponents add, and the rank law on tensor axes is the product over slots. The strict one-sided anchor index is therefore bounded by its centered second moment:
\[
 \operatorname{len}_p\big(S_A/(S_A\cap S_C)\big)
 \le M\sqrt{2N r_p(a_C-a_A)/6} \qquad (p=2,7).                  \tag{2}
\]
In fact its rank average is the expected positive part of the tensor exponent difference.

At \(3\), all the \(q_r\) are units. Each left map is onto its full prescribed left target for every reading. The images \(S_s\) are thus the same image of the **common integral** right section, not images identified by a \(3\)-integral inverse of that section. At all remaining primes the strict image fills the target. In both cases the anchor index in (2) is zero.

In every reading the original one-slot strict conductor is bounded by \(p^{H_p}\), for \(H_p=v_p(3)+\max_r v_p(q_r)\): its image contains \(p^{H_p}\) times the ambient lattice locally. The strict product therefore satisfies \(p^{NH_p}X_N\subset S_s\) locally, and \(h_N\ge NH_p\) eventually. At these depths an ordinary strict meet reduces to the meet of the strict reductions, since \(p^{h_N}X_N\) is contained in every strict image. We do not apply this fact to the actual \(I_s\).

## 3. Transfer to the actual ordinary intersection

Inside each strict named source impose both of its actual endpoint cuts and, when required, delete the whole named summand if its frequency test fails. The restrictions use the original paths within each name. At the two ends these are cuts on their separate physical supports, so the restriction is primitive in the strict named source by the same-frame cut and primitive product rules. This assertion makes no common scalar grid across different names. The strict source map is injective and is an isomorphism as an ordinary module onto \(S_s\). Denote the restricted image by \(K_s\), and put \(U_s=\operatorname{span}_{\mathbb Q}K_s\) in the rational target. Then
\[
                 K_s\subset I_s\cap S_s,\qquad K_s=S_s\cap U_s.             \tag{3}
\]
This is primitivity inside \(S_s\), not saturation of its image in \(X_N\).

The original strict-section score mixture has exponential moments near zero, and the slot laws form disjoint products. Each score deletion therefore costs at most \(O(Me^{-c_sN\eta_N^2})\) rank. The same estimate for frequencies follows from the bounded frequency indicators under the original label law. Write \(b_s\) for the combined omitted rank bound. On primitive reductions, image contraction gives
\[
       \operatorname{len}_{p,h}(K_s)\ \ge\ \operatorname{len}_{p,h}(S_s)-h b_s .
\]
In particular \(hb_s=o(NM)\).

Write \(W_s=(I_s+p^hX_N)/p^hX_N\) and \(D_s=(S_s+p^hX_N)/p^hX_N\). The [individual actual-window rate](three-companion-apertures-on-the-cyclic-rectangular-orbit.md#3-one-exact-count-allocation-and-ordinary-depth-bounds) equals the rate of the strict product at \(h=h_N\). The strict retained words give its upper bound when the frequency tolerance is included; the widened-section lower bound applies even before imposing that tolerance. The difference between ambient missing length and rank-correct defect is at most \(hb_s\), since \(I_s\) contains the retained strict image. Thus
\(\epsilon_s=|\operatorname{len}(W_s)-\operatorname{len}(D_s)|=o(NM)\).
Using (3) on the common reduction gives
\[
       \operatorname{len}\big(W_s/(W_s\cap D_s)\big)\le\epsilon_s+hb_s.       \tag{4}
\]
This step uses ordinary lengths, not monotonicity of a rank-correct defect.

The ambient reduction of \(J=I_A\cap I_B\) lies in \(W_A\), whether or not reduction commutes with the endpoint intersection. Its image in the local \(X_N/S_C\) is read at depth \(h\) by the strict conductor. The part outside the strict anchor has length at most (4) for \(s=A\), and the rest has length at most the image of \(S_A\) in that quotient. Hence
\[
 \operatorname{len}_p\big(J/(J\cap S_C)\big)
 \le \epsilon_A+hb_A+\operatorname{len}_p\big(S_A/(S_A\cap S_C)\big).        \tag{5}
\]
Now restrict \(J\cap S_C\) by \(U_C\). This is a primitive restriction of rank loss at most \(b_C\), and its image lies in \(J\cap K_C\subset J\cap I_C\). In the intrinsic endpoint lattice, passing to this restriction costs at most the finite index (5) plus \(hb_C\). Indeed, modulo \(p^hJ\) the portion already in \(J\cap S_C\) loses at most \(hb_C\), since \(p^h(J\cap S_C)\subset p^hJ\). Combining (2) and (5) proves (1).

A finite list of intermediate original readings can be handled by summing their bounds. For the actual supporting windows this gives a fixed finite-family assertion, not an estimate independent of the number of different readings. In particular we do not use the low rank of a simultaneous marked-source test as evidence of any ordinary raw index in (1).

**One projected group.** The same \(o(NM)\) bound holds after any single original coefficient-row projection, still with the full \(M=6^N\) normalization. To see this, project the ordinary images separately and take their endpoint intersection there. The image of the projected strict anchor in the quotient by the projected middle strict image is a quotient of the unprojected strict anchor image, and the outside-anchor length in (4) contracts under projection. For the last restriction, the module \(\pi(S_C)/\pi(K_C)\) is a quotient of \(S_C/K_C\), so is generated locally by at most \(b_C\) elements. Its submodules also need at most \(b_C\) generators over the local PID, and their intrinsic depth-\(h\) length is at most \(hb_C\). This does not claim projection preserves primitivity or commutes with meets. It is not an \(o(Nm_T)\) bound for a group of size \(m_T\), and gives no assembly over arbitrary groups.

## 4. A strict two-slot digit, and a uniform strict estimate

The first slot can use the paired direction in \(A\to C\) paid at \(C,B\) but not \(A\), and the second the paired direction in \(C\to B\) paid at \(A,C\) but not \(B\). The actual strict exponents on this tensor axis at \((A,C,B)\) are \((1,2,1)\) at the active prime of that original pair-2 name. Thus the strict relative cap already gains one digit at depth one, while the strict ambient cap difference on this axis is zero at depth one and one at depth two.

More generally the strict extra exponent after the endpoint meet is \((\min(\sum X_i,\sum Y_i))_+\), with \(X\) the one-slot middle-minus-first exponent and \(Y\) the middle-minus-last exponent. The four nonzero sign patterns \((1,0),(-1,0),(0,1),(0,-1)\) each have probability \(1/d_p\) in this fixture, for \(d_2=11520\) and \(d_7=3840\). The exact normalized strict two-slot mean is \(2/d_p^2\). This finite computation is on the strict product; the transfer above need not preserve its value at a subleading scale on the actual windows.

For any finite subdivision between these fixed extremes with the original \(q_r\)'s unchanged, the strict bound can be made uniform in the number of subdivisions. A rank-random one-slot strict axis is constant or has one jump of size \(1\) or \(-1\) at its gap. The jump signs are equiprobable conditional on the moving gap and right name, by the equal ranks of the paired axes. Across slots they are independent. If \(K\) of the \(N\) slots move, sort their gaps and break ties deterministically. The set of strict tensor exponents relative to the first reading is then a subset of partial sums of \(K\) fair signs. The \(L^2\) maximal inequality and Jensen give
\[
 \mathbb E\max_{\text{strict thresholds}}(E_s-E_A)_+
 \ \le\ 2\mathbb E\sqrt K
 \ \le\ 2\sqrt{2N r_p(a_B-a_A)/6}.
\]
The relative extra cap over the strict endpoint meet is no greater than this rank-average uncapped displacement. This estimate uses no constant growing with the number of strict subdivisions. The distinct actual supporting-window errors in §3 still require control at each reading.

The comparison uses unchanged marked paths and no metric replacement. It supplies neither a common real lift for the separate readings nor a bound for unbounded families of actual windows.

**Exact replay.** The [integer verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/interior-aperture-postgeneration), using Python and SymPy, refines the primitive indexed-coordinate model of the two outer apertures to include the middle. It checks 1,440 original-source left Hermite normal forms, the original finite right Smith form \(1^{34},3^2\), the two-slot means, and the strict exponent walk through twelve slots. The supporting-window ranks and rate transfer are proved by the original geometry and ordinary length estimates, not by this finite specimen.

A [separate nested-family extension](growing-nested-supporting-apertures.md) gives growth control for ordinary intersections of actual supporting images under a uniform tolerance in this same fixed fixture. It does not assert arbitrary-arity or projected assembly.
