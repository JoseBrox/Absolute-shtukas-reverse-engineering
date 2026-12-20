# Arbitrarily interleaved local taps can miss the full binary copying width

A single actual addition tensor over \(\mathbf F_2\) has full geometric copying gain: the two independent bits each pay the full width of the copy shape. The same charge is not always recoverable from localized transitive taps, even if their order is completely unrestricted. A diagonal segment already separates the two accounting methods. The gap below is exact and survives the infinitesimal-copy limit.

This continues [the integral binary action and prescribed-order boundary of EXTERIOR43](common-exterior-digit-translations-and-copy-charge43.md). The localized lower certificate is AP-007.11c §2, equation (5), and the independent geometric control is AP-007.11j §2, equation (2). Both are pinned at [0937fe7acf9860647cca569b34550c0edc713277](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/0937fe7acf9860647cca569b34550c0edc713277), source blobs `c9f56c8e6c4848e1d8402c68008fdf9a5fb75046` and `7e652dd7cccf432245f1e0dca10da9b5ac54ce84`, respectively.

## 1. The actual actions and tap class

At sites \(x_1,x_2,x_3\) the actual integral tensor has bit readings \(a_1,a_2,a_3\) and coefficient \({\bf 1}\{a_1+a_2+a_3=0\}\). For a whole word of \(n\) bits the same indicator uses addition in \(G=\mathbf F_2^n\). This factor may multiply an arbitrary fixed shared matrix coefficient \(B_{rc}\), or the actual product coefficient in any fixed row- and column-count projection; the matrix tags remain fixed. All word values occur on every nonzero tag branch.

A legwise permutation, acting independently of the values on the other legs, preserves the parity indicator iff its three maps have a common invertible linear part and translation parts of sum zero. Indeed, writing the condition as \(f_3(a+b)=f_1(a)+f_2(b)\) and setting \(a=0\) or \(b=0\) reduces it to a common additive map and its three translations. In the one-bit case the only nontrivial actions are the three pair flips. More generally, an action that moves a whole observed leg on any nonzero tag branch also moves at least one of the other legs on that branch. Copies of any moved label must be acted on together, because their equality is literal in every assignment. Pair translations by \(G\) are exact and transitive on either whole word. These statements require no factorization of \(B\); if a permitted action depends on tags, its active physical support is the union over nonzero branches.

A localized tap here means adding a copy of **one literal whole leg** at a point in its own \(x_i+K\), keeping all its earlier copies. Start with one copy at each \(x_i\), and assume \(0\in K\). The AP-007.11c certificate for that step is the active hull's width increase times \(\log|G|\). Its active hull must contain the old copies of the observed leg and of at least one other leg. Additional active sites, e.g. the third leg under a common nonidentity linear part, cannot increase the certified increment: enlarging the old hull decreases the support gain from any one new point. It is consequently enough to analyze steps with one mandatory partner \(j\); pair translations realize these steps exactly. Simultaneous additions using one pair and one width charge can be serialized in any order, with exactly the same total width gain by telescoping the hull of that pair. The class does not include joint auxiliary indices, splitting word legs into partial readings, moving sites, deleting paid copies, tag actions, or applying one leg change conditioned on the values of other legs. In the strict obstruction below the three translated segments are physically disjoint, so a co-located joint tap is not available.

## 2. A directional dual certificate

Write \(s_i=s_i(u)\) for the support of the current copies of leg \(i\) in direction \(u\). A tap of \(i\) changes \(s_i\) to \(s_i'\ge s_i\), without changing the others. If its partner is \(j\), the certified directional gain is
\[
  \max(s_i',s_j)-\max(s_i,s_j).
\]
The dual potential \(\Phi(s)\) is the sum of the two largest supports. With \(k\) the third leg, its increment is the same expression with \(s_j\) replaced by \(\min(s_j,s_k)\). The exact difference (lost gain) is
\[
             [\min(s_i',s_j)-\max(s_i,s_k)]_+.                    \tag{1}
\]
It is the length swept by the moving support while it is strictly between the two others with the selected partner on top. Integrate with half arc length on \(S^1\), so half perimeter \(W(K)=\tfrac12\int h_K(u)\,du\). Once all three copied hulls are \(x_i+K\), each support has increased by \(h_K(u)\), so the total potential gain is \(2W(K)\). The potential losses (1) telescope independently of the temporal order. A bound for complete schedules also bounds every partial schedule, which can be extended with nonnegative increments.

## 3. Complete obstruction for distinct transverse sites on a segment

Let \(K=[0,Lv]\), \(L>0\), \(v\) a unit vector, and let \(w\) be a perpendicular unit vector. Each leg's state is just its furthest reached displacement \(\ell_i\in[0,L]\). All smaller displacements are already in its copied hull, so interior or repeated taps do not change this description. On the half circle \(u\cdot v\le0\) there is no support gain. Parametrize the other half by \(u=(v+t w)/\sqrt{1+t^2}\). Dividing each support by \(u\cdot v\) gives the affine line
\[
 z_i(t)=b_i+\ell_i+y_i t,\qquad b_i=x_i\cdot v,\quad y_i=x_i\cdot w.
\]
Assume the three \(y_i\) are distinct and label them \(y_1<y_2<y_3\). During a middle leg advance at \(\ell=\ell_2\), let
\[
 d_{12}=y_2-y_1,\quad d_{23}=y_3-y_2,\qquad
 \alpha=\frac{b_1+\ell_1-b_2-\ell}{d_{12}},\quad
 \beta=\frac{b_2+\ell-b_3-\ell_3}{d_{23}}.
\]
With partner \(1\), precisely \(t<\min(\alpha,\beta)\) is lost; with partner \(3\), precisely \(t>\max(\alpha,\beta)\) is lost. For example, for partner \(1\) these are exactly the simultaneous inequalities \(z_1>z_2>z_3\). Formula (1) integrated during a finite advance is the integral of the indicator of this condition over the swept \(\ell\). Since \(\tfrac12(u\cdot v)\,du=\tfrac12(1+t^2)^{-3/2}dt\), the normalized angular cumulative loss weight is
\[
                    F(t)=\frac{1+t/\sqrt{1+t^2}}2 .
\]
Thus partner choices cost \(F(\min(\alpha,\beta))\) or \(F(-\max(\alpha,\beta))\) per unit progress. Regardless of all earlier moves, the tail cutoffs remain bounded on \([0,L]^3\); consequently both losses have a common strictly positive lower bound there. More explicitly, the following pointwise positive function of \(\ell\) is a schedule-independent lower bound:
\[
 \delta(\ell)=\min\left\{
 F\!\left(\min\left(\frac{b_1-b_2-\ell}{d_{12}},
                       \frac{b_2+\ell-b_3-L}{d_{23}}\right)\right),\
 F\!\left(-\max\left(\frac{b_1+L-b_2-\ell}{d_{12}},
                        \frac{b_2+\ell-b_3}{d_{23}}\right)\right)
 \right\}.
\]
It follows from minimizing each partner's loss separately over \(\ell_1,\ell_3\in[0,L]\), even allowing two different minimizing states. Every complete schedule loses at least \(\int_0^L\delta(\ell)\,d\ell>0\), because the middle leg must traverse all of \([0,L]\). This bound includes arbitrarily fine interleaving, even a limit of finite schedules with unbounded length.

For the converse, if two transverse projections agree, first copy the member of that pair with the larger \(b_i\) using the member with smaller \(b_i\) as partner. On the positive half circle the partner never overtops the copied leg, and this step earns \(L\). Then finish the other two legs using their own pair: their support maximum increases by exactly \(h_K\), earning another \(L\). Hence for whole-leg taps on segments, full \(2W(K)\) is possible exactly when there is a transverse tie. This converse is stated for separate labelled tap operations if two target sites happen to coincide. No continuity of the tap optimum under thickening a segment is asserted.

## 4. An exact continuous optimum

Suppose now \(b_1-b_2,b_3-b_2\ge L\), with distinct ordered transverse projections as above. Then \(\beta\le0\le\alpha\) throughout the entire state cube. The best middle-leg coefficients are attained **simultaneously** at \(\ell_1=\ell_3=L\): maximize \(\alpha\) and \(-\beta\) there. Therefore
\[
 D=\int_0^L F\!\left(-\max\left(
                  \frac{b_1-b_2+L-\ell}{d_{12}},
                  \frac{b_3-b_2+L-\ell}{d_{23}}\right)\right)\,d\ell        \tag{2}
\]
is an unavoidable loss. It is attainable. First advance both extreme legs to their ends, with the middle leg as partner. An advance of leg 1 could lose only when \(z_2>z_1>z_3\); the first inequality says \(t>\alpha\ge0\), where \(z_3\ge z_2\), contradiction. Leg 3 could lose only when \(z_2>z_3>z_1\); now \(t<\beta\le0\) gives \(z_1\ge z_2\), again impossible. Advance the middle leg last, choosing the better partner for each progress value. The two displayed affine functions intersect at most once unless identical, so at most one switch is needed. The optimum is exactly \((2L-D)\log|G|\).

For actual sites anchor \(A=(0,0)\), digit \(Z=(x,0)\) and hub \(H=(0,h)\), set \(x,h\ge2\) and \(K=[(0,0),(1,1)]\). With \(v=(1,1)/\sqrt2\), \(w=(-1,1)/\sqrt2\) the order is \((Z,A,H)\), \(L=\sqrt2\), \(b_1=d_{12}=x/\sqrt2\), \(b_3=d_{23}=h/\sqrt2\), and \(b_2=0\). Put \(m=\min(x,h)\). Equation (2) evaluates to
\[
                D=\frac{\sqrt2+m-\sqrt{m^2+2m+2}}2>0,
\]
because the larger of the two cutoff magnitudes is \(1+(L-\ell)/(m/\sqrt2)\). In particular \(x=2,h\ge2\) gives \(D=(\sqrt2+2-\sqrt{10})/2\), attained using three taps: \(Z\) paired with \(A\), \(H\) paired with \(A\), and \(A\) paired with \(H\). If \(tK\) with \(0<t\le1\) is copied instead, replace \(L\) by \(t\sqrt2\) in (2). For \(x=2,h\ge2\),
\[
                 \lim_{t\downarrow0}\frac{D(tK)}t=(\sqrt2-1)/2.
\]
The gap therefore persists in the copying derivative and uniformly at distant hubs.

## 5. The pure binary tensor itself has no such geometric loss

Take \(G=\mathbf F_2\) and the coefficient matrix \([1]\). Any two distinct labels determine the entire assignment of size \(4\). Apply the proved gathering estimate AP-007.11j (2) in each angular chamber, choosing the two distinct labels with largest support, at actual sites attaining those supports. Initially the resulting integral is \(W(\operatorname{conv}\{x_1,x_2,x_3\})\log2\): the integral of \(s_1+s_2+s_3\) is zero, and \(-\min s_i(u)=\max s_i(-u)\). The geometric binary-group width formula in §3 of the same source gives exactly this original value. After copying all legs, both chosen support values acquire \(h_K\), so the geometric price gains at least \(2W(K)\log2\). Ordinary simultaneous copying of the complete size-\(4\) assignment gives the matching upper bound. This establishes that our gap is in the restricted localized certificate, not the true geometric price. No sharp arithmetic or general shared-matrix determinant assertion follows.

## Replay

Run `node interleaved-binary-tap-dual44.js` ([checker](interleaved-binary-tap-dual44.js)). The proof above handles arbitrary continuous segment positions, while the independent replay uses integer convex hulls and rigorously enclosed square-root sums on finite rational grids. It checks every increasing internal jump, every leg order and both partners on six grids (2,328 states, 46,824 transitions in all); cross-checks the exact three-tap certificate; and exercises a horizontal segment with a transverse tie and full gain. It also checks all legwise permutations for two bits, and 8,192 actual coefficient identities with signed dense and sparse shared \(2\times2\) matrices after row/column count projection.
