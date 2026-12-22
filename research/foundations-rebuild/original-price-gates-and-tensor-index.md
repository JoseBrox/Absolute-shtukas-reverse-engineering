# Original-price tests for a literal meet and a sharp tensor index

**AP-007.26g.2a.** There are three different requirements: a best real joint lift, an exact integral lift with a fixed supporting price profile but a section allowed to depend on price order, and one fixed exact integral section for all prices. Their criteria are different. On a fixed native coefficient array the first criterion holds at the entire nominal original tensor profile, every actual window and their literal meet are primitive at every prime and depth, but paying that same profile on a full-rank raw lattice requires exactly the index \(q^{N3^{N-1}}\). This does not arise by changing score centers, taking fresh reductions, altering the original weights, or ignoring a metric discrepancy. Compare the [constructive literal native overlap](original-word-prices-on-a-native-meet.md), where the actual integral price certificate does exist without this defect.

## 1. Original window data and the meaning of a priced joint lift

Work on one actual primitive coefficient chart of the original retained windows, with one fixed real output metric. If the chart is in a primitive scalar patch, all lattice assertions below are per scalar rank, on the same integral maps. Window \(i\) has its actual admitted marked source lattice \(E_i\), with one coordinate for each original offer occurrence and an original name \(\ell\) on each coordinate; copies of a name have the same price. Write \(A_i:E_i\to M\) for the true integer map, \(I_i=\operatorname{im}A_i\), \(I=\bigcap_i I_i\) for the literal raw meet, \(W=I\otimes\mathbb R\), and \(r=\operatorname{rk}I\). The source of exact joint lifts is the integer equality graph
\[
 K=\{(x_i)\in\textstyle\bigoplus_i E_i:A_i x_i=A_jx_j\text{ for all }i,j\}
       \longrightarrow I .
\]
This is primitive in the direct sum and the displayed map is onto. In particular it uses actual lifts, not an intersection of fresh modular images. For an original name subset \(S\), write \(I(S)\) for \(\bigcap_i A_i(E_{i,S})\), where \(E_{i,S}\) keeps just the original occurrences with names in \(S\). It is exactly the image of the equality graph restricted to those coordinates. Put
\[
 r(S)=\operatorname{rk} I(S),\qquad
 p(S)=\max\{\operatorname{rk}P:P\subseteq I(S),\ P\text{ primitive in }I\}.
\]
Thus \(p(S)\) is the number of unit Smith factors of \(I(S)\subset I\), or the minimum over primes of the dimension of its actual reduction image in \(I/pI\). These numbers refer to the raw meet and its particular original named witnesses. They need not be the same as either individual window's corresponding ranks.

Fix arbitrary positive original prices \(z_\ell\) on the names. The squared norm of a tuple of original source lifts is the sum of its squared coefficient lengths with weights \(z_\ell^{-1}\), including all window copies. This is the least joint-lift norm obtained from the usual original column covariances. Keeping a different fixed positive coefficient metric equivalent to this diagonal weighting only changes fixed norm-comparison constants. A price profile \(\rho\) pays a joint section if its squared lift covolume is at most \(C\prod_\ell z_\ell^{-\rho_\ell}\) uniformly in all prices. For an integral section use a basis of \(I\) and its true integral lifts; changing that basis by an integral unit determinant does not change covolume. For the best real section use the minimum norm lift of each vector of \(W\). Measuring relative to the fixed (unweighted) output covolume rather than to an orthonormal output basis only changes the constant. In particular this is a stronger question than comparing the unweighted covolume of \(I\) to each window's independent Gram estimate. Those window estimates do not pay an actual simultaneous lift.

## 2. First gate: the best real joint lift

Set \(H_i=I_i\otimes\mathbb R\). The actual window covariance \(G_i(z)\) is the sum of \(z_\ell a a^*\) over its admitted original columns \(a\), compressed to \(H_i\). It is positive definite on \(H_i\). Let \(G=\bigoplus_i G_i\), and let \(C:W\to\bigoplus_i H_i\) be the actual diagonal inclusion. Weighted least squares gives the common lift precision \(C^*G^{-1}C\), since the least individual lift energies add. If there are \(m\) windows, \(C^*C=m I_W\) in the same induced metric. Let \(V\) have orthonormal columns spanning the orthogonal complement of \(C(W)\). Schur complementation (equivalently the complementary principal-minor identity) gives
\[
 \det(C^*G^{-1}C)^{-1}
       =m^{-r}\frac{P(z)}{Q(z)},\qquad
 P=\prod_i\det G_i(z),\quad Q=\det(V^*G V).                         \tag{1}
\]
Both \(P\) and \(Q\) are nonzero polynomials with nonnegative coefficients obtained by ordinary Cauchy–Binet on the actual original window occurrence list: for \(P\) take the direct sum, and for \(Q\) project its columns modulo the diagonal common image. The quotient is fixed before choosing prices. This step does not assign a new price to a dual vector or a prime-dependent witness.

For nonnegative-coefficient polynomials a uniform lower bound on \(P(z)/(z^\rho Q(z))\) exists precisely when
\[
              \rho+\operatorname{Newt}(Q)\ \subseteq\ \operatorname{Newt}(P).
\]
Necessity follows on a separating ray in \(\log z\); sufficiency follows by taking the largest monomial, for example with constant \(\min_{P\text{ coefficient}>0}c_P/Q(1)\). These Newton polytopes are the projections, to original-name counts, of the vector-matroid basis polytopes of the two indicated actual lists. Their original-name subset rank functions are
\[
 R_P(S)=\sum_i\operatorname{rk} A_i(E_{i,S}),\quad
 R_Q(S)=R_P(S)-r(S).
\]
Indeed the direct sum of the label-\(S\) spans meets the diagonal common image precisely in the diagonal of their common rational span. The projected basis polytope is characterized by its total rank and the upper bounds on all original name subsets: for any price ray sort the original name weights, and greedily extend through those actual coordinate prefixes. This realizes the subset rank on every prefix and hence gives the whole support function. Consequently **the exact real gate** is
\[
            \rho(\mathrm{all})=r,\qquad \rho(S)\le r(S)\quad
                                    \text{for every original name subset }S.  \tag{2}
\]
This is a fixed profile test. Merely knowing the two total-score means or the separate window price budgets does not give (2).

## 3. Second gate: exact integral sections chosen by price order

Allow a different true exact lift section with the same profile when the order of the original prices changes. A uniform squared covolume budget exists if and only if
\[
             \rho(\mathrm{all})=r,\qquad \rho(S)\le p(S)\quad
                                   \text{for every original name subset }S.    \tag{3}
\]

For necessity, the image of any exact integral splitting in the original direct sum of all source coordinates is primitive. One can see this without choosing a complement: an integral point of its rational section space lies in the true equality graph, evaluates to a vector in \(I\), and equals the specified integral lift of that vector. Its intersection with the coordinate subspace of \(S\) is therefore primitive and evaluates isomorphically to a primitive subgroup of \(I\) lying in \(I(S)\). Let its rank be \(k_S\le p(S)\). Among the original rows of a lift matrix choose a maximal independent set of expensive (\(S^c\)) coordinate rows and extend with \(k_S\) cheap ones; there is a nonzero integral maximal minor with exactly \(k_S\) cheap coordinates. On \(z|_S=t,\ z|_{S^c}=1,\ t\ge1\), this contributes at least \(t^{-k_S}\ge t^{-p(S)}\) to the squared wedge. The lower bound is uniform even if the section varies with \(t\). Comparison with \(C t^{-\rho(S)}\) proves the subset inequality. Scaling all prices in both directions forces total \(r\).

For sufficiency, order the prices \(z_{\ell_1}\ge\cdots\ge z_{\ell_d}\), and put \(S_j=\{\ell_1,\ldots,\ell_j\}\). The nested actual subgroups \(J_j=I(S_j)\) admit nested primitive subgroups \(P_j\subseteq J_j\) of ranks \(p(S_j)\). Start with a maximal primitive subgroup, and on extending, choose a complement to the preceding \(P_{j-1}\) in \(I\). Since \(P_{j-1}\subset J_j\), this splits \(J_j\) into the preceding subgroup and its part in the complement. Smith reduction extends to the new maximal primitive rank. At the final stage \(P_d=I\). Choose an integral basis adapted to this chain. For each basis vector added at stage \(j\), choose true integral lifts in every window using only its names in \(S_j\). Its squared weighted length is at most a fixed constant times \(1/z_{\ell_j}\). Hadamard and prefix summation give
\[
 \operatorname{covol}_z(\mathrm{lift}\ I)^2
 \le C\prod_j z_{\ell_j}^{-(p(S_j)-p(S_{j-1}))}
 \le C z^{-\rho};
\]
the last inequality is the prefix dominance in (3) and equality of totals. The finite list of orders and actual chosen sections gives one uniform constant, without requiring each label's prices at different windows to be optimized separately. The output lattice is exactly \(I\), not a full-rank nonprimitive substitute.

## 4. Third gate: one fixed exact integral section for all prices

For a fixed actual integral section, the squared wedge in the used original coordinates is a sum of nonzero squared Plücker entries times \(z^{-\nu}\), where \(\nu\) is the original-name multidegree of those occurrences. A uniform bound by \(Cz^{-\rho}\) for all positive prices forces **every** occurring \(\nu\) to equal \(\rho\), by signed log-price rays; it also suffices. A Plücker line of one multidegree is invariant under separate scalings of the original name coordinate blocks. This makes its section space invariant under the block projections. Primitivity of the integral section, as above, makes the same projections preserve the actual integral lattice of lifts. Evaluating it in the true meet gives exactly the criterion
\[
             I=\bigoplus_\ell I_\ell,\qquad
             I_\ell\subseteq I(\{\ell\}),\quad
             \operatorname{rk}I_\ell=\rho_\ell.                   \tag{4}
\]
Conversely such a decomposition permits a literal namewise integral lift of every basis vector, with exactly the promised one degree.

The three gates compare fixed profiles in a single coefficient chart, before any averaging across distinct scalar pieces. These distinctions are already visible in small native selector charts. For the distinction between (3) and (4), let the two windows both be the primitive \(\mathbb Z^2\). In the first put original \(a=(e_1,e_2)\), \(b=(e_1,e_1)\), and in the second put \(a=(e_1,e_1)\), \(b=(e_1,e_2)\), with the two coordinate copies of each name declared before the cut. Each window has an actual unit basis at the exact same profile \((1,1)\). Both singleton cheap images of the meet are \(\mathbb Ze_1\), so (3) holds for \((1,1)\) but (4) cannot fill the \(e_2\) direction. The exact native selector in the next section also realizes these two displayed arrays. This is not a rank mismatch between the window profiles. It is the difference between one fixed supporting **profile** and one fixed actual source **section**.

## 5. Fixed native tensor chart and full original supporting profile

Fix any integer \(q\ge2\). In one rank-three original coefficient chart use the actual primitive local raw target \(M_0=\mathbb Z^3\), with \(d=e_1+e_2\). On two prescribed original physical selector cells \(+\) and \(-\), put these original offers:
\[
 \begin{array}{c|cc}
     & +&-\\\hline
   a&(e_1,q e_3)&(e_2,q e_3)\\
   b&(d,e_3)&(d,e_3).
 \end{array}                                                       \tag{5}
\]
Both entries in a pair are actual physical copies of one declared original name, not interchangeable price labels. These maps are fixed on the original primitive scalar components. Realize the two selector cells and the two physical offer copies using independent pairs of original complementary primitive cuts, transported by the original integral [AP-007.20d chart](rational-projective-heights-inside-one-row.md) and its disjoint products. For a genuine affine realization use the actual centered sign reading \(S_j\). Restrict its magnitude to a narrow interval within \(1/(100N)\) of 1, using the corresponding two reflected primitive cells. The endpoints of the positive interval may be chosen so that the conditional mean is exactly 1: the continuous positive local density makes the mean continuous in the endpoints and allows it on either side of 1. This is a thin positive-rank patch, not a Gaussian atom. Take also a common small nonconstant centered affine right reading \(X\) and left reading \(Y\) on disjoint original supports in a symmetric primitive patch \(|X|,|Y|<1/10\). The actual reads for selector pattern \(\gamma\in\{\pm1\}^N\) are
\[
     R_\gamma=X+\sum_{j=1}^N(\gamma_jS_j-1),\qquad T=Y.             \tag{6}
\]
They are literal original marks and affine sums on these primitive cells, with fixed thresholds \((-1,-1)\). Precisely the matching physical pattern passes: the total magnitude error is less than \(1/100\), and every mismatched sign lowers the nominal score by two. The result is a fixed local marked coefficient array tensored on disjoint sites; the number of score selectors grows, not the alphabet of local coefficient matrices.

The winner of (6) already spans the full unrestricted retained output with its unimodular original basis: choose \(e_\gamma\) for \(a\), and both \(d,e_3\) for \(b\). On every common scalar cell it gives the full highest combined score flag in supporting direction \((1,1)\); other patterns are strictly lower, independent of prime. This is an actual full-array supported profile, not one computed only after clipping. In the tensor chart it has one occurrence per scalar rank for each actual tensor basis vector, with original word counts
\[
                   \rho_w=2^{\# b(w)},\qquad \sum_w\rho_w=3^N.    \tag{7}
\]
The two actual endpoint means of this same supported basis are \((0,0)\) by the mean-one magnitude choice and the centered common patch for \(X,Y\). The true cut preserves that whole unit basis, thresholds unchanged. Thus every raw window and their literal meet are exactly \(M=M_0^{\otimes N}\), with every ordinary cap and fresh overlap prime defect zero. All computations below are still on original label subsets and actual lifts, even though the unrestricted raw lattice is so simple.

## 6. Sharp lower index, already on one actual price ray

Let \(S_j\) consist of all original tuple labels with at least \(j\) letters \(a\), for \(1\le j\le N\). Let \(W_{\ge j}\) be the coordinate lattice spanned by output words with at least \(j\) copies of the coordinate \(e_3\). Then the exact **literal** cheap subgroup is
\[
                           I(S_j)=q^j W_{\ge j}.                   \tag{8}
\]
For a given window pattern the selected \(a\)-lattice at each site is \(\langle e_{\gamma},q e_3\rangle\) (use \(e_1\) at \(+\), \(e_2\) at \(-\)). With at least \(j\) letters \(a\), the actual raw image is the sum of products with these \(a\)-lattices prescribed at \(j\) sites and unrestricted \(M_0\) at the others, because \(a+b\) generates \(M_0\) integrally. This is a diagonal coordinate calculation in the **actual** standard tensor output. If an output word has \(h\) letters \(e_3\), and \(g\) matches the designated \(e_{\gamma}\) at its other positions, its coordinate ideal is zero if \(g+h<j\), and otherwise \(q^{\max(j-g,0)}\mathbb Z\): use the \(g\) unit matches first. Among all original window patterns one can choose \(g=0\) at every non-\(e_3\) position. Intersect the coordinate ideals to obtain (8), not just an equality of their rational spans.

By (7), \(\rho(S_j)=\operatorname{rk}W_{\ge j}=\sum_{a=j}^N\binom Na2^{N-a}\). Let \(L'\subseteq M\) be any full-rank raw lattice with exact integral joint lifts paying this nominal profile; in (3) use \(L'\cap I(S_j)\) for its raw cheap subgroup. Its cheap primitive rank must be the full \(\rho(S_j)\). A primitive subgroup of that rank lies in \(q^j M\), by (8). Extend it to an integral basis of \(L'\); modulo \(p^{jv_p(q)}\), for \(p\mid q\), all those basis vectors vanish. Thus at least \(\rho(S_j)\) inclusion Smith exponents of \(L'\subset M\) are at least \(jv_p(q)\). Summing levels gives
\[
                  q^{\,\sum_{j=1}^N\rho(S_j)}
                   = q^{\,N3^{N-1}}\ \mid\ [M:L'] .                \tag{9}
\]
In particular no exact original-name profile of total \(3^N\) pays the original \(M\), even if that profile is allowed to change from the nominal one: for the two name groups \(S_1\) and its complement \(b^N\), the former has primitive rank zero by (8), and the latter has primitive rank \(2^N\).

The nominal-index obstruction occurs already at the original factored price ray \(z_w=t^{\#a(w)}\). For any exact lifted basis, let \(k_j\) be the dimension of its lift space using only coordinates \(S_j\). Greedily choose independent actual coordinate rows in increasing order of \(\#a\). The resulting nonzero integral minor has exponent exactly \(\sum_j k_j\); at each prefix of the low exponents it uses their full row rank, so across the boundary \(S_j\) exactly \(k_j\) rows remain to choose. Each \(k_j\le\rho(S_j)\) by (8). Hence a uniform squared-volume constant on this ray forces all equalities for large \(t\), and then the argument for (9) applies to that very lattice. This also handles a price-dependent output lattice if it must satisfy the same uniform constant. If comparing normalized by that lattice's covolume, a proposed strictly smaller index cap means this extra factor is bounded and cannot remove the ray obstruction.

## 7. Sharp upper witness for all original tuple prices

Use the single fixed lattice
\[
                     L'_0=\langle e_1,e_2,q e_3\rangle,\qquad
                     L'_N=(L'_0)^{\otimes N}.                      \tag{10}
\]
Its exact index equals the lower bound (9). In each actual window keep the two \(a\) offers exactly as given, and for \(b\) use \(d,q e_3\) (the second is the integer multiple of the actual original \(b\)-offer \(e_3\), on its same named source). These restricted lattices are coordinate sublattices of the actual integral basis \((e_\gamma,d,q e_3)\) of \(L'_0\). For any original tuple label subset \(\Theta\), the sum of its restricted word products in every window is therefore primitive in \(L'_N\), by the tensor of these bases. The literal intersection of these restricted spans is primitive in \(L'_N\), is contained in the true \(I(\Theta)\cap L'_N\), and has unchanged generic common rank. It remains to check that this rank dominates the exact **whole-word** profile in (7), not merely its one-coordinate marginals.

Represent an original word by its set of \(a\)-positions. Split the coefficient tensor by the positions where its coordinate is \(e_3\), and call the remaining positions \(K\). In those remaining coordinates put \(u=e_1-e_2\), \(d=e_1+e_2\). On a fixed \(K\), in the all-plus window the label subset spans the basis words in \((e_1,d)\) indexed by \(\Theta|_K\). All other patterns apply the independent swaps \(e_1\leftrightarrow e_2\). The intersection of their translates is invariant under these swaps, and their simultaneous one-dimensional character lines are the words in \((u,d)\). The line using \(u\) at \(A\subseteq K\) expands in the original reference basis with every \(a\)-support \(B\subseteq A\) present (since \(u=2e_1-d\)). It therefore survives exactly when \(2^A\subseteq\Theta|_K\). This gives the exact generic rank
\[
 R(\Theta)=\sum_{K\subseteq[N]}
             \#\{A\subseteq K:2^A\subseteq\Theta|_K\}.
\]
To prove \(R(\Theta)\ge \rho(\Theta)=\sum_{B\in\Theta}2^{N-|B|}\), split on the first position into \(\Theta_0,\Theta_1\), without and with \(a\). Terms with first position absent from \(K\) give \(R(\Theta_0\cup\Theta_1)\). For \(K\) including the position, the character with no \(u\) there contributes \(R(\Theta_0)\), while those using \(u\) there must have the whole down-cube in both projected slices; they contribute at least \(R(\Theta_0\cap\Theta_1)\). By induction their sum is at least \(2\rho(\Theta_0)+\rho(\Theta_1)=\rho(\Theta)\). The empty-site case is immediate. This argument uses all actual original label subsets and their one common tensor chart, not a reconstruction from marginal frequencies.

Thus the nominal profile passes the rational gate (2) for **every** original tuple price on the original raw meet. Moreover the primitive restricted intersections in (10) supply enough primitive rank for every \(\Theta\) to pass (3) on \(L'_N\). The actual price-order integral lift construction of §3 now pays that one fixed lattice for every arbitrary positive tuple price, not just for factored prices or the grouped lower-bound ray. This proves sharpness of the arithmetic cost. If a quantitative fixed-metric upper constant is useful, the common eigenword lattice \(E'=\langle u,d,q e_3\rangle^{\otimes N}\) satisfies \(E'\subset L'_N\subset 2^{-N}E'\). All rational nested cheap spans just proved are coordinate subspaces in this fixed eigenword coordinate basis (use its ordinary Euclidean coefficient norm only to bound the lifts). Reorder its axes by the price-prefix flag and choose its adapted triangular Hermite basis for \(L'_N\); since the lattice contains each eigen coordinate unit, pivots and reduced entries are at most one in absolute value in those coordinates. Thus column lengths are at most \(\sqrt{3^N}\) there. The change to \((e_\gamma,d,q e_3)^{\otimes N}\) has operator bound exponential in \(N\) with a fixed base; each tensor coefficient may be placed on an actual allowed original occurrence, with at most a further \(q^N\) in the original \(b\) words. Taking all \(2^N\) synchronized window copies adds at most \(2^{N/2}\) in the Euclidean norm. This gives an \(\exp(O(N3^N))\) uniform real lift constant at fixed \(q\), still with exact same original names and exact lattice (10). The theorem of sharp index is independent of the size of that constant.

This example separates the actual price obstruction from raw reduction loss: the latter is zero for the original full lattice, while the former forces exactly \(N3^{N-1}\log q\) of index for the prescribed common integral price profile. The constructive and hostile parts use only their actual original labels, raw maps, and genuine fixed score windows. No outside residual prime, saturation of a named witness, retuned centre, or mismatched real reference is needed.

The independent finite calculation in computations/native-weighted-price reproduces the actual coordinate-ideal and common-rank comparisons through three sites.
