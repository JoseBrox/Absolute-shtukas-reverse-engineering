# Exact endpoint means obstruct mixed primitive sections in the two-band chart

**AP-007.25x.2.** On the original AP25V chart, the compatibility surcharge persists for a single-slot label-wise primitive section even if it is allowed to mix the two physical bands. The section need not preserve the primitive band projectors or have a triangular presentation. Exactness of its two original endpoint means is essential. The proof does not give a lower bound for arbitrary sections on many tensor slots with only their summed endpoint conditions.

## 1. Statement

Use the original chart of [the two shared tied bands](one-real-budget-for-two-shared-tied-bands.md). There are four right pairs with \(t_1<t_2<t_3=t_4=t\), plus columns
\[
 b_3=e_3+e_1,\quad b_4=e_4+e_2,\quad
 b_1=e_1+7b_3+2b_4,\quad b_2=e_2+2b_3+7b_4,
\]
and the minus axes. The two early left delays are \(d_i=t-t_i\). The two original tied bands on the physical supports are \(\mathcal B_1=H_{12}\boxtimes P'_L\) and \(\mathcal B_2=H_{2t}\boxtimes P'_L\), each of rank \(C\). In the two tied coefficient lanes their original labelled offers are
\[
 \mathcal B_1:\ q e_1,q e_2,h_1=(7,2)^t,\qquad
 \mathcal B_2:\ q e_1,q e_2,h_1=(7,2)^t,h_2=(2,7)^t.
\]
Use the original aggregate profile that gains rank \(C\) in each \(h_1,h_2\), loses \(C\) in each original low fourth label, and retains every other count. The two normalized means displace from nominal by \((-(d_1+d_2)C/8,(d_1+d_2)C/8)\).

An eligible section is specified by one primitive subobject \(U_i\) of each original labelled source, with these generic ranks and with a generically bijective map \(\bigoplus_i U_i\to M^8\) induced by the original coefficient array. It may use any internal mixtures of the source regions. Its endpoint means are the integrals of the actual induced right and left upper-cut ranks on these \(U_i\), summed by labels. Require both means to be the displayed supporting means. A score-inert original spectator may be included: the same arguments then use the original score cuts tensored with its full primitive factor of rank one. No band-neutrality or triangularity is assumed of \(U_i\).

The weighted sum of the uncapped prime indices of any such section is at least the sum of the AP25V fixed-prime **full raw window** rates weighted by \(\log p\), plus \(2C\log2\). The excess is sharp. The original band-neutral section selecting \(h_1\) and low 3 on \(\mathcal B_1\), and \(h_2\) and low 4 on \(\mathcal B_2\), attains it. The comparison with a common real budget at this profile is therefore unchanged from AP25V.

## 2. A height inequality for arbitrary labelled subobjects

In one original label let \(X,Y\) be the original component scores, and \(Z=X+Y\). These cuts have a common one-frame calculation in that source, even though no common scalar law across all the labels is presumed. If \(U\) is a subobject, write \(J_U(X)\) for the integral of the induced height flag \(U\cap\{X\ge x\}\). The signed rank integral uses the usual subtraction of \(r(U)\) on levels below zero. The Gaussian tails of the ambient source dominate these integrals and make them finite.

Partition the exact \(Z\)-axis into bounded intervals of width at most \(\delta\) covering \([-T,T]\), together with the two tails. For an interval \(I_k=[z_k,z_{k-1})\), let \(W_k\) be the generic projection of \(U\cap\{Z\ge z_k\}\) to the ambient \(Z\)-band \(I_k\). Use the same definition for the two end pieces of the filtration. The projection is the actual complementary band projection in the original frame. These ranks sum to \(r(U)\). For any threshold \(a\), filtering \(U\cap\{X\ge a\}\) by this same list gives successive subobjects that project into \(W_k\cap\{X\ge a\}\). Summing their ranks, then integrating at equal total rank, gives
\[
 J_U(X)\le \sum_k J_{W_k}(X),\qquad J_U(Y)\le \sum_k J_{W_k}(Y).
 \tag{1}
\]
On a bounded interval \(I_k\) of midpoint \(z_k^\ast\), the actual scalar scores satisfy \(|Y-(z_k^\ast-X)|\le\delta\). It follows by threshold inclusions that
\[
 J_{W_k}(X)+J_{W_k}(Y)\le
 z_k^\ast r(W_k)+\delta r(W_k)
 -\int_{\mathbb{R}}
    [r(W_k)-r(W_k\cap\{X\ge a\})-r(W_k\cap\{X<a\})]\,da .
 \tag{2}
\]
The integrand is nonnegative by modularity for the two complementary cuts, and the identity with \(J_{W_k}(X)+J_{W_k}(-X)\) follows from the signed rank integral. Null thresholds make the endpoint convention immaterial. The same calculation holds with \(X,Y\) interchanged.

The midpoint sum differs from the original \(Z\)-height integral on the bounded intervals by at most \(\delta r(U)\): the graded ranks are the increments of that very flag. The end errors in \(X,Y,Z\) are bounded by the corresponding ambient first moments on \(\{|Z|>T\}\), tending to zero. This uses the joint law just within this one label and the inclusions of the two tail projections into its actual ambient tail bands. Therefore \(J_U(Z)\ge J_U(X)+J_U(Y)\).

More precisely, if equality holds, then the sum of the bracket integrals in (2) over bounded grades is \(O(\delta)+o_T(1)\). For any fixed separator \(a_0\) in the original \(X\)-frame, the sum of those brackets at \(a_0\) is at most that integral divided by \(2\eta\), plus twice the rank of the ambient strip \(|X-a_0|<\eta\). Indeed modularity for nested cuts bounds the change of each bracket between \(a_0\) and a nearby \(a\) by twice its ambient \(Z\)-band's \(X\)-strip rank, and these ambient bands are disjoint. The Gaussian strip term is \(O(\eta)\). Sending first the interval and tail errors to zero and then choosing \(\eta\downarrow0\) makes that unsplit rank tend to zero. The same is true at any finitely many original \(Y\)-separators. Thus the graded \(W_k\) can be replaced, with total rank loss tending to zero, by the sums of their intersections with any fixed finite partition by such cuts. To check several cuts successively: after restricting a subobject by rank loss \(e\), its next split defect increases by at most \(e\), by the two intersection rank inequalities. The number of cuts is fixed. These replacements are generic subobjects; for arithmetic always use their primitive lifts, not separate finite intersections.

For the whole chosen section, the original output flag on the restricted sources is contained in the full geometric flag \(F(Z)\). Its rank integral is \(\sum_i J_{U_i}(Z_i)\) by generic injectivity. Its prescribed endpoint means, summed together, equal the full support mean, and hence
\[
 J(F)\ \ge\ \sum_i J_{U_i}(Z_i)\
 \ge\ \sum_i\bigl(J_{U_i}(X_i)+J_{U_i}(Y_i)\bigr)=J(F).
 \tag{3}
\]
All the individual height gaps vanish, and the chosen total flag equals \(F(Z)\) by containment and equality of rank integrals. These flags are rank-continuous at every finite level by the ambient non-atomic total score ranks. Equations (1)–(3) allow us to split the **graded** sources at the original right and left separators, with arbitrarily small rank loss. They do not assert that the original \(U_i\) split as ungraded subobjects.

## 3. Comparing the primitive grades at a fixed depth

Let \(S_k=\Lambda_p F(z_k)\), and let \(L_k\) be the direct sum of the primitive \(U_i\cap\{Z_i\ge z_k\}\). The exact image of \(L_k\) intersects \(S_{k-1}\) in the image of \(L_{k-1}\), by the selected section's generic injectivity and the primitive source constraint. This is a pre-reduction identity. Thus the uncapped index of the selected section bounds the sum of the clipped defects of its genuine graded maps at any fixed depth \(H\), even if the whole selected section has no previously specified conductor.

The actual projected source of a grade in label \(i\) is contained in the primitive lift of its \(W_{i,k}\) from §2. To see the map to the target grade, subtract the original upper-band source component of a lift; its image lies in the preceding primitive target. The remaining band lies in the same original source at the current threshold, so the actual coefficient map sends it into the current primitive target. Enlarging the input to the primitive \(W_{i,k}\) can only decrease the grade defect. After splitting by the finitely many original band cuts, removal of a rank \(e\) part changes its image length modulo \(p^H\) by at most \(He\); the comparison of primitive source quantities is at this fixed depth.

Here the grade projections can be made in actual integral coordinates. The right unit graph shear of AP25V separates the right sectors. For each receiving left group, clearing the outer left graph uses the fixed unit pair of columns 2 and 3. The other left bands already have unit nominal pairs, except the band with columns 1 and 4. In that band the first column \(e_1\) occurs strictly before the fourth column \(e_1+q_re_2\) on the same input, so the **primitive generic** target flag there is the direct sum of the first-lane cut and the second-lane fourth cut, also when \(q_r\) is nonunit. These are projections of the same original target and its primitive levels, not metric resets or approximated scalar models.

Split the source grades by their own finitely many right and left separators: the original positive domains, the two middle receiving physical bands where relevant, and the prospective low left fourth cut; also separate the fixed small bad strips of AP25V. On any active nominal source these sectors are cuts in its own score frame. For example, the outer left part of label 3 is cut in its original \(S_3\) flag, and label 2 is already in its own \(Q\) domain. The designated tying labels use \(S_1\) on both supports. There is no need to identify the three transported magnitude flags.

Outside the bad strips, take the total score mesh smaller than the positive **transport** margins recorded in AP25V. Its right basis expansions and the nonzero \(R_t\) graph residues then put every extra non-tied contribution into the preceding primitive target grade. In the remaining grade, a fixed nominal lane receives only its own original source, and each tie-cell lane receives just the offers stated in §1. The source of a tied offer, on the good common band, has exactly the same total score as the concurrent receiving low offer. In the generic right expansion its other components are strictly earlier, together with the receiving first left coefficient on that same left input. Thus the two actual paired-lane matrices in §1 describe the projected **raw** grade, not its saturation. For every omitted bad strip use only its actual primitive rank bound.

Because the original graded map was generically an isomorphism, the errors from removing the bad strips, splitting the coarse sources, and discarding the two tails are bounded in total rank by a quantity tending to zero. After these removals, fixed sources can fill only their own lanes and tie sources only their particular tie cells. There can be no positive-rank extra good source mapping to zero, by graded injectivity. Hence the original fixed nominal ranks and the prescribed aggregate tie counts are recovered up to the summed rank error. In particular the \(h_2\) rank in the later cell tends to \(C\), its full available rank. No requirement about preserving the two band projections by the original ungraded section was used.

## 4. Keep the low-column index at finite depth

One cannot discard a rank-small source at arbitrary increasing depth and infer a small index error. We instead choose a common fixed depth in each prime and prove the needed lower bounds there.

In one split grade, factor \(q\) from each prescribed low fourth source after passing to its actual coefficient lane. Let \(B_0\) be the resulting integral map on the primitive domain \(W\) into the primitive ambient grade of rank \(r_T\). Let \(r_{\rm low}\) be the selected low rank. For \(p\) put \(b=v_p(q)\); units do not affect the length. At depth \(H\ge b\), the domain of the priced version is of length \(H r(W)-b r_{\rm low}\). Multiplication by \(p^b\) injects the kernel of \(B_0\) modulo \(p^{H-b}\) into the kernel on this scaled source modulo \(p^H\). This is an actual finite-depth inclusion on primitive source towers. Writing \(E^{\rm amb}_h\) for the deficit relative to the **full ambient** grade rank gives
\[
 E^{\rm amb}_{p,H}(B_q W)
    \ge b\,r_{\rm low}+E^{\rm amb}_{p,H-b}(B_0 W)
                         +b[r_T-r(W)] .
 \tag{4}
\]
The last term is nonnegative. This maintains the low index even when the remaining raw image has a finite-depth tail or the splits lost a small rank. Fixed non-tie lanes merely contribute this baseline, since only their own original columns remain at that grade. On the two tied cells apply (4) before using the normalized matrices of §1. Take \(H\ge b+2\) so the necessary normalized finite tests follow. Only after making the summed splitting errors small at this fixed \(H\) do we infer an uncapped lower bound.

## 5. Arithmetic calculation and sharpness

Let \(u\) be the total \(h_1\) rank appearing in the later split tie grades, so its earlier gain is \(C-u\), up to a vanishing rank error. Let \(r_3,r_4\) be the low ranks retained in the earlier grades. They sum to \(C+u\), and the later low ranks are \(C-r_3,C-r_4\), up to the same error. These equations follow from the ranks of the complete tie grades and the prescribed original label profile. In particular \(r_3,r_4\ge u\) in the limit.

At \(2\), in the normalized images, the first high vector lies on axis 3 and the second on axis 4. In the earlier cell the mod-\(2\) rank on axis 4 is at most \(r_4\), giving lower deficiency \(C-r_4=r_3-u\) after summing the grades. In the later cell rank on axis 3 is at most \(u+C-r_3\), giving a second \(r_3-u\). At \(7\) the alignments reverse, giving two contributions of at least \(r_4-u\). These are actual mod-prime rank inequalities on the split grade maps; the full normalized deficit at depth \(H-b\ge1\) is at least its mod-prime deficit by reduction.

At \(3\) and \(5\) enlarge the normalized later raw grade by the full primitive \(h_2=(2,7)^t\) lane and quotient by it. This enlargement can only lower the deficit. Its primitive quotient functional \((7,-2)\) maps \(h_1\) to \(45\). If the selected \(h_2\) misses rank \(\Delta\) in that grade, the total remaining source rank in the quotient is at most its target rank plus \(\Delta\): before adding the full \(h_2\), the entire split source had rank no larger than the original two-lane target. At depth \(H-b\) the high 1 source thus loses at least \(v_p(45)\) times its rank in the quotient length bound, up to \((H-b)\Delta\). Summing and taking the fixed-depth rank errors to zero yields \(2u\) at \(3\) and \(u\) at \(5\). This argument deliberately does not require the projected raw quotient of a partly present \(h_2\) to be its saturation.

The baseline from (4) is the original full-window rate at each \(p\): the retained low ranks have lost exactly \(2C\) from the nominal low rank \(2a_ta_V\). The weighted excess obtained from these four primes is at least
\[
 2(r_3-u)\log2+2(r_4-u)\log7+u\log45
     \ \ge\ 2(C-u)\log2+u\log45
     \ \ge\ 2C\log2 .
\]
This handles every candidate section; the finitely many \(q\)-primes outside those four supply their baseline by (4). The explicit nominal-band choice with \(u=0\) has normalized determinant \(2\) on each cell and attains the bound. The common real capacity reserve in AP25V thus remains sufficient for the now sharp optimum over this larger single-slot class.

## 6. Scope and source pins

A single-slot exact-section obstruction is not an obstruction for an arbitrary simultaneous collection on \(N\) disjoint word slots. In the latter, two distinct site-band patterns can have the same **aggregate** right and left scores; the single-slot separator argument would then only split by aggregate scores, not by each site's band. Nothing here rules out nontriangular score-preserving mixing of those paired patterns. No paired-word construction is used in the proof.

The original band geometry, coefficient array, full-window rates, and real budget are in [AP25V at b2b545e6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b2b545e665be365017ad71dc17ab41489e38a9b2/research/foundations-rebuild/one-real-budget-for-two-shared-tied-bands.md). The primitive products and the whole-flag grade calculus are AP-007.5c and AP-007.23e. They are used respectively for the neutral original spectator and for exact filtered indices before reduction. All fixed-depth comparisons here use the same original marked source and target towers.
