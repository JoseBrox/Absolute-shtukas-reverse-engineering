# An absolute calibration for a marked clipped quotient

**AP-007.25r.** A primitive quotient built from two original affine signed tails and one original middle cut admits an absolute calibration in the *selected split log covolume* of AP-007.20c, whose negative is the degree. This chosen normalization is anchored on the same marked coefficient chart at the real place. Its raw prime-depth losses use the original maps, including the possibly nonprimitive sum left after transport. In the finite original plane words a separate spectral argument gives a collective absolute calibration for any fixed diagram of clipped pieces. The incumbent AP-006.5 comparisons below only bound an arithmetic index; they do not identify its absolute origin with this selected normalization. Neither conclusion assumes alignment of the elementary magnitudes.

## 1. Two true opposite affine tails and the original third cut

Use \(N\ge2\) independent copies of the three complementary paths of [AP-007.20d §1](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). Put \(D=2^N\). The actual products of the zero-cut graph maps give a chart \(A_N^D\) with one residual object \(A_N\) of rank \(a=1/D\). Use directions \(e_0,e_1,e_0+e_1\) for the three marked lines on every factor. We fix the chart of the first two directions. All products of the zero-cut graph and its inverse are primitive maps at each depth by [AP-007.5c (1)–(2)](primitive-products-at-every-depth.md#1-statement). In particular this is a chart of the original marks, not a reconstruction from marginal ranks.

Write \(X_1,\ldots,X_N\) for the first arm's original scores on the separate factors in the common frame of the opposite pair; in that frame the second arm has the scores \(-X_j\). The variables are independent \(N(0,\sigma^2)\), with \(\sigma^2=2\log2\). For any \(\tau>0\) take the genuine elementary sum cuts
\[
 P_1=\{N^{-1/2}\textstyle\sum_j X_j\ge\tau\},\qquad
 P_2=\{-N^{-1/2}\textstyle\sum_j X_j\ge\tau\}.
\]
Put \(P=P_1+P_2\). They are disjoint in the pair frame and the sum is primitive, including at the finite levels. Set \(Z\) equal to the **original third middle cut on slot \(1\)** with all other slots full. Let \(E=P+Z\) denote the primitive terminal object; in the arithmetic calculation keep the actual raw sum, not its saturation.

The first two tails split over the original pair frame's \(N\) zero-sign coordinates. For example, their joint intersections with any sign word are given by the one-frame joint rule, and the sum over the sign cells has the full rank and finite length of the input. Take a fixed spectator word \(w\) on slots \(2,\dots,N\). In the two coefficients of slot \(1\) write the part of \(P\) as
\[
              X_{0,w}e_0\ \oplus\ X_{1,w}e_1,\qquad
              X_{b,w}\subseteq A_N.
\]
The labels \(X_{b,w}\) are the actual intersections just described, pulled back by the original graph products. They may differ; no identification of their magnitudes is used. Write \(C_w=X_{0,w}+X_{1,w}\) for the generic sum, and \(\Lambda C_w\) for its primitive lift. In the same spectator word the original \(Z\) is \(\Delta A_N\) for \(\Delta=e_0+e_1\). Hence
\[
           E_w=\Delta A_N\ \oplus\ e_0 C_w.                            \tag{1}
\]
The change to \((\Delta,e_0)\) is a single integral unimodular change on the first slot, carrying, rather than resetting, a metric. The formula follows from \(e_1v=\Delta v-e_0v\). In particular on **raw** integral inputs the second summand of (1) is \(e_0(\Lambda X_{0,w}+\Lambda X_{1,w})\), before taking its primitive hull. This proves that \(P\) and \(E\) are split with their actual labels, including cases where \(E\) is not full.

Let \(\rho=r(E/P)\), let \(q=1-\Phi(\tau/\sigma)\) for the standard normal distribution function \(\Phi\), and distinguish this \(q\) from any integer coefficient. Then \(r(P)=2q\), and
\[
       \rho=\tfrac12-\sum_w r(X_{0,w}\cap X_{1,w})
                         \ge\tfrac12-q>0.                             \tag{2}
\]
Indeed the third graph has rank \(1/2\); its intersection with \(P\) in the word \(w\) is the copy of the actual intersection of the two residual labels. The inequality uses \(r(X_{0,w}\cap X_{1,w})\le\tfrac12(r(X_{0,w})+r(X_{1,w}))\).

The limiting rank also follows without aligning the three magnitudes. Drop only the first slot's contribution from the two tails, leaving the full first slot. Let \(P_0\) be that comparator. In the actual opposite pair law, translating the union of the two tails by \(X_1\) changes a set of real thresholds of length at most \(2|X_1|\). Conditioning on \(X_1\) and using the Gaussian density bound for the other \(N-1\) slots gives
\[
                  d_{\rm rk}(P,P_0)\le 2/(\pi\sqrt{N-1}).
\]
Since \(P_0\) has a full first slot, \(r(Z\cap P_0)=r(P_0)/2=q+O_\tau(N^{-1})\) by the primitive product calculation. An intersection changes rank by at most the rank distance of its varying input. Consequently
\[
      \rho=\tfrac12-q+O_\tau(N^{-1/2}),\qquad
      r(E)=\tfrac12+q+O_\tau(N^{-1/2}).                                 \tag{3}
\]
The released tail was used for this rank comparison only.

## 2. A selected absolute value and its real metric comparison

Fix one relative determinant assignment of [AP-007.20b](relative-real-determinants-and-changes-of-integral-model.md), and use the selected split degree \(f^\circ\) of [AP-007.20c](an-absolute-product-degree-for-split-relations.md#1-formula-and-scope), whose one-row origins are zero. Give the original paired coefficient chart the reference covariance \(I_D\). The diagram (1) is nested at each spectator word because \(C_w\subseteq A_N\). The primitive generator \(\Delta\) has norm \(\sqrt2\) in this reference metric, and the two-column primitive space of \((\Delta,e_0)\) has covolume one. The exact nested formula AP-007.20c (4) and additivity over the spectator words give
\[
 \begin{split}
 f^\circ(P;I_D)&=0,\\
 \mathsf h^\circ(E/P;I_D)
   &:=f^\circ(E;I_D)-f^\circ(P;I_D)
      =\frac{\log2}{2}\sum_w(a-r(C_w))
      =\frac{\log2}{2}(1-r(E)).
 \end{split}                                                         \tag{4}
\]
This is an absolute calibration of the determinant line of this quotient in the selected system. It is independent of the split presentation of its two terms. Under a common integral unimodular change of the coefficient chart one transports the metric, so both terms are unchanged by the coordinate law. Resetting the covariance to \(I\) in a different chart is not such a transport. Nor is (4) an assertion of a projection equality for the incumbent AP-006.5 degree.

For the common symmetric metric let
\[
          c=2/\sqrt3,\qquad
          Q=\frac1{\sqrt3}\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
          \qquad Q_N=Q^{\otimes N}.
\]
This replaces the reference covariance by \(Q_N^{-1}\). If \(W\subset A_N^D\) is any of the displayed split objects, every scalar coordinate projection of every rational row change of \(W\) has rank at most \(a\), because the common residual subobject \(A_N\) is closed under rational scalar operations. In [AP-007.20b (7)](relative-real-determinants-and-changes-of-integral-model.md#2-a-uniform-estimate-on-changing-the-metric), the rank-profile coordinates for this actual object therefore satisfy \(0\le z_j\le1/D\) after rational congruence, not merely \(z_j\le1\). This estimate is also valid before the invariant mean: tensoring with the auxiliary object multiplies the projection ranks and the normalizing denominator by the same rank.

The log singular values for comparing these metrics are \(x_j=(\log3/4)\sum_{\nu=1}^N\varepsilon_\nu\), counted with their tensor multiplicities. With the uniform measure on the \(D\) eigenslots, set \(u_j=D z_j\). Then \(0\le u_j\le1\), \(\mathbb E u=r(W)\), \(\mathbb E x=0\), and \(\mathbb E x^2=N(\log3)^2/16\). Hence
\[
       \left|\sum_j z_jx_j\right|
          \le \frac{\log3}{4}\sqrt{N\,r(W)(1-r(W))}.
\]
Apply the same argument to the inverse comparison for the other inequality. By the metric cocycle of AP-007.20c, this gives
\[
\begin{aligned}
 &\left|\mathsf h^\circ(E/P;Q_N^{-1})-\mathsf h^\circ(E/P;I_D)\right|\\
 &\qquad\le\frac{\log3}{4}\sqrt N
       \big(\sqrt{r(E)(1-r(E))}+\sqrt{r(P)(1-r(P))}\big).
\end{aligned}               \tag{5}
\]
In particular the common-metric selected quotient value divided by \(N\) tends to zero, while its precise dephased anchor (4) tends to \((\log2/2)(1/2-q)\) by (3). There is no claim that the unscaled common-metric value has the same limit as the anchor.

## 3. Exact prime-depth scaling on the same quotient

For a nonzero integer \(b\), let \(L_{p,h}(b)\) be the raw image of the original input \(b\Lambda_p Z\) in the depth-\(h\) reduction of \(\Lambda_p E/\Lambda_p P\). Set
\[
 e_{p,h}(b)=h\rho-w_{p,h}(L_{p,h}(b)),
\]
and use \(e_{p,0}=0\). Formula (1) identifies the background \(e_{p,h}(1)\) with the sum, over the actual spectator words, of the capped deficiencies of \(\Lambda_pX_{0,w}+\Lambda_pX_{1,w}\) in \(\Lambda_p C_w\). This is a raw sum. In particular no generic graph complement was used to replace it at finite precision.

There is an exact scale law, for \(v=v_p(b)\):
\[
                   e_{p,h}(b)=
             \rho\min(h,v)+e_{p,(h-v)_+}(1).                          \tag{6}
\]
Indeed the primitive quotient \(\Lambda_p E/\Lambda_p P\) is torsion-free, and multiplication by \(p^v\) identifies its depth-\((h-v)_+\) image window with the corresponding part of the depth-\(h\) window. A prime-to-\(p\) unit preserves the actual local image. This gives (6) also when the unscaled raw image is not primitive.

For a uniform bound on the unscaled remainder use **only the inequalities** of [AP-006.5 (1), (5)](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#1-statement), on the original native elementary sum map \([1\ 1\ 1]\) from \(P_1\oplus P_2\oplus Z\). Its inputs are three original elementary cuts on the same original physical word. The upper calibration AP-006.5 (1) gives at most \((\log2)/2\) for each at unit covariance. The image and kernel heights in that inequality's degree are nonnegative, and the largest real singular value of the row is \(\sqrt3\). AP-006.5 (5) therefore bounds the total integral index of the actual three-input sum by
\[
                       C_0=\tfrac32\log2+\tfrac12\log3.
\]
Since \(P_1+P_2\) is already primitive, passing to the actual quotient by \(P\) gives the same background image index. Thus \(\sum_p e_{p,h}(1)\log p\le C_0\) at every depth. This use of AP-006.5 compares arithmetic indices; it does not identify its degree with the selected \(f^\circ\) in (4).

For example take \(b_N=2^{\lfloor\alpha N\rfloor}7^{\lfloor\beta N\rfloor}\), \(\alpha,\beta\ge0\), and any integer \(h_N\ge\max(\lfloor\alpha N\rfloor,\lfloor\beta N\rfloor)\). By (3) and (6) the normalized lengths \(e_{2,h_N}(b_N)/N\) and \(e_{7,h_N}(b_N)/N\) tend to \(\alpha(1/2-q)\) and \(\beta(1/2-q)\), respectively. The total weighted contribution of the other primes is \(O(1)\) before division by \(N\). These are the raw losses of the same original quotient having the exact real anchor (4).

## 4. Absolute calibration on fixed diagrams of the finite original plane words

Here is a separate finite result with no selected invariant mean. Use the actual integral coefficient lattice of [CP114-R](../intrinsic-comparison/reflected-cuts.md) and [CP115-D](../intrinsic-comparison/strict-tail.md), namely \(E_N=(\mathbb Z^2)^{\otimes N}\) with its named original lines and true linearly scored word cuts. Put \(D=2^N\) and give \(m\) rows the common metric \(I_m\otimes Q_N\). Write \(h\) for the ordinary log covolume of a primitive integral subspace in this finite realization, and fix \(a_0=\tfrac12\log3\). In any original split pair basis, the Gram matrix of \(Q\) has eigenlogs \(+a_0,-a_0\). The same is true in the common standard pair. On \(m\) rows the eigenlogs have the list \(a_0\sum_{j=1}^N\varepsilon_j\) with equal tensor multiplicities and \(m\) repeats.

For any real \(r\)-plane, the difference between log covolumes in this metric and in the metric making the chosen word basis orthonormal lies between half the sums of the bottom and top \(r\) log eigenvalues, by exterior powers. In particular its absolute value is at most
\[
                      m D\,a_0\sqrt N/4,                            \tag{7}
\]
using \(\mathbb E|\sum\varepsilon_j|\le\sqrt N\) and symmetry. Any primitive integral lattice in the common orthonormal ambient has covolume at least one, by its nonzero integral Plücker coordinates. Thus (7) gives a universal lower bound \(h\ge-m D a_0\sqrt N/4\). For each original clipped input, its **own original integral word basis** is orthonormal in its pair reference, so (7) gives the two-sided absolute bound \(|h|\le D a_0\sqrt N/4\) in the common metric. This last assertion is about literal finite words, not about an abstract Gaussian one-row cut.

For any fixed finite diagram formed using these inputs, fixed integral scalar row maps, sums, constrained kernels and primitive quotients, all the primitive log covolumes are \(O(D\sqrt N)\), and the sum of the **uncapped** log saturation indices at each fixed map is \(O(D\sqrt N)\), uniformly in the clipping thresholds and in the score weights. To prove closure take \(T=gS\) primitive with actual raw image \(g\Lambda S\), and put \(K=S\cap\ker g\). Exact finite coarea and the operator bound give
\[
 h(T)+h(K)+\log[\Lambda T:g\Lambda S]
                      \le h(S)+r(T)\log^+\|g\|.                      \tag{8}
\]
The scalar row map has the displayed operator norm because physical metrics are identical in the input and target. Use (7) for each unknown primitive term and the nonnegativity of the logarithmic index. For a sum this also follows from the addition map on the two original domains; its kernel is the diagonal of their intersection, introducing only a fixed norm factor. A primitive quotient height is the difference of the two primitive heights. This proves closure by a finite induction, with a bound depending on the operation diagram, not on \(N\). For a formulation that consumes \(S\) and keeps both \(K,T\), add \(mD a_0\sqrt N/4\) to \(h(S)\) in \(m\) ambient rows and count the newly used output rows in (8). This avoids counting the same source twice. In particular the rate per factor and physical coordinate tends to zero. Raw finite indices enter with the **positive** sign in (8); replacing the raw image by its saturation would erase exactly the term being estimated.

If a subsequent step inherits a raw model \(A\subseteq\Lambda S\) from a preceding step, do not replace it by \(\Lambda S\). The extra image index \([g\Lambda S:gA]\) is bounded by \([\Lambda S:A]\), by the natural surjection of quotients. The extra kernel index \([\Lambda K:A\cap\Lambda K]\) is bounded by the same inherited index, by inclusion into that quotient. These hold primewise and also bound capped lengths. Thus a fixed finite diagram can keep its raw witnesses throughout; the previous finite charges are carried, not reset.

For growing menus a rank-sensitive version is sometimes better. Choose one actual basis from the labelled raw columns of an image \(V\), or choose a basis of a primitive grade by projecting actual current columns off its predecessor. Let \(k_i\) be its labelled counts, \(r=\sum_i k_i>0\), and let \(b_i\) be the integral row vector of label \(i\). Within each group the selected words are a literal subset of one original orthonormal word basis in its pair chart. The mean of the top \(k\) members of the eigenlog list above is at most \(a_0\sqrt{2N\log(D/k)}\): apply Jensen to the exponential moment on that subset and use \((\cosh t)^N\le e^{Nt^2/2}\). Gram determinants of the selected groups multiply as an **upper** bound by orthogonal projection, including the projection to the primitive quotient. The lattice index of the actual raw image divides the index of this selected lattice. Thus for the image or grade \(W\),
\[
 h(W)+\log[\Lambda W:\mathrm{raw}]
   \le \sum_i k_i\log\|b_i\|
        +\frac{a_0 r}{2}
          \sqrt{2N\!\left[\log(D/r)+H_{\rm Sh}(k/r)\right]}.           \tag{9}
\]
Here \(H_{\rm Sh}\) is the entropy of the **one selected actual** profile; the bound follows from Jensen after summing the group estimates. There is no claim that the profile can be chosen independently at each prime or meets any unspecified supporting-price condition. For a plain image, the same extremal spectral argument in the common integral ambient gives the lower bound \(h(V)\ge-(a_0r/2)\sqrt{2N\log(mD/r)}\). Together these imply a rank-normalized zero index rate per factor when these logarithmic dilution terms and the weighted coefficient log charge per rank are \(o(N)\). For arbitrary primitive grades the universal bound via (7) and the two surrounding heights remains valid, but this rank-sensitive lower bound need not: the orthogonal quotient of a nearly full coordinate hyperplane can have a very short primitive generator.

## 5. Why the dephasing and raw marks matter

The order \(\sqrt N D\) in the absolute finite comparison cannot be removed uniformly even if the common product metric may vary by slot. Take the three original flat cuts allowing at most \(k\) low signs, and arbitrary determinant-one positive forms \(G_j\) at the sites. In the \(i\)-th original pair basis the two triangular Gram pivots on site \(j\) are \(A_{ij}=\|\ell_i\|_{G_j}^2\) and \(A_{ij}^{-1}\), since the pair basis is unimodular. The triangular tensor factor preserves any downset. Counting the words with a given site high minus those with that site low gives exactly \(\binom{N-1}{k}\). Therefore
\[
                  h_i=\tfrac12\binom{N-1}{k}\sum_j\log A_{ij}.
\]
On a single site, writing \(A=\|e_0\|^2\), \(B=\|e_1\|^2\), \(C=\|e_0+e_1\|^2\) and \(u=\sqrt{AB}\), the unit determinant condition gives \(u\ge1\) and
\[
 ABC\ge 2u^2(u-\sqrt{u^2-1})\ge c^3 .
\]
The first inequality uses \(A+B\ge2u\); the last follows by differentiating \(2\log u-\operatorname{arcosh}u\), whose minimum is at \(u=c\). Equality holds in \(Q\). Hence
\[
                 \max_i h_i\ge
             \tfrac12 N\binom{N-1}{k}\log c ,
\]
with equality for the common \(Q_N\). For the central cut, or \(k=N/2+O(\sqrt N)\) at a fixed standardized level, this is of order \(D\sqrt N\). Thus the finite dephased rate is a per-factor rate, not a simultaneous bounded unscaled height \(h/D\). Uniform rank shifts that keep the full height bounded cannot remove this divergence, since the full height in these metrics is zero.

Nor do the individual real spectra determine the raw arithmetic. As a finite check on the three original arms, take the weights \((2,2,2,4)\) and \((1,4,4,5)\) on four sites, at the same thresholds \((1,5,5)\). Both have labelled ranks \((8,4,4)\) and identical three individual \(Q^{\otimes4}\) Gram spectra, but the Smith tuple of the raw all-three sum is \((1^{15},2)\) in the first case and \((1^{16})\) in the second. In the projected Pascal calculation on the actual third columns \(0,1,2,4\), the remaining rows are \(7,9,10,12\) versus \(6,7,10,12\), respectively. Their determinants are \(-2\) and a unit, with all earlier removed pivots units. These are original finite marked words, not a change of integral model inferred from covariance. Exact finite controls checked these two raw Smith tuples and all three individual characteristic polynomials, as well as 60 flat Gram/minimax and 45 split/scale calculations through five physical slots.

The two settings in this note are distinct. The finite theorem uses a literal integral coefficient lattice and an ordinary common Euclidean form, while the rebuilt quotient uses an AP-007.20c **selected** absolute reference with a relative metric comparison. Neither gives the absolute height of an arbitrary rebuilt clipped object, removes the need for joint raw incidences, or proves the unrestricted exponentially labelled determinant comparison of AP-007.24c.
