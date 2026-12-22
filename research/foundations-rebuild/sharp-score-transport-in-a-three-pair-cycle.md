# Relative score gain and the supporting profile in a three-pair cycle

A three-pair right section built from the original AP20d charts admits unequal left companion flags and a positive fractional score gain. The gain has an exact cutoff. At the cutoff the same section still gives the unshifted flag, but it no longer gives a unique supporting profile.

## 1. A band test on the same section

Fix a generic right section isomorphism with component projections \(\pi_s\) onto its actual positive domains \(U_s=\{X_s\ge0\}\). For each source \(r\), choose the actual same-frame below-zero complement \(W_r\). Let \(G_r(y)\) be its companion's generic left output flag, and suppose the strict left section at its own center \(c_r\) fills the output. For \(x<0\), on each nonzero projection put
\[
 P_{sr}(x)=\pi_s\bigl(b_r(W_r\cap\{X_r\ge x\})\bigr),\qquad
 m_{sr}(x)=\sup\{z:P_{sr}(x)\subset\{X_s\ge z\}\}.
\]
Write \(D_{sr}=\inf\{d:G_r(y)\subset G_s(y-d)\text{ for every }y\}\). The statements below use rank-continuous flags, so finite endpoint bounds are attained; the original Gaussian cuts have this property. A nonzero projected piece has finite \(m_{sr}(x)\), and a pair with no finite \(D_{sr}\) and at least one nonzero piece automatically fails.

Raise the right score to \(X_r+\gamma(-X_r)_+\), for \(0\le\gamma\le1\), and the left score to its maximum with its own center. Equality of the resulting generic output flag with the **same** strict-section flag is equivalent to
\[
                m_{sr}(x)\ \ge\ (1-\gamma)x+D_{sr}
                    \quad\text{for all nonzero }P_{sr}(x).           \tag{1}
\]
Thus the admissible set is \([0,1]\cap(-\infty,\Gamma]\), where \(\Gamma=\inf_{r,s,x}(m_{sr}(x)-x-D_{sr})/(-x)\), omitting zero projections. An empty index set gives \(\Gamma=+\infty\). If the resulting upper endpoint is negative, the admissible set is empty; if it is zero, only \(\gamma=0\) passes. In particular unbumped equality alone need not supply any positive gain.

For sufficiency, use the actual strict right projections. A source rectangle on the negative part at \(x,y\) goes in component \(s\) to right score at least \((1-\gamma)x+D_{sr}\) and left score at least \(y-D_{sr}\). If the latter threshold is below \(c_s\), use the full receiving strict left section there. Left bumping does not alter a left output flag, since its strict section already fills at the center. This computation first applies on bounded approximating grids for each original column, then passes to ranks by monotonicity and truncation. Those grids are not the hypothesis in (1): the inclusions are for the actual marked right cuts and complete left flags. No simultaneous scalar law across columns is used.

For necessity, if (1) fails choose \(m_{sr}(x)<z<(1-\gamma)x+D_{sr}\), and then \(y\) such that \(G_r(y)\not\subset G_s(t-z)\), with \(t=(1-\gamma)x+y\). The image of \(P_{sr}(x)\) modulo the receiving upper cut at \(z\) is nonzero. On the complementary receiving band, the strict output at \(t\) has left factor contained in \(G_s(t-z)\). Project left onto the quotient by that flag. In the two quotients the strict output vanishes, but the source rectangle has nonzero image by disjoint product rank. This is a genuine flag difference.

## 2. A rank-three primitive right section

Use the original scores \(S_1,S_2,S_3\) of [AP20d §§1–2](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths); each pair is opposite in its own common frame. Choose \(0<t_1<t_2<t_3\). The plus score in pair \(j\) is \(S_1+t_j\). The minus score is \(S_3-t_j\) for \(j=1,2\), and \(S_2-t_3\) for \(j=3\). Right coefficient columns are
\[
 b^-_j=e_j,\qquad
 (b^+_1,b^+_2,b^+_3)=((1,2,0),(1,1,1),(1,0,3)).
\]
Write \(P_j=\{S_1\ge-t_j\}\), \(R_j=\{S_3\ge t_j\}\), \(Q_3=\{S_2\ge t_3\}\), \(H_{12}=P_2\cap R_1\), \(H_{23}=P_3\cap R_2\). The primitive complementary identities give \(M=P_1\oplus H_{12}\oplus H_{23}\oplus Q_3\), with \(R_3\) the original graph over \(Q_3\) into \(P_3\).

| Piece | Active signs | Determinant of coefficient basis |
| --- | --- | ---: |
| \(P_1\) | \(+++\) | \(-1\) |
| \(H_{12}\) | \(-++\) | \(3\) |
| \(H_{23}\) | \(--+\) | \(3\) |
| \(Q_3\) | \(---\) | \(1\) |

The last block clears the graph term by a unit shear. Put \(a_j=\Phi(t_j/\sigma_R)\). The right section ranks are \(d^R_{j,+}=a_j,\ d^R_{j,-}=1-a_j\), and the strict right index is \((a_3-a_1)v_p(3)\). The right transport is genuinely cyclic: \(1+\to2+\) on \(H_{12}\) has coefficient \(2\), \(2+\to3+\) on \(H_{23}\) coefficient \(1/3\), and \(3-\to1+\) on \(P_1\) coefficient \(1\). These arcs have zero absolute reserve in the receiving bands. The two labels of each pair likewise have mutual zero-reserve projections across adjacent sectors. In the last pair, \(3+\) on \(Q_3\) projects to \(3-\) by \(3\), and \(3-\) on \(H_{23}\) projects to \(3+\) by \(1/3\).

## 3. Sharp positive gain and the fixed profile

Use the [asymmetric left sections](exact-prime-rates-for-asymmetric-marked-cuts.md) \(C(q_r)\) on each right label. Both labels of pair 1 are high; pairs 2 and 3 are low. The low scores are \((S_1+U,S_2-U,S_3-V,S_1+V)\), \(U>V>0\). Add \((a,0,a/2,a/2)\) in the high class. The high center is \(a/2\) and its centered aperture is \((U+a/2,V)\). Their rational flags do not depend on \(q_r\) within each class, by the nested same-\(S_1\) column change. The low-to-high lag is at most zero, and the high-to-low lag is exactly \(a\): coordinatewise bounds give the upper bound, and the leading \(S_1\) Gaussian tails rule out a smaller shift. These flags are not translates: the leading tail forces translation by \(a\), whereas their normalized means differ by less than \(3a/4\).

Set \(d=t_2-t_1\). The only costly transfers are high-to-low:

* Source \(1-\) on \(P_1\) enters low plus receivers whose scores are at least \(d\).
* Source \(1+\) on \(H_{12}\) enters low plus receivers with score at least \(X_{1+}+d\). In receiver \(2+\) it equals that value, with coefficient \(2\) on the same physical band.
* On \(H_{23}\), the low \(2-\) score is \(-X_{1+}-d\), where \(X_{1+}\le-d\). Any low \(3+\) contribution has relative gain \(t_3-t_1\).
* On the original \(R_3\), \(b_1^+=e_1+2e_2\) uses only minus labels 1 and 2, both on that very graph. There is no graph spill, and the source depth is at least \(t_3-t_1>d\).

It follows that, for \(0\le a\le d\), the exact admissible interval is \([0,1-a/d]\). Indeed, receiver \(2+\) on \(H_{12}\) attains the limiting inequality as the source approaches depth \(d\). If \(a>d\), the set is empty. Exceeding the endpoint yields a real flag enlargement by the quotient in §1, not just failure of a sufficient estimate. In particular full bumping fails when \(0<a<d\), although a positive partial gain works.

For \(0<a<d\), choose \(0<\gamma<1-a/d\), so the inequality persists near the given positive scales. At extra individual shifts bounded by \(\epsilon\), any original term whose right score is below \(-2\epsilon/\gamma\) or whose left score is below its own center by \(2\epsilon\) is raised by at least \(2\epsilon\) by the bumps. The remaining off-section contributions are in fixed endpoint bands whose image \(K\) has rank \(O(\epsilon)\). The shifted full flag lies between the shifted section flag \(F_\beta(t)\) and
\[
                 (F_\beta(t)+K)\cap F_\beta(t-2\epsilon).
\]
Modularity and integration bound the section deficit by \(O(\epsilon^2)\), establishing the joint derivatives. The exact original profile is \(d_r^R d_{ri}^L/6\), with left ranks at their own centers. The endpoint means are the corresponding primitive section score integrals. There is no change of labels or independent choice of profiles at the primes.

## 4. Exact raw rate on the actual windows

Let \(I_0\) be the actual strict base image; let \(I_\tau\) allow endpoint scores within \(\tau\) below their own centers. The two successive section maps give \(p^{H_p}\mathrm{full}\subset I_0\subset I_\tau\), at every depth, for \(H_p=v_p(3)+\max_r v_p(q_r)\). In the [AP24c windows](rectangular-cuts-at-one-supporting-direction.md), the actual label and endpoint tests lose \(O(M_Ne^{-cN\eta_N^2})\) of the strict rank, \(M_N=6^N\): the exact original profile and the one-label truncated Gaussian product laws give the corresponding exponential-moment bounds. Intersect the actual primitive input pieces before taking raw images. At \(n_N=\lceil N^{5/4}\rceil\) this gives the strict index as an upper rate.

For the lower rate fix \(p,\tau>0\). The partially increased scores have the same generic output flag, and their disjoint sums have the same output convolution by the grid proof of [AP24b §2](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate). An admitted word with more than
\[
 K_N=\left\lceil(2N\eta_N+N^{3/4})/(\gamma\tau)\right\rceil=o(N)
\]
slots outside the widened cuts lies in one bumped output upper tail of rank \(O(M_NN^{-1/2})\). A right bad slot gains \(\gamma\tau\), and a left bad slot gains \(\tau\), measured from that label's own center. For the other inputs, multiplication by \(p^{H_pK_N}\) pays the exceptional slots: replace them one at a time through the widened witnesses, using [AP5c](primitive-products-at-every-depth.md#1-statement) on the other primitive source slots. The target is the raw tensor-map image on product primitive domains, not the finite-level intersection product of nonprimitive output images.

That raw image contains \(p^{NH_p}\mathrm{full}\), so at \(n_N>NH_p\) its deficit is the uncapped product index. The multiplication cost, exceptional length, and depth times the missing generic rank are \(o(NM_N)\). First send \(N\to\infty\), then \(\tau\downarrow0\); at depth \(H_p\) the changed strips cost only \(O(H_p\tau)\). Consequently
\[
 \Delta_p=2(a_3-a_1)v_p(3)+a_v^L\sum_r d_r^R v_p(q_r),
 \qquad a_v^L=\Phi(V/\sigma_L).
\]
This is a fixed-prime limit, with finite support in the limit. The padded orbit's limiting rate follows from AP24c §4; no statement about uniform summation of finite-depth errors or padded projected images is needed.

For \(a_j=(2/3,3/4,5/6)\), \(a_v^L=2/3\), and \(q_r=(2,7,7,2,2,7)\) in pairwise plus/minus order, the exact rates are \(\Delta_2=7/6,\ \Delta_3=1/3,\ \Delta_7=5/6\), with zero elsewhere. The right determinants and the three cross-cycle coefficients were checked by exact rational computation.

## 5. The real profile boundary

At \(a=d\) the unbumped section still gives the generic flag, but its affine support is not unique. Increase only the original label \((1+,\text{left }1)\) by \(\beta>0\). On a compact right band \(K\subset H_{12}\), the projection to receiver \(2+\) is twice the actual right vector and \(X_{2+}=X_{1+}+d\). Thus the right deficit is canceled by the high left label-1 shift \(a=d\), and the perturbation supplies a new width-\(\beta\) strip below that receiver's low left label-1 threshold. At a compact sufficiently high interval of total thresholds, this strip lies inside the named low positive domain and is detected by the receiver's own left strict-section inverse. Equivalently, on the low first coefficient the contributions lie in the sum of the \(S_1\) upper cut and the opposite \(S_3\) upper cut, both disjoint from the new strip in the same pair frame. The right band projection commutes with the receiving score cuts.

The strict \(2+\) contribution is unchanged by that individual source shift. Independent right and left rank laws give an extra rank at least \(c\beta\) on the chosen threshold interval. Thus \(J(\beta)-J_{\rm section}(\beta)\ge c'\beta\) although the affine section supports \(J\) at zero. This proves nondifferentiability. For \(a>d\) the same test gives strict flag enlargement already at \(\beta=0\).

## 6. At the boundary, the geometric section can overstate the prime loss

Use the preceding three-switch right array, with \(0<t_1<t_2<t_3\), \(d=t_2-t_1\), plus columns
\[
 b_{1+}=(1,2,0)^t,\qquad b_{2+}=(1,1,1)^t,\qquad
 b_{3+}=(1,0,3)^t,
\]
and minus columns \(b_{j-}=e_j\). Write \(P_j=\{S_1\ge-t_j\}\), \(R_j=\{S_3\ge t_j\}\), and \(H_{12}=P_2\cap R_1\). This is the original primitive band with active right basis \(e_1,b_{2+},b_{3+}\); the two plus scores on the band satisfy \(X_{2+}=X_{1+}+d\). In particular \(X_{1+}<0\) on this band except on a rank-zero boundary.

For this example, change which high left column receives the full allowance. The low scores are
\[
 (S_1+U,\ S_2-U,\ S_3-V,\ S_1+V).
\]
On both labels of right pair \(1\), add \((a/2,a/2,0,a)\), and use the high left center \(a/2\). The high scores relative to this center have the same asymmetric form with parameters \(U,V+a/2\); take \(U>V+a/2>0\) and \(V>0\). Thus each left section is still on the actual primitive asymmetric cuts. Let \(P'_L=\{S_1\ge -V\}\), the low left cut on label \(4\). It lies in the corresponding high cut, \(\{S_1\ge -V-a/2\}\). The rational low and high flags satisfy \(G_L(t)\subseteq G_H(t)\subseteq G_L(t-a)\): work with a common nonzero \(q\) in the rational flags and compare scores label by label, using the full section if the requested threshold lies below its own center.

Set \(a=d\). The preceding right projection inequalities still give equality of the original summed flag and the strict-section flag at this parameter: apply the same generic replacements with zero right bump. Any receiving right advantage on the high-to-low transfers is at least \(d\) at zero bump, and the other transfers require no positive left delay. It follows that the mean \(\mu=J/m\), \(m=6\), is the mean of the summed score on the strict section. No differentiability or positive right bump is asserted at this boundary.

Take \(q_{2+}=7\) and \(q_r=2\) for the other five right labels. The right sector determinants are \(-1,3,3,1\), all units at \(7\). The only strict \(7\)-loss therefore comes from the low label-\(4\) direction on \(P_{2}\boxtimes P'_L\) in receiver \(2+\):
\[
 \delta_7=r(P_2)\,r(P'_L).
\]

### An exact-score replacement on a primitive rectangle

Remove \(H_{12}\boxtimes P'_L\) from the domain of the column \((2+,4)\), and add precisely this rectangle to the domain of the original column \((1+,4)\). The receiver's remaining right domain on that left cut is \(P_1\). The source's added right band is disjoint from its original \(P_1\) domain, and the two terms in its new domain are a primitive direct sum. All other source domains are unchanged. This is a replacement of one selected primitive rectangle between actual column domains, not saturation of its output.

The total score on the rectangle does not change:
\[
 X_{1+}+(S_1+V+a)=X_{2+}+(S_1+V).
\]
The two appearances of \(S_1\) on opposite ends refer to their respective physical supports. In particular the total geometric rank distribution of the score over the selected section is unchanged.

Put \(x=(1,0)^t,\ y=(1,2)^t,\ z=(1,7)^t\) in the left coefficient plane. On the original primitive cell \(H_{12}\boxtimes P'_L\), the strict six-column matrix has columns
\[
 e_1\otimes x,\ e_1\otimes y,\ b_{2+}\otimes x,\ b_{2+}\otimes z,\
 b_{3+}\otimes x,\ b_{3+}\otimes y.
\]
Replace only the fourth column by \(b_{1+}\otimes y\). In the actual right basis on this band,
\[
 b_{1+}=-\tfrac13e_1+2b_{2+}-\tfrac23 b_{3+}.
\]
The terms in \(e_1\otimes y\) and \(b_{3+}\otimes y\) are the other two selected label-\(4\) witnesses on the same rectangle; they are present on their original cuts. Subtract them using the displayed \(7\)-adic units. The new direction in receiver \(2+\) is \(2y\), while \(x\) remains present. This computation uses the named primitive rectangle and works modulo every \(7^n\).

For an exact coefficient certificate, the original determinant is \(252=3^2\cdot2\cdot7\cdot2\) and the replaced determinant is \(144=3^2\cdot2\cdot4\cdot2\). Their ranks modulo \(7\) are \(5\) and \(6\), respectively. Thus their clipped \(7\)-deficiencies are \(1\) and \(0\) per unit rank of the primitive cell at every positive depth. The right strict section is an isomorphism at \(7\); in these right coordinates \(H_{12}\) is a primitive direct summand of each of the three receiving right cuts. In receiver \(2+\), the asymmetric left calculation splits off \(P'_L\) and has unimodular complementary blocks. The right expansion and the left subtraction therefore change no other \(7\)-index. The resulting section is generically invertible, has an actual raw integral image, and its uncapped \(7\)-index is exactly
\[
 \delta'_7=\delta_7-r(H_{12})\,r(P'_L)=r(P_1)\,r(P'_L)<\delta_7.
\]

### Comparison with the actual summed cut

Use the true single summed cut of [AP-007.24b §§1–3](one-cut-formula-for-the-full-mixed-determinant.md#1-statement) on \(N\) disjoint copies, at level \(N\mu-N^{3/4}\) and depth \(n_N=\lceil N^{5/4}\rceil\). This test does not require the separate endpoint derivatives or an exact frequency profile. Take the tensor map of the replaced primitive section and then intersect each of its original column domains with this actual summed cut.

The rank of the omitted part is \(O(MN^{-1/2})\), \(M=m^N\). Indeed, weight each one-slot domain by its rank divided by \(m\), and use the conditional score law on that domain. A domain that is a disjoint sum of rectangles contributes the corresponding rank-weighted mixture. The moved rectangle has exactly the same total score as the removed one. Hence the mixture is the strict-section law, with mean \(\mu\) and finite variance. The disjoint slots give a sum of independent copies, and Chebyshev at distance \(N^{3/4}\) proves the stated loss of rank. This is a sum of ranks on the single selected section, not a sum of bounds over all input flags outside it.

At depth \(n_N\), shrinking the primitive source domains loses at most \(n_N\) times the omitted rank in image length. The raw tensor image of the replaced section has total uncapped index \(Nm^{N-1}\delta'_7\) by [AP-007.5c (3)](primitive-products-at-every-depth.md#1-statement), which bounds its clipped deficiency. Its admitted part is contained in the original summed-cut image on the very same labels. Thus the original cut loss \(e_{7,n_N}\) satisfies
\[
 \frac{e_{7,n_N}}{Nm^{N-1}}
 \le \delta'_7+\frac{O(n_N M N^{-1/2})}{Nm^{N-1}}
 =\delta'_7+O(N^{-1/4}).
\]
The normalization and the limit in AP-007.24b give
\[
 \Delta_7\le r(P_1)\,r(P'_L)
          < r(P_2)\,r(P'_L)=\delta_7 .
\]
This is a primewise obstruction to reading the critical arithmetic from the original strict section even though its generic summed flag is correct. The change need not lower the loss at other primes, no equality for \(\Delta_7\) is asserted, and it does not refute the sharp mixed determinant inequality.

The installed dependencies were checked at [commit 30876d7d](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/30876d7dcf979d25e136df0f455fdb39b1fec2d8). The boundary swap need not preserve the separate label weights. Neither example classifies arbitrary incompatible cycles.

