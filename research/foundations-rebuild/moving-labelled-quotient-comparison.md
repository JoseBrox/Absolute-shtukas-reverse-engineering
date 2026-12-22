# Moving labelled quotient charts and a visible boundary

**AP-007.26j.2.** It replaces the identical stable quotient columns of [the common-boundary prefix theorem](primitive-priced-prefixes-through-a-common-boundary.md) by genuinely changing original labelled maps. The quotient identifications follow from a checkable signed circuit test, not from already assuming equality of the literal full windows. Boundary maps remain visible. A new arbitrary full shear that erased the boundary discrepancy would in general change the comparison being tested.

The argument takes place on actual verified primitive native charts of the original affine windows, and may be integrated over their simultaneous primitive scalar cells. It does not infer a joint scalar distribution for unrelated flags. Coordinate words label original offer occurrences; different occurrences can have the same original price name. Sign adjustments to a source occurrence use its existing additive inverse and do not change its name or price.

## 1. Integral alignment of a changing labelled totally unimodular quotient

For each window \(i\), let \(M_i\) be its actual primitive output chart, \(V_i\) its fixed primitive marked boundary, and \(Q_i=M_i/V_i\), of rank \(r\). Suppose the chosen stable original occurrences have the same label indexing and the same **labelled vector matroid** in their actual quotient images. The quotient coefficient arrays in the supplied native integral bases are totally unimodular (all square minors in \(\{0,\pm1\}\)) and span the full quotient. Typical examples are differently rooted original incidence charts of the same labelled graph. A mere list of coinciding ranks along one old price order is not the same hypothesis.

Choose a common original independent basis of occurrence columns, and write \(B_i\) for its basis matrix in \(Q_i\). It is unimodular. In its basis coordinates the remaining columns are a matrix \(X_i\), and every minor of \(X_i\) is \(0,\pm1\): complete such a minor by the appropriate retained basis columns to a full-size minor of the original array. The labelled matroid determines the zero pattern of \(X_i\), since a nonzero entry is exactly a possible indicated basis replacement. Thus the bipartite graph of nonzero entries agrees across windows.

The ratio of the two signs at any corresponding nonzero entry is in \(\{\pm1\}\). On an induced cycle of this bipartite support there are exactly two matching terms in the associated square minor. Their terms are both of absolute value one, and total unimodularity forces cancellation. The product of entry signs along the cycle is therefore the same for all the arrays. Every cycle is a sum of induced cycles by cutting along chords, so the ratio signs have product one around every cycle. Propagate signs from a spanning tree of each component. This gives
\[
             X_i=D_i X_0 S_i
\]
with diagonal row and column signs \(D_i,S_i\), respectively. A zero column has a harmless free sign. The **actual integral quotient map**
\[
                         \Phi_i^Q=B_0 D_i B_i^{-1}                 \tag{1}
\]
now carries each original quotient occurrence to its reference column with a specified source sign (and carries each basis occurrence with the corresponding row sign). All prime powers see this same integer isomorphism. The use of a matroid here is a certificate for this original map, not a reconstruction of actual lifts from ranks. A given finite chart can instead verify (1) directly on fundamental replacements and original named generators.

The row and column sign solution on each component is unique up to a common sign there. If a prescribed signed comparison has an actual orientation anchor in each such component, those anchors fix the remaining choices. With a single reference the resulting matching maps glue by \(\Phi_j^{-1}\Phi_i\). Without these anchors, the proof specifies permitted additive source sign choices; it does not assert that arbitrary independently chosen *signed* pairwise identifications agree. A name with a physically imposed orientation not permitted to change should be checked against those signs.

**Metric transport.** No new orthogonal metric is attached when identifying the quotient. In the native coordinate norms the matrices \(B_i\) and their inverses have entries \(0,\pm1\) by the unit determinant and cofactor bounds, so \(\|\Phi_i^Q\|,\|(\Phi_i^Q)^{-1}\|\le r^2\). Use the actual given split coordinate charts of the visible boundaries to extend the comparison by the prescribed boundary identification, with **no** extra boundary shear. Its coordinate full-volume determinant is a unit. Relative to other supplied native positive metrics one retains their actual volume factors and singular-value bounds. For any primitive quotient prefix of corank \(c\), the logarithmic Jacobian distortion in the fixed metrics differs from the full logarithmic determinant by at most \(c\log \kappa\), where \(\kappa\) bounds the operator norms of the actual map and its inverse in those metrics. This is quotient coarea, using the induced orthogonal quotient and its inverse. In particular it is not an assertion that all small prefixes are near-isometric.

A stronger check applies when the actual comparison differs from a specified real isometry by rank at most \(u\). On the kernel of that difference its squared norm form is exactly the original form. The positive and negative indices of the difference of the squared norm forms are each at most \(u\) (a definite subspace cannot meet that kernel). Hence at most \(u\) singular values exceed one and at most \(u\) are below one. On **every** restricted wedge the logarithmic Jacobian lies between \(-u\log\kappa\) and \(u\log\kappa\) by the singular-value bounds. The native moving-root example below is rank one away from the actual coordinate isometry, without any reset of its counting metric.

## 2. The exact visible-boundary obstruction

After (1) and the given extension, work in one common actual split chart \(M=Q\oplus V\), with \(V\) the visible primitive boundary. All transported stable original occurrences have the same quotient head \(b_e\), using the explicit permitted source signs. Their boundary tails may still differ. The other original occurrences are actual boundary offers. Fix any original price order and use a common greedy quotient basis through its prefixes; it is available in every window by (1). For a prefix \(j\) let \(Q_j\) be its actual primitive quotient span and let \(E_i:Q_j\to M\) be the integral section formed from those *actual* selected stable lifts in window \(i\). Use the corresponding reference \(E_0\) and set \(\delta_i=E_i-E_0:Q_j\to V\). Write \(R_{i,j}=I_i(S_j)\cap V\), where \(I_i(S_j)\) is the original raw prefix image. Then there is a literal direct sum
\[
                             I_i(S_j)=E_iQ_j\oplus R_{i,j}.
\]
It follows from the actual quotient basis, not from saturation. The boundary subgroup is obtained by subtracting that basis from the other original stable columns and keeping the true residual columns and the original boundary offers.

An element \(E_0x+v\) belongs to the literal common prefix if and only if
\[
                 x\in Q_j,\qquad v-\delta_i(x)\in R_{i,j}
                                              \text{ for every }i .
\]
Equivalently the exact projected common lattice is the kernel of
\[
 \partial_j:Q_j\longrightarrow
        \operatorname{coker}\!\left(V\longrightarrow
                       \bigoplus_i V/R_{i,j}\right),\qquad
   x\longmapsto(\delta_i(x)\bmod R_{i,j})_i .                         \tag{2}
\]
The shared boundary in the kernel of that projection is \(\bigcap_i R_{i,j}\). This is an equation among the original actual residual lifts. Fresh common reductions require the corresponding equations on the *ordinary reduced output module*; one must not simply replace the integral image of \(\ker\partial_j\) by a fresh kernel. Even if every quotient matching and every individual quotient prefix is primitive, (2) can be nontrivial.

For example, if \(\delta_i(Q_j)\subset\operatorname{Sat}_V R_{i,j}\) for all \(i\), then the saturated rational common prefix is
\(E_0 Q_j\oplus Z_j\), \(Z_j=\bigcap_i\operatorname{Sat}_V R_{i,j}\).
The exact raw index in this saturation is
\[
                [Z_j:\bigcap_i R_{i,j}]\ |\operatorname{im}\partial_j| .        \tag{3}
\]
This follows from the above kernel/image sequence. In particular there are two different costs even when all quotient flags match: the boundary intersection and the compatibility of the different original lifts over that boundary.

## 3. A structural small-rank repair, together with the actual price metric

Fix one original price order, or one region of price space with a fixed greedy reference forest. The nested quotient prefixes use the restrictions of one integral reference section from that forest. The following certificate does not postulate short jointly priced lifts. Use the same primitive boundary \(V\) of rank \(k\) in the shared chart. Require one surjective integral map \(\chi:Q\to\mathbb Z^t\) such that its array on the reference stable occurrences is totally unimodular. Require the transported boundary-tail differences to factor **exactly** through \(\chi\) on the actual original stable occurrences:
\[
                       a_{i,e}-a_{0,e}=d_i\chi(b_e)\qquad
                              (d_i:\mathbb Z^t\to V\text{ integral}).            \tag{4}
\]
Here \(a_{i,e}\) denotes the entire transported original column, not only its quotient. It suffices in one fixed order cone to take a primitive separator supported on the actual differing forest pivots, with the corresponding restricted factorization. The all-orders statement uses (4) on all of the relevant stable occurrences. A congruence version of (4) by itself would not give the same *short unscaled* source lifts below.

The residuals can be certified structurally as follows. In the reference actual chart suppose the stable columns are unit graph differences and anchors off the boundary, as in [AP26I](primitive-priced-prefixes-through-a-common-boundary.md), and the varying boundary offers form weighted signed edges/anchors in \(V\), with one common integer \(m\) that clears the actual scaled edge and anchor denominators in the chosen residual tree lift formulas (for unit gauges \(2\) times the least common multiple of the weights suffices, including the factor needed for a negative signed cycle). For the index assertion alone, it suffices that \(m\operatorname{Sat} R_{i,j}\subseteq R_{i,j}\) throughout. The short-source estimate below uses the stronger tree-lift certificate, not just the abstract conductor. For instance, two consecutive odd anchor scales \(n\) and \(n+2\) in rank one have conductor one, but an integral expression of one requires a coefficient of magnitude at least \((n-1)/2\). After contracting the boundary choose the quotient forest on that actual graph. Subtracting the stable pivot path from an off-tree stable column yields exactly the same boundary remainder in every transported window, because the two terms in (4) cancel on a quotient relation. Thus the adjusted residuals are still actual unit boundary edges/anchors, together with actual declared variable boundary offers. Unit tree flows plus an anchor or one negative cycle give
\[
                         m\,\operatorname{Sat} R_{i,j}\subseteq R_{i,j}.
\]
Finally require that \(d_i\chi(Q_j)\subseteq\operatorname{Sat}R_{i,j}\) for each relevant prefix. This is a true birth condition, for example certified by a co-named original boundary guard on each potentially affected stable occurrence, so that its needed boundary direction is already in the primitive residual component when its original name first enters. One can check it by the same component equations. Without this condition even rational common quotient ranks can shrink.

Because \(\chi\) of the actual prefix columns is totally unimodular, \(\chi(Q_j)\) is primitive in \(\mathbb Z^t\). Hence for \(x\in Q_j\) with \(\chi x\in m\mathbb Z^t\), one has \(\chi x=m\chi y\) with \(y\in Q_j\). Therefore \(\delta_i(x)=m\delta_i(y)\in R_{i,j}\). This proves, for the complement \(E_0(Q)\) given by the reference forest and the full raw chart taken to be \(M\), that the fixed index modification
\[
                   L'=E_0\chi^{-1}(m\mathbb Z^t)\oplus m V                       \tag{5}
\]
has \(L'\cap(E_0 Q_j\oplus Z_j)\subseteq I(S_j)\) at every prefix in this order. The quotient and boundary caps of (5) are literally \(t+k\) copies of \(\min(h,v_p m)\) in the full primitive chart. A fixed preliminary raw inclusion in a larger ambient lattice gives its separate known Smith correction as in AP26D. We do not conflate (5) with the unconstrained literal meet if the latter admits additional vectors. The output lattice is the one actually chosen for this price-compatible comparison; it pays the stated explicit index \(m^{t+k}\).

For quantitative real control keep the original price convention: sum the squared counting energies in the original window sources, weighting an occurrence of name \(\ell\) by \(z_\ell^{-1}\), and use the one fixed transported target \(H\). Within the actual greedy quotient basis, greedily choose the \(\chi\)-pivots in the same price order. Every other pivot \(b_j\) subtracts a combination of **earlier** chosen \(\chi\)-pivots \(b_f\) with coefficients \(0,\pm1\), since the relevant primitive \(\chi\) array is totally unimodular. The resulting unscaled quotient vector \(u_j=b_j-\sum_f c_{fj} b_f\) has \(\chi u_j=0\). Its exact original lift, using those original occurrences, therefore has the same output \(E_0u_j\) in every window by (4). It uses only available original prefix names and needs no boundary correction. Together with the scaled \(m b_f\) and a basis of \(mV\) adapted to the primitive residual prefix flag \(Z_j\), these outputs form a true basis of (5). Indeed the \(\chi(b_f)\) form a primitive basis of the \(\chi\)-image, and the unscaled \(u_j\) generate its exact kernel in the original quotient basis.

For a normalized unscaled source column, multiply by \(z_j^{1/2}\), where \(z_j\) is the price at its actual birth. The original source correction on the earlier \(\chi\)-pivots has coefficients \(c_{fj}\sqrt{z_j/z_f}\), of magnitude at most one. After the allowed physical source signs have been included, the squared Gram determinant of all the unscaled common lifts is exactly that of
\[
                    s\,(I+C^*C)
\]
in these price-normalized columns, where \(s\) is the number of window copies and \(C\) has at most \(t\) rows. Thus the lift shear costs at most \(t\log(1+tr)\) in log squared volume, not \(r\log(1+t)\). This determinant calculation is done on the actual stacked source supports; a product of individual Hadamard bounds would lose the low-rank saving.

The \(t\) scaled pivots require correction \(m d_i\chi(b_f)\) in the true original residual image already at their births, and the \(k\) adapted boundary vectors use their actual residual prefix images. Use the tree flows on the boundary and expand each adjusted edge by the chosen actual original stable pivot path. As in AP26I, the primitive boundary flag admits an adapted basis of lengths \(k^{O(k)}\), by adjugate null vectors followed by a triangular integral basis in their rational flag. Writing \(B_{\rm tail}\ge1\) for a bound on the actual transported \(\|d_i\chi(b_f)\|\), these residual lifted lengths, after the birth-price normalization, cost at most
\[
   \sqrt{s}\,m\exp O\!\left(\log(2D)+\log B_{\rm tail}
                                      +k\log(2k)\right)
\]
each, where \(D=\operatorname{rk}M\) (or a bound on the original path length). Project off the already chosen stable source span and apply Hadamard only to these \(t+k\) columns. Thus the total price-corrected squared source-volume error beyond the specified original sum-of-windows baseline is at most
\[
    2(k+t)\log m+
    t\log(1+tr)+O\!\left((k+t)
               [\log(2D)+\log B_{\rm tail}+k\log(2k)]\right).
\]
Write \(h_H(M)\) for the log covolume of the full primitive output chart in the fixed target metric. As in AP26I, the actual constrained source section bounds the minimum lift energy, so the log determinant of the resulting output covariance is at least twice the log covolume of the chosen output lattice minus the log squared covolume of that section. This is a lower bound, not an equality of minimum and exhibited energies. Coarea in the same \(H\) cancels \(2(k+t)\log m\) against the actual output volume of (5), without erasing any prime cap or raw integral surcharge. This gives an \(O(t\log(1+tr)+(k+t)[\log(2D)+\log B_{\rm tail}+k\log(2k)])\) real allowance, plus the explicit \((r+k)\log s\) baseline for the sum convention. Caps remain the actual ones of (5). More explicitly, on each such cell \(\xi\), let \(d^\pi_\xi(\ell)\) be the increment of the common rational prefix rank at original name \(\ell\). With the same covariance \(C_{\cap,\xi}(z)\) and squared-energy convention as AP26I, the conclusion is
\[
\begin{gathered}
 \log\det C_{\cap,\xi}(z)-\sum_\ell d^\pi_\xi(\ell)\log z_\ell
   \ \ge\ 2h_H(M_\xi)-(r+k)\log s-E,\\
 E=O\!\left(t\log(1+tr)+(k+t)
       [\log(2D)+\log B_{\rm tail}+k\log(2k)]\right).
\end{gathered}
\]
On simultaneous primitive scalar cells this comparison applies to their actual prefix-increment completions. A fixed supported original profile dominated by the averaged common rational prefix ranks is paid by Abel summation exactly as in AP26I; it need not occur as an exact pointwise count. The complement given by the greedy reference forest can change with price order, while a fixed-forest cone retains the same complement. Thus the exponent and cap bounds are uniform over all qualifying price orders, but the lattice in (5) need not be the same across those orders. For instance, an order-independent lattice in (5) follows if a fixed reference splitting \(E_*\) satisfies \(a_{0,e}-E_*b_e\in mV\) for every stable original occurrence: any greedy reference section then differs from \(E_*\) by a map into \(mV\). The quotient identifications themselves never depend on the price order.

Without (4), a large family of small boundary maps may impose many independent congruences via (2), even though each boundary separately has rank one. Without the birth condition the common rational quotient can also drop. Neither issue is settled by independently matching primitive quotient flags.

## 4. Native moving-root example with exact raw and real checks

Use a primitive original word-coordinate chart supplied by [AP20d, §1](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), including one visible boundary axis \(v\). Take actual original edge labels \(0\to1\to\cdots\to r\) on the quotient and the closing label \(r\to0\), \(r\ge2\). On the first physical selector box use the root-\(0\) heads \(e_1,\ldots,e_r\), with \(e_0=0\); on the second use the root-\(1\) heads \(f_0,f_2,\ldots,f_r\), with \(f_1=0\). These specify the fixed coefficient heads in the two actual physical offer components. For instance the first heads are \(e_1\) versus \(-f_0\), and the second \(e_2-e_1\) versus \(f_2\). The actual integral label identification is the non-permutation map
\[
                  f_0\longmapsto-e_1,\qquad
                  f_j\longmapsto e_j-e_1\quad(j\ge2).
\]
It sends each of the actual named heads (including the closing one) to its reference head, has unit determinant, and has norm and inverse \(O(r)\) in the counting coordinates. After the actual axis ordering this is a rank-one change of the coordinate isometry. It is not orthogonal, but its uniform wedge distortion is only \(O(\log r)\) by §1. The extension fixes the marked boundary \(v\).

On the first box let all stable tails be zero. On the second give the last path edge tail \(+v\), the closing edge tail \(-v\), and other edges tail zero. These are one fixed choice of actual marked column maps on the original physical selector boxes. After the indicated quotient transport their difference is (4) with \(\chi=e_r^*\), \(t=k=1\). On both boxes declare original extra boundary offer \(qv\) on each of the last and closing labels, and one original label \(g\) with the unit offer \(v\). Here \(q\ge2\) is fixed. The support birth condition holds: a nonzero \(\chi\)-head is one of the two co-named \(qv\) guards. Their boundary graph is an anchor, so \(m=q\), not \(2q\). These maps can be evaluated literally in the AP20d primitive residual chart; they are not claimed to be pre-existing root changes of every sixteen-letter frame.

Use one original right sign selector in two narrow positive-rank magnitude boxes as in [AP26G](original-word-prices-on-a-native-meet.md), with conditional magnitude mean \(1\), transported by literal sign flip. With independent small centered original affine sums \(X,Y\), the two true tests are \(X+\gamma S-1\ge-1/4,\ Y\ge-1/4\). They retain exactly the matching physical box in this common primitive chart. On the favored box the actual path and \(g\)-column are a unit full basis on both sides. They give the same full supported original profile (each path name once, \(g\) once, optional closing zero) and the same original centers \((0,0)\), before either threshold and for the same positive supporting direction. All raw full windows and their literal full meet are primitive.

In the actual cheap prefix consisting of the path labels, before \(g\) and the closing label, the first window has \(y\in q\mathbb Z\) and the second \(y-x_r\in q\mathbb Z\), where \(x\) is the transported quotient and \(y\) the visible boundary coordinate. Therefore
\[
            I(S)=\{(x,y):x_r,y\in q\mathbb Z\}
\]
in the same ambient chart, the exact two factors of (3). Its ordinary depth-\(h\) raw loss is \(2\min(h,v_p(q))\), while each individual prefix loses \(\min(h,v_p(q))\). In this example fresh equals raw: in the ordinary reduced module the same equalities of the two coordinate ideal conditions hold. The index \(q^2\) is the surcharge for preserving **all** the common rational directions of that prefix, not claimed to be the minimum for every alternative nominal profile.

For the exact real check, take the common basis consisting of the earlier path pivots, \(q b_r\), and \(qv\). The two corrected lifts are \(q\) times the last edge in both source windows with minus one \(qv\) guard on the second, and once the \(qv\) guard in both windows. Their actual unweighted two-column source Gram is
\[
                    \begin{pmatrix}2q^2+1&-1\\-1&2\end{pmatrix},
                          \qquad\det=4q^2+1 .
\]
Each earlier pivot has squared lift norm \(2\) in its own original name. Both corrected lifts use only the last edge's original name, including its **co-named actual guard**, so the indicated price contribution is exact in that prefix. No arbitrary target shear that erased the visible boundary tail was used; such a shear would erase the \(x_r\)-condition and change the literal image being compared. This provides a concrete fixed-metric original witness for the general repair, with a genuinely changing quotient chart and an observable nontrivial boundary restriction.

Independent exact replay checked 135 moving physical root charts (ranks \(2\) through \(16\), all nonzero roots), 2,855 actual path, closing, and chord label transports, and 10,240 residue-pair equalities across 24 ordinary prime/depth/scale cases in the native cap formula. The source Gram determinant \(4q^2+1\) was verified exactly. These checks are independent of the signed circuit proof and do not assert alignment for arbitrary nonsupplied incompatible native quotient frames.

