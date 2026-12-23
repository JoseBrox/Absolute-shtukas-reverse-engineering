# Orthant measure and separated return rank

**AP27BF.** Cumulative ranks of the original radial projections yield a common finite measure. Its cell mass counts a corrected grade, where an original later source tail pays the old receiver prefix. It is not the literal projected cell rank. On a fixed separated rectangle, a small-rank completion by one map agreeing with all prescribed downward return blocks on a whole mesh would force logarithmic growth of the original unweighted grid ranks. No such small-rank completion, growth rate, or actual score-window comparison is asserted.

Use the [original zero carrier](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), the [literal radial splittings](triangular-stages-of-the-original-cross-zero-projection.md), and the [two oriented blocks of the carried norm](an-ordinary-digit-exchange-on-an-original-separated-projection.md#3-keeping-all-three-source-grades-and-all-three-receiver-complements). Throughout, \(\nu\) denotes either generic rank or actual ordinary image length at depth one at three, treated separately. The fine and coarse scales below are score widths, not prime depths.

## 1. The shared orthant rank has a finite corrected cell measure

For the forward orientation, retain the original source tail \(A_2(a)\) and project to the prefix \(B_3(b)\) along \(A_1(b)\). Its rank is exactly
\[
 R(a,b)=\nu(A_2(a))-\nu(A_2(a)\cap A_1(b)).
\]
The reverse orientation uses \(A_3(b),B_2(b)\) instead, and has the same \(R\) by the original simultaneous permutation that fixes label 2 and swaps 1 and 3: the orthant rank depends on the receiver tail, not which original prefix complements it. This identity concerns ordinary images at the chosen sort, not reduction of a separately formed ordinary meet. Replacing the radial source splitting \(E_{21}\) by the genuine comparison \(E_{23}\) does not change \(R\), since the tails \(A_2(a)\) stay fixed. Thus \(R\) is also the orthant rank of the actual triangular \(D\) stage. Conversely the complements and fine grade projections need not stay fixed.

For \(I=[a,a']\), \(J=[b,b']\), let \(F=E_{13,J}\), \(B=B_3(b)\), and let \(Y_a,Y_{a'}\) be the actual images of \(A_2(a),A_2(a')\) in \(B\oplus F=B_3(b')\) under \(K_{b'}\). Then \(Y_{a'}\subseteq Y_a\), and
\[
 \mu(I,J)=R(a,b')-R(a,b)-R(a',b')+R(a',b)
          =\nu(Y_a\cap F)-\nu(Y_{a'}\cap F)\ge0.                     \tag{1}
\]
Indeed \(K_b\) on this receiving prefix is its actual projection onto \(B\) along \(F\). On all finite meshes (1) telescopes, and the total mass on the whole quadrant of radial source and receiver values is \(\nu(A)\). Each interval marginal is its Gaussian band size: take the other variable over the whole half-line in (1). Thus the nonnegative rectangular increments give a finite measure with nonatomic marginals, and endpoint conventions agree. No scalar joint law on three scores is used. This measure is common to both oriented cross-zero maps and to the forward \(D\) stage's same-tail orthants.

There is an exact ordinary interpretation of (1). In the ORIGINAL \(E_{21}\) source split put \(S=E_{21,I}\), \(S'=A_2(a')\). Write \(f_B,f_F\) for the actual projections from \(S\oplus S'\) into \(B,F\). Put \(Z=f_F(S'\cap\ker f_B)=Y_{a'}\cap F\), and \(S^\circ=\{s\in S:f_B(s)\in f_B(S')\}\). For \(s\in S^\circ\), choose \(t\in S'\) with \(f_B(t)=f_B(s)\). Then
\[
 \bar u(s)=f_F(s)-f_F(t)\pmod Z
\]
is an ordinary graph map \(S^\circ\to F/Z\), well-defined by the definition of \(Z\), and its image has rank precisely \(\mu(I,J)\). Thus \(\mu\) counts the corrected fine grade where the actual later source tail pays the old receiving prefix. It is not the literal block \(m=f_F|_S\). More precisely put
\[
 e_s=\nu(mS)-\nu(mS^\circ),\quad e_z=\nu(mS^\circ\cap Z),
 \quad e_r=\nu\ \operatorname{im}\bigl[s\mapsto f_F(t)\bmod Z
                                            \text{ on }S^\circ\bigr].
\]
All three terms use the same two marked decompositions, and the last map is defined by the same graph as above. Rank-nullity in the actual fixed sort gives
\[
       \mu-e_r\le\nu(mS)\le\mu+e_s+e_z+e_r.                         \tag{2}
\]
This isolates the source admission loss, tail-only band overlap, and tail return. In particular summing the common pairwise measure contributes only \(O(1)\) at any radial resolution; bounding either oriented variation through (2) requires a genuinely localized estimate of the original spill terms. Declaring the pairwise measure a scalar model of the literal block would skip exactly this graph correction.

## 2. A separated multiscale obstruction for both rank completions

Fix a compact radius interval \(K\) of positive length inside \((0,\infty)\), for instance \([1/8,3/16]\). Its reflected score rectangle \(-K\times K\) has genuine strictly positive gaps in \([1/4,3/8]\), below the two original W gaps. Work on one fine radial mesh of step \(\theta\) and its original last tail, and use only full cells in \(K\). For the forward oriented block omit the overall unit sign and write \(m_+=DU\) as in the [original forward factorization](triangular-stages-of-the-original-cross-zero-projection.md#1-simultaneous-zero-carrier-marks-and-the-two-genuine-triangular-stages). Let \(U_0\) be the direct sum of its diagonal grade isomorphisms on the fine mesh, i.e. the true quotient isomorphisms \(E_{21,i}\to E_{23,i}\). Define the actual return \(E^+=DU-DU_0\).

A quantitative test uses the rank of a **single map** \(G\) between the original split source and target agreeing with the \(E^+\) blocks on every \(j<i\) with both fine radial cells in \(K\). There is no condition on other blocks; in particular this is a rank-completion task on the actual downward path corrections only, not the rank of the whole already nonzero cross rectangle. \(E^+\) itself is one such map. Write \(d=\nu(\operatorname{im}G)\). For arbitrary such \(G\), the original grid sum satisfies
\[
 \mathcal V_{+,\theta}(-K\times K)
       \ \ge\ c_K \log^+\!\left(\frac{h_K}{\max(\theta,C_K d)}\right)
                    -C'_K .                                      \tag{3}
\]
The same bound for the BD norm grid sum follows with an extra factor \(2/3\), since pointwise \(n_\star\ge(2/3)r_+\). One may take the infimum of \(d\) over all such maps by approximation. In particular a bounded separated norm grid sum forces, on this genuine set of blocks, a positive nonvanishing rank cost for completing the return map; if the sum is at most \(B\), the necessary rank is at least \(c\,e^{-C B}\) for small enough \(\theta\). If a completion with \(d=O(\theta^\alpha)\) for any \(\alpha>0\) were available, (3) would instead force a logarithmic lower for the original unweighted separated rank sum. Neither side of that alternative is assumed.

**Proof of (3).** Consider aligned coarse meshes of widths \(h=4^k\theta\) up to a sufficiently small fixed \(h_K\). A full coarse source bin \(I_h\) and target bin \(J_h\) in \(K\) at radial index difference three, source higher than target, have all their fine subblocks \(j<i\). Thus the coarse restricted return is literally the restriction/readout of \(G\), and has rank at most \(d\). Regrouping \(U_0\) on a coarse source bin makes an ordinary isomorphism onto the corresponding sum of actual \(E_{23}\) fine grades, exactly the coarse grade. The comparison block \(DU_0\) therefore has the rank of the true coarse \(D\) block. In its original **negative-\(S_3\) reference score** this is a same-side transition between two score bins spaced by three steps. By the [positive fixed-scaled-gap profile](original-gaussian-projection-profile-and-rank-variation.md#3-a-nonzero-profile-at-every-fixed-scaled-gap-for-generic-rank-and-p3), read on the [actual triangular stage](triangular-stages-of-the-original-cross-zero-projection.md#4-direct-blocks-or-later-contributions-on-a-separated-rectangle), it has rank at least \(c h\), for all such bins in this compact interval and small \(h\), at \(\mathbb Q\) and separately at depth one at \(3\). Explicitly choose \(T=h^{-1}\), align the two band centers and use the fixed scaled gap \(T\delta=3-\tfrac12\); both moving bands fit their original bins. Hence the actual coarse \(m_+\) block has rank at least \(c h-d\).

When \(h\ge2d/c\), the \(\Omega_K(1/h)\) such coarse pairs together give a positive constant lower for the sum of ranks of the fine \(m_+\) blocks inside them. Indeed the coarse block rank is at most the sum over its actual fine source/receiver rectangles, by subadditivity of image ranks in the genuine direct sums. Distinct pairs within the scale occupy disjoint cells. Their **radial difference belts** lie in \([2h,4h]\), which are disjoint between \(h=4^k\theta\) scales. Therefore these constant lower bounds add across the indicated number of scales, giving (3). In particular no overlap or sum-of-ranks identity for overlapping paths is used. The rank norm of \(G\) bounds every separate coarse restriction and readout at the same ordinary depth, and no new kernel at a different depth enters.

Without any hypothesized small completion, the same proof at a fixed scale gives the unconditional alternative: the actual fine \(m_+\) block sum and the actual fine return block sum in its disjoint belt add to at least a constant \(c_K\). Thus if bounded unweighted variation were true, in all but \(O_K(1)\) of the geometric belts the true return block sum would be bounded below. A single rank-vanishing completion of their downward corrections is incompatible with that bound. Since the packing uses only a fixed lower-separated box after restoring the original negative-versus-positive score signs, this is not coalescing physical mass at the diagonal. The near-diagonal input belongs only to the actual same-side comparison \(D\), before reselecting the original source complement. The shared measure (1) has bounded total mass even on these very same coarse \(D\) cells: in all but \(O_K(1)\) belts the divergence of \(D\) is not explained by that measure. This is an actual obstruction to reading pairwise orthant differences as ranks of the separated product's constituent grades.

## 3. The reverse orientation and the opposite completion

In the reverse cyclic orientation the original map is \(E_{21}\to E_{32}\); use the intermediate \(E_{31}\), sharing \(B_1\) first and \(A_3\) second. Thus it is \(U'D'\), with \(D'\) upper triangular and \(U'\) lower triangular in increasing radial order. These are precisely the reversals of the respective cyclic transports of \(D,U\) (use the label cycle carrying \(E_{23}\) to \(E_{31}\)). Consequently the actual \(D'\) same-side transition on the original negative-\(S_1\) bins has the same fixed-step lower as \(D\), by the original label symmetry and AT applied with source and receiver in that indicated direction. Its triangle is upper in radius, so the tested \(j<i\) correspond to increasing negative \(S_1\) score. Put \(U'_0\) equal to the true diagonal grade quotient isomorphisms of \(U'\). Now the direct comparison is \(U'_0D'\), the correction \(E^-=U'D'-U'_0D'\) uses the **earlier** paths \(c<j\) in these same downward radial blocks, and the coarse grade-aligned isomorphism is on the receiver side. The same proof gives (3) for the reverse rank sum and any common downward rank-completion of these earlier corrections. Consequently the norm's bounded variation would force BOTH usable correction completions to have nonvanishing rank, for genuine late and early routes. The two orientations are not identified on individual fine cells. Neither the finite orthant measure nor these quantitative obstructions give an unconditional estimate of the separated unweighted rate.

## 4. Feasibility certificates for a single return completion

The completion rank in (3) has useful direct tests beyond bounding each block individually. Order the actual retained fine grades in \(K\) by increasing radius. Denote the prescribed blocks \(E_{ji}^{\pm}\) for \(j<i\). For each source index \(i\), let \(R_{<i}\) be the actual receiver prefix comprising the grades in \(K\) with index less than \(i\). Both of the rectangular maps into \(R_{<i}\) from source grades \(i,i+1,\dots\) and from source grades \(i+1,\dots\) are fully prescribed. Let their respective images be \(W_{\ge i}^{(i)}\supseteq W_{>i}^{(i)}\), calculated in the original depth-one sort at three or in the generic sort, throughout with the same primitive grade inclusions and projections. Then every completion obeys
\[
  \sum_i \bigl(\nu(W_{\ge i}^{(i)})-\nu(W_{>i}^{(i)})\bigr)
             \ \le\ \nu(\operatorname{im}G).
                                                                    \tag{4}
\]
Indeed if \(V_{\ge i}\), \(V_{>i}\) are the images of the two source tails under \(G\) itself, their successive quotient maps onto \(W_{\ge i}^{(i)}/W_{>i}^{(i)}\) under the true prefix projector. The ranks of the \(V\)-quotients telescope on the actual map \(G\). A separately useful lower is the rank of any fully prescribed prefix-by-tail rectangular block; it follows by source restriction and target projection. Neither lower permits choosing a new completion for each source cell.

An actual upper certificate is the zero-extension
\[
             \widehat E = \sum_{j<i} Q_j E^\pm P_i ,
\]
where \(P_i,Q_j\) are precisely the original input/output grade projectors, with zeros elsewhere. This is one legitimate map on the fixed carrier, and its image rank is an upper bound for the infimum in (3). Its rank can be bounded by the sum of the actual per-column prefix-image ranks, although the rank of their joint image is the sharper certificate. Over a finite vector carrier with unrestricted linear completions the lower (4) is attained: fill columns from last to first, lifting the intersection of the prescribed column-prefix image with the already filled prefix image into the span of already filled columns, and extending only a complementary set of independent prefix directions. This last finite linear observation is **not** an assumption that arbitrary sections exist as internal maps in the signed reconstruction. The necessary lower (4) and the explicit ordinary upper use only its actual named maps and hold there directly. They make (3) a test of simultaneous return capacity, not a proposed replacement based on per-box least ranks.

## 5. Relation to the actual ordered primitive receiver mask

The [ordered primitive receiver test](a-primitive-separator-for-ordered-norm-receivers.md) uses the same carried norm with two receivers in the ordered subintervals \([0,1/64]\) and \([1/64,1/32]\) of the AV receiver band. Its single separator is the true primitive decomposition \(A=A_1(1/64)\oplus B_2(1/64)\). The early \(E_{13}\) grade kills the first tail, and the late \(E_{32}\) grade kills the second prefix; thus the two complementary masks isolate the two actual readouts without multiplying either by a prime. Their map differences have genuine raw and generic positive grid sums (use respectively the forward \(E_{21}\to E_{13}\) and \(E_{13}\to E_{32}\) arrows). This supplies an actual weighted/primitive distinction, but it does not produce a common completion of the return in (3). In particular no control of a single source-split defect across all receiver grades follows just from the existence of that primitive separator.

The scope of (3) is therefore a quantitative alternative in the original boxes. For example, if the unweighted norm grid sum were \(o(\log(1/\theta))\), a completion of either orientation with \(d=O(\theta^\alpha)\) for any fixed \(\alpha>0\) could not exist even along a subsequence. Conversely a genuine power-small common completion for either orientation would force logarithmic growth of its actual unweighted ranks. No such completion, rate premise, or square-root estimate is asserted for the original table.
