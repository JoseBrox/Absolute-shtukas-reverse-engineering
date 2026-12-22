# Scalar averaging at an exact pointwise index cap

**AP-007.26i.2b.** **AP-007.26i, original primitive priced support.** This note distinguishes a price budget with a genuinely averaged original profile from a family of pointwise budgets, and from one price-independent exact source section. In the fixed native tensor control of [AP-007.26g](original-price-gates-and-tensor-index.md) and [AP-007.26h](sharp-arbitrary-word-price-spread.md), actual primitive subcell splitting makes the sharp arbitrary-word spread slope fractional. This is true even when every scalar subcell must pay the **same hard index ceiling**. The resulting raw depth caps and fixed-metric covolumes are computed on the same integral witnesses. At unrestricted nominal prices, the entire primitive index obstruction remains. Compare the [common primitive boundary certificate](primitive-priced-prefixes-through-a-common-boundary.md) for a quantitative way of supplying the required actual lifts in other charts.

## 1. Which averaged profile is actually being certified?

Fix simultaneously verified primitive scalar subcells with rank weights \(\mu_\xi\), summing to one in the chosen normalization. Each original price is shared by the same named source occurrences in all windows and all those subcells. There is one transported source and output metric, with the original weighted source coordinates as in [AP-007.26g](original-price-gates-and-tensor-index.md). The scalar split is transported by the actual primitive maps (for products use [AP5c](primitive-products-at-every-depth.md)); the law on a common signed frame can be disintegrated by [AP11e](scalar-disintegration-from-residue-ranks.md). No averaging of unrelated physical samples or of new modular solutions is allowed.

At cell \(\xi\), let \(I_\xi\) be the designated **exact raw output lattice** inside the literal meet of the original windows. For an original name set \(S\), write \(I_\xi(S)\) for the literal cheap image from that original name set in all those windows, intersected with \(I_\xi\). Let \(r_\xi=\operatorname{rk}I_\xi\), \(r_\xi(S)=\operatorname{rk}I_\xi(S)\), and let \(p_\xi(S)\) be the maximum rank of a primitive subgroup of \(I_\xi\) contained in \(I_\xi(S)\). All these are actual raw coefficient subgroups, before reduction. In particular \(p_\xi(S)\) is a unit Smith count, not the rank of a rational intersection alone.

Suppose height constants of the actual order-adapted integral sections are integrable (for finitely many fixed cells this is automatic; it must be proved when taking quantitative growing-chart limits). Then a common **averaged** profile \(\rho\) pays exact raw lifts at every arbitrary original price if and only if
\[
           \rho(\mathrm{all})=\mathbb E r_\xi,\qquad
           \rho(S)\le \mathbb E p_\xi(S)\quad\text{for every }S.              \tag{1}
\]
The cost being averaged is the log squared lift covolume, not a determinant of an averaged covariance. Order the actual log prices \(u_\ell=\log z_\ell\) once, independent of the scalar sample; let \(S_j\) be its upper price prefixes. The primitive rank gate of AP-007.26g, or the finite-region version of AP-007.26h, gives at each cell the lower and upper price slope from the actual prefix chain. Integrate their estimates:
\[
     \Delta_{\rm av}(u)=
       \sum_j\bigl(\rho(S_j)-\mathbb E p_\xi(S_j)\bigr)
                                     (u_{\ell_j}-u_{\ell_{j+1}}).             \tag{2}
\]
The best averaged normalized log squared lift volume lies between this and this plus the integrated height constant. Upper: adapt true integral primitive bases to each cell's actual prefix intersections, using the same ordered names and the same original prices. Lower: apply the actual integer wedge minor at that order in each cell. The common-price ray on \(S\) proves necessity of (1). For log-price spread at most \(\Lambda\) the exact worst slope is
\(\Lambda\max_S(\rho(S)-\mathbb E p_\xi(S))_+\).
No interchange of a minimum and a mean is asserted without the actual cellwise lift constructions. This is in particular not a quantitative theorem from a bare rank equality with no height information.

There is a different criterion if the actual lift section on each scalar cell is required to be **price-independent**. For its finite set of nonzero original Plücker label degrees, take the minimum and maximum of their pairing with a price ray. The normalized costs on the two opposite rays add, in the limit, the expectation of the nonnegative widths of those degrees. If both are bounded, every such width is zero on almost every cell. Testing the finitely many coordinate directions shows that each cell's actual wedge has only one name multidegree. Thus its integral equality graph must be split by the original names (the torus invariance and primitive projection argument of [AP-007.26g, §4](original-price-gates-and-tensor-index.md)). Conversely a scalar allocation of such exact labelwise sections pays the average of their actual degree vectors. Averaging cannot make a cell with positive degree width into a fixed all-price section. Distinguish:
* an average bound from actual integral sections chosen by the common price order;
* an average of pointwise all-price profiles (even allowing local order-adaptation);
* an average of exact multidegrees of fixed labelwise sections.
The last two more restrictive statements do not follow from (1).

A useful obstruction is **generic saturation** of the nominal price profile on a subset. Since \(p_\xi(S)\le r_\xi(S)\), equation (1) requires
\[
             \mathbb E\bigl(r_\xi(S)-p_\xi(S)\bigr)
                     \le \mathbb E r_\xi(S)-\rho(S).
\]
If the right side is zero, every cell of positive rank must realize the full primitive rank there (up to null subcells). A good cell's arithmetic cannot cancel a saturated primitive defect elsewhere.

## 2. Two genuine original-cell tests of the averaged criterion

Use two actual right sign-selector boxes with the same positive magnitude mean \(1\), their literal sign reflection, and narrow small centered original affine right and left readings \(X,Y\) on disjoint supports. The scores are \(X+\gamma S-1,Y\), thresholds \((-1,-1)\), with magnitude aperture small enough that exactly the matching physical box enters. This is the same true continuous setup as AP-007.26g, not an indicator of a Gaussian atom. A second independent original primitive half-mark splits the shared scalar patch into the two equal-rank cells used below. Declare the coefficient maps once on all of those physical components; no map or label is chosen after clipping. Actual scalar matrices are supplied in the [AP-007.20d primitive chart](rational-projective-heights-inside-one-row.md) with its disjoint products. The winning selector already spans the full rational output in each test, so the stipulated name counts and the two centered score means come from the original full supported flag. Window and literal raw output lattices below are primitive; the separate cheap subgroups may not be.

**A genuinely averaged budget despite one impossible pointwise cell.** On a rank-one good cell \(G\) both windows give \(a=b=e\), the primitive unit. On the other cell \(B\) take the two true window pairs \((a,b)=(e,q e),(q e,e)\), with fixed \(q\ge2\). The raw literal meet in either cell is the full \(\mathbb Z e\). On \(G\) each singleton is primitively available; on \(B\) their literal cheap subgroups are \(q\mathbb Ze\), so they both have primitive rank zero. Each original window can realize the same geometric and actual unit averaged count \((1/2,1/2)\): use its unit label on \(B\) and its opposite on \(G\). For the exact joint price witness, if \(z_a\ge z_b\), use the same cheap \(a\) in both windows on \(G\), and the actual two unit lifts on \(B\); reverse the good-cell choice when prices reverse. With the prescribed summed counting energy the log squared source cost is at most \(\log 2-\frac12\log z_a-\frac12\log z_b\) on average. No output index is paid. There is no pointwise profile at all on \(B\), nor any price-independent fixed exact section there with one degree, since neither singleton contains the primitive unit. On \(B\) the actual joint witness uses different labels in its two windows; the uniform budget is an averaged price profile, not a claim that one original price monomial was present there.

**Strictly more than averaging feasible local profiles, even when both sets are nonempty.** Use rank two with axes \(e_1,e_2\) and original names \(a,b,c\). On scalar cell 1, all three names offer \(e_1\) in both windows; only \(b\) adds \(e_2\) in window \(+\), and only \(c\) adds \(e_2\) in window \(-\). Thus
\[
          p_1(S)=\mathbf1_{S\ne\varnothing}
                        +\mathbf1_{\{b,c\}\subseteq S}.
\]
On scalar cell 2, both \(b,c\) each offer both axes in both windows; \(a\) is \(e_1\) in \(+\) and \(e_2\) in \(-\). Thus \(p_2(\{a\})=0\) and \(p_2(S)=2\) if \(S\) hits \(b\) or \(c\). All these true coefficient offers may be installed on a fixed list of primitive physical copies by repeating an existing column where needed; repetitions do not change any stated raw subgroup or primitive rank. On cell 1 the two caps on \(ab,ac\), with total rank two, force the only price profile to be \((0,1,1)\). On cell 2 a local all-price profile also must have \(a=0\), and for instance \((0,1,1)\) works locally. Yet on the equal primitive halves
\[
                                 \rho=(1/2,3/4,3/4)
\]
passes every averaged subset inequality (1): the averaged caps on \(ab,ac\) are \(3/2\), that on \(bc\) is \(2\), and that on \(a\) is \(1/2\). This \(\rho\) cannot be an average of locally valid all-price profiles. It is an actual common full supporting and raw unit-basis count in **each individual window**: use \(b,c\) on cell 1, and \(a\) plus \(b\) or \(c\) on equal further primitive halves on cell 2. All selected cells, names, and means are the original ones. The valid joint budget follows by one common price-order completion and not by that individual unit-basis allocation. The example is stronger than an empty-local-polytope example: both local feasible sets are nonempty.

## 3. Sharp fractional spread minimax on the fixed native tensor chart

Use the fixed actual AP-007.26g/AP-007.26h tensor fixture with \(q\ge2\), \(D=3^N\), zero original window and literal-meet prime deficits, and the same true thin affine thresholds and nominal original word profile \(\rho_\omega=2^{\#b(\omega)}\) on **every** scalar cell. Recall the actual integral coordinate basis \(f_{J,A}\) of [AP-007.26h, §3](sharp-arbitrary-word-price-spread.md): \(J\) occupies \(e_3\) and \(A\subseteq J^c\) occupies \(e_1\), the rest \(d=e_1+e_2\). For an original word subset \(\Theta\), the actual cheap raw meet is diagonal in this one basis, with exponent
\[
 M_J(A;\Theta)=\max_{C\subseteq A}
         \min\{|B|:B\subseteq J,\ C\cup B\in\Theta\},                         \tag{3}
\]
where words are indexed by their \(a\)-supports, \(\min\varnothing=\infty\), and \(q^\infty\mathbb Z=0\). This is the original integral Boolean inversion formula, with no division even for composite \(q\). In particular all finite exponents are at most \(h_v=|J|\). Their number is the generic cheap rank \(r(\Theta)\ge\rho(\Theta)\), by the AP-007.26g rank induction. In the original nested level subsets \(S_j=\{\omega:\#a(\omega)\ge j\}\) one has \(I(S_j)=q^j W_{\ge j}\), where \(W_{\ge j}\) is the coordinate lattice of axes of height at least \(j\). Put
\[
         r_j=\rho(S_j)=\operatorname{rk}W_{\ge j}
                    =\sum_{h=j}^N\binom Nh2^{N-h},\qquad
         F(\delta)=\sum_{j=1}^N(r_j-\delta)_+ .
\]
Thus \(F(0)=N3^{N-1}\), \(F(r_1)=0\), and \(F\) is affine between consecutive integers. The log-price region is arbitrary original **word** prices of spread at most \(\Lambda\), normalized modulo common scale. Before prices, choose one actual scalar-split output sublattice on the original patch; after prices the integral lifts may adapt to their common ordering. With an **integer hard cap** \(q^K\) on each output lattice, or with an averaged logarithmic index cap \(K\log q\) for any real \(K\ge0\), the optimal worst averaged slope is
\[
                  \Lambda\delta_*,\qquad
          \delta_*=\min\{\delta\in\mathbb R_{\ge0}: F(\delta)\le K\}.           \tag{4}
\]
The two comparisons use different permitted index budgets but have the same formula (for a noninteger pointwise cap, use \(\lfloor K\rfloor\) in (4)). It is sharp up to the price-independent actual lift height bound \(ND\log(4q^2)\); no equality of finite real log volumes without this constant is asserted.

**Lower bound valid even for non-diagonal scalar choices.** For any actual \(L'_\xi\), its rank \(p_\xi(S_j)\) comes from an actual primitive subgroup contained in \(q^j M\). Extend that subgroup to a basis of \(L'_\xi\). Modulo \(p^{j v_p(q)}\), at least those basis columns vanish, so at least \(p_\xi(S_j)\) inclusion Smith factors have exponent \(\ge jv_p(q)\), for every \(p\mid q\). Summing levels and primes gives \(\sum_j p_\xi(S_j)\le\log_q[M:L'_\xi]\). For a hard cap the left side is an integer; use \(\lfloor K\rfloor\) if needed. Average. If a worst averaged subset deficit were at most \(\delta\), then \(\mathbb E p_\xi(S_j)\ge(r_j-\delta)_+\) for every \(j\), forcing \(F(\delta)\le K\). Actual original two-level price rays realize these inequalities by (2). Price choices have not been retuned by scalar sample.

**Hard-cap upper: the cyclic primitive allocation, no averaged-index loophole.** It suffices to discuss \(0<K<F(0)\); the cutoffs \(K=0\) and \(K\ge F(0)\) are immediate. For integer \(\delta_*\) the AP-007.26h fixed lattice suffices. Otherwise write \(d=\lfloor\delta_*\rfloor\), \(t=\#\{j:r_j>d\}=\max\{j:r_j>d\}\), \(L=F(d)-K\), so \(0<L<t\) is integer and \(\delta_*=d+L/t\). Start at the AP-007.26h diagonal lattice \(L_d\): leave unscaled the \(d\) highest-height axes, fully scale every other axis \(v=(J,A)\) by \(q^{|J|}\). Its index exponent is \(F(d)\). There is a surviving axis \(v_t=(J_t,A_0)\) of height \(t\), and all axes of strictly smaller height were untouched by that omission. Choose a nested chain of actual coordinate axes
\[
      J_1\subset J_2\subset\cdots\subset J_t,\quad |J_h|=h,\qquad
                     v_h=(J_h,A_0),
\]
ending at \(v_t\); \(A_0\) lies outside \(J_t\). On \(t\) equal-rank independent primitive scalar subcells, indexed cyclically, lower the exponent at exactly \(L\) consecutive heights of this chain by one. Every subcell uses exactly \(F(d)-L=K\) integer exponent units. These lattices are predeclared on the same original patch, e.g. by quantile intervals of an additional independent original scalar score with continuous positive density. The split is independent of every score window and every price. The global subobject is their direct sum over actual primitive subcells; its original raw sources and all depth restrictions are transported by the primitive split, not by a synthetic law.

For any original word subset \(\Theta\), the integers \(M_{J_h}(A_0;\Theta)\) in (3) are nonincreasing with \(h\) (the collection of \(B\)'s grows for the same subsets \(C\subseteq A_0\)). Lowering the exponent from \(h\) to \(h-1\) can remove a primitive cheap coordinate **only** when \(M_{J_h}(A_0;\Theta)=h\). This can occur at most once on the entire strict height chain. That coordinate, if it exists, is lowered on rank fraction \(L/t\); the baseline lattice \(L_d\) had already lost at most \(d\) ranks relative to the generic original cheap span, uniformly for all \(\Theta\). Consequently the worst averaged deficit is at most \(d+L/t\) for every actual subset, not merely the nested \(S_j\). With the previous lower bound this gives (4). The same explicit AP-007.26h integral lifts work on each diagonal lattice: at a cheap threshold, expand a flipped \(e_1=d-e_2\), use a true word \(C\cup B\) with \(|B|\le s_v\) provided by (3), and lift by \(q^{s_v-|B|}\). This also works for the one-step lowered axes. All source counts are original; the actual norm estimate is at most \((4q^2)^N e^{-\tau_v}\) per squared lift at its highest allowed price level \(\tau_v\), giving the stated \(ND\log(4q^2)\) bound independent of the number of splitter cells.

**Averaged-cap upper.** If the cap itself is only on the scalar mean of the log index, mix \(L_d\) and \(L_{d+1}\) in primitive proportions \(1-\alpha,\alpha\) for \(\alpha=\delta_*-d\). Since \(F\) is affine between consecutive integers, the averaged index is exactly \(F(\delta_*)\log q\) (below the cap if the cap exceeds full correction), and the averaged deficit is at most \(d+\alpha\) on every original word subset. This applies to every real \(K\) without the hard-cap rounding. Unlike the cyclic construction, this simpler mix need not keep each cell under the pointwise cap.

## 4. Exact ordinary depth and covolume of the same split witness

Let \(\tau=v_p(q)\). The raw paid output in each AP-007.26i subcell is diagonal in the original unimodular basis \(f_{J,A}\), so loss at depth \(h\) is exactly \(\sum_v\min(h,s_v\tau)\), not a rank or saturation estimate. In the hard-cap cyclic mix, each height \(j\in\{1,\ldots,t\}\) drops by one on rank fraction \(\alpha=L/t\). Therefore its exact **averaged** ordinary loss is
\[
 \begin{aligned}
 \mathbb E e_{p,h}(L'_\xi)
   &= e_{p,h}(L_d)-
        \alpha\sum_{j=1}^t\bigl(\min(h,j\tau)-\min(h,(j-1)\tau)\bigr)\\
   &= e_{p,h}(L_d)-\alpha\min(h,t\tau).
\end{aligned}\tag{5}
\]
This is also the averaged cap of the softer floor/ceiling mixture, which removes the next whole height-\(t\) axis on its \(\alpha\)-cell. At integer \(\delta_*\) simply use \(L_d\). For the hard cap each individual cell has the same exact unclipped index \(q^K\), hence logarithmic covolume \(h_H(M)+K\log q\) in the prescribed single output metric; for the averaged cap use the averaged exact index. Formula (5) holds at every ordinary prime and depth, including zero contribution at primes not dividing \(q\). The original raw literal meet is still \(M\), with no fresh defect; (5) is the voluntarily paid exact sublattice for the original price budget, not an alleged new loss of the original window operation.

At unrestricted prices, (1) for the \(S_j\) and the original full nominal profile forces \(p_\xi(S_j)=r_j\) on every positive-rank cell, since these inequalities are saturated rationally on every cell. The full AP-007.26g charge \(N3^{N-1}\log q\) is therefore still necessary pointwise almost everywhere and in the scalar mean. The improvement in (4) is precisely removal of rounding for a **controlled price region**, not concealment of any saturated index loss. If a price-independent source section is additionally demanded, the opposing first-letter rays of AP-007.26h still force averaged slope at least \(\Lambda\,3^{N-1}/2\) even after full correction: their two deficits add at least \(3^{N-1}\) on every scalar cell. Equal primitive halves choosing the floor/ceiling two exact sections remove only the last integer rounding there, not the positive obstruction.

As a check, the explicit hard-cap allocation was replayed at every integer budget and every original name subset for \(N\le3\) (37 budgets and 7,288 budget/subset comparisons). Each scalar subcell had exactly the stated index exponent and each worst averaged deficit was exactly \(d+L/t\). The analytic chain monotonicity and ordinary depth computation give the result for all \(N\) and all composite or prime \(q\ge2\).
