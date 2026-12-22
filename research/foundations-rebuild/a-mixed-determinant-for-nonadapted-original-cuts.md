# A mixed real determinant on two original cuts without an adapted ambient lattice

**AP-007.26.** There is an exact same-witness determinant and price formula for two actual primitive cut lattices whose sum may be nonprimitive. The real calculation allows arbitrary covariance within each cut, including coupling with their common part. It uses their actual integral pushout, applies across all marked substeps satisfying an explicit primitive test, and tensorizes on literal product cuts even when every word has an independent price. A native true affine example has a nonzero dyadic defect. On the other hand a marginal real budget need not pay for the image of the **same** original sources when a further coefficient map creates new overlap.

## 1. The source gluing test and the original pushout

Work in one finite integral chart with lattice V and a supplied positive definite real metric H. Let U,W be two actual primitive cut lattices, \(C=U\cap W\), \(L=U+W\), \(S=\operatorname{Sat}_V L\), and write \(u,w,c,r=u+w-c\) for the corresponding ranks. Use the actual pushout presentation
\[
        E=(U\oplus W)/\{(x,-x):x\in C\},\qquad B:E\longrightarrow S,
        \quad [x,y]\longmapsto x+y.                              \tag{1}
\]
The pushout source is free because the relation is primitive; B is injective with image exactly L, not S. Keep the two original source labels as their indicated inclusions in E. Compare this presentation with the identity presentation of S. Its primitive equality graph is the graph of B, with output precisely L. No independently saturated lattice is substituted.

This explicitly goes outside a joint primitive ambient adapted chart: U and W split over their common lattice **inside E**, even if they do not split inside S. One integral construction works across all actual substeps \(U_i\subset U,\ W_j\subset W\) which contain C. Indeed in this case
\[
     E/(U_i+W_j)\simeq (U/U_i)\oplus(W/W_j),
\]
which is free when the original steps are primitive. Primitivity of each named step inside E follows also from its primitivity in V and the inclusion \(E\simeq L\subset V\). The two-filtration criterion in AP25Z supplies a single integral splitting of the graph across the two chains. For arbitrary primitive substeps, the exact condition at a crossing is instead that the image of \(\operatorname{diag}^-(C)\) in \((U/U_i)\oplus(W/W_j)\) be primitive. This follows by quotienting (1), and is both necessary and sufficient for that graph-arm sum to be primitive. It does not assert that the corresponding sum is primitive in V, or that the ordinary finite reductions are fresh intersections.

There is a useful exact way to see where the ambient nonprimitivity went. For an equality graph \(R=\ker C_0\) in a combined original source, two source steps F,G, and \(P=\operatorname{Sat}(F+G)\), there is an exact sequence
\[
\begin{split}
0\longrightarrow \frac{C_0F\cap C_0G}{C_0(F\cap G)}
 &\longrightarrow \frac{R\cap P}{(R\cap F)+(R\cap G)}\\
 &\longrightarrow \ker\!\left[\frac{P}{F+G}\longrightarrow
             \frac{C_0P}{C_0(F+G)}\right]\longrightarrow0.         \tag{2}
\end{split}
\]
The first term is the AP25Z difference-map identity on \(F+G\). For surjectivity on the last term, if \(x\in P\) maps to \(C_0(F+G)\), subtract a literal earlier input with the same \(C_0\)-image. This uses the actual equality graph before reduction. When the defects are finite, uncapped lengths add; no such addition for independently clipped grades is being presumed. In (1), both terms in (2) vanish on common-anchored substeps: the first is raw equality of the two common-arm images, while the ambient torsion of the first presentation maps identically to the corresponding \(C_0\)-quotient. The arithmetic defect has not disappeared: it is the index of the actual output L in S. This also distinguishes absorption by the comparison map from choosing a saturated output.

## 2. One real determinant, with arbitrary coupled covariance

We use \(h_H(M)\) for ordinary log covolume of a lattice in its real span in the indicated metric. Let \(U_0,W_0\) be the H-orthogonal complements to \(C_{\mathbb{R}}\) in the two real cut spaces; these complements are for the real calculation, not replacements of the original marks. Let \(\theta_j\) be their principal angles, including only the paired dimensions. Their intersection is zero. The real addition isomorphism
\[
       C_{\mathbb{R}}\oplus U_0\oplus W_0\longrightarrow S_{\mathbb{R}}
\]
has squared Jacobian \(\Xi=\prod_j\sin^2\theta_j\), since the overlap matrix of the latter two real spaces has singular values \(\cos\theta_j\). Write \(d=[S:L]\). Choose primitive lattice complements to C in each original arm (only for computing volumes), take their union with one copy of a basis of C, and use (1). Orthogonal projection off C and then the angle calculation give the same-witness identity
\[
      \log d = h_H(U)+h_H(W)-h_H(C)-h_H(S)+\tfrac12\log\Xi .        \tag{3}
\]
Every actual local loss is paid in (3): \(\log d=\sum_p v_p(d)\log p\), and any capped rank-correct raw length is at most its own Smith index. The lattice used in that sum is the actual L in (1).

Let \(G_U,G_W\) be arbitrary SPD covariance operators on their respective cut spaces, measured using H. In the decompositions \(C_{\mathbb{R}}\oplus U_0,\ C_{\mathbb{R}}\oplus W_0\), let \(D_U,D_W\) be the two blocks on the exclusive summands and \(S_U,S_W\) the Schur complements on the common part. Allow all cross terms within a cut. With \(\iota_U,\iota_W\) the original inclusions and adjoints taken in H, put \(G(t,s)=t\iota_U G_U\iota_U^*+s\iota_W G_W\iota_W^*\). In the one real pushout coordinate transform the block on \(C_{\mathbb{R}}\) is the sum of the two common blocks, its two off-diagonal blocks are those of the corresponding cut, and the two exclusive blocks have no mutual term. Taking their Schur complement and accounting for the addition Jacobian proves
\[
 \det_{S_{\mathbb{R}}}G(t,s)
   =\Xi\ t^{u-c}s^{w-c}\det D_U\det D_W\det(tS_U+sS_W).             \tag{4}
\]
This handles noncommuting covariances on the common part. Both formulas refer to one metric and one pair of intact original raw inputs.

For the joint profile \(d_U=u-c+\ell,\ d_W=w-\ell\), \(0\le \ell\le c\),
\[
 \Phi(d_U,d_W)=
   \inf_{t,s>0}\{\log\det G(t,s)-d_U\log t-d_W\log s\}.
\]
After the fixed constants in (4), the remaining infimum is exactly that for
\(\log\det(tS_U+sS_W)-\ell\log t-(c-\ell)\log s\).
It is a one-variable variational formula in the positive eigenvalues of \(S_U^{-1/2}S_WS_U^{-1/2}\), without requiring them to be jointly diagonal in the original metric. For \(0<\ell<c\) its derivative in \(\log(t/s)\) rises strictly from 0 to c before subtraction of \(\ell\), so the optimizing ratio exists. Log-det concavity, weighting the two summands by \(\ell/c\) and \(1-\ell/c\), gives the lower bound by their corresponding weighted log determinants plus \(c\,H_{\rm bin}(\ell/c)\). In the identity-covariance case on both cuts the exact base result is
\[
 \tfrac12\Phi(d_U,d_W)+h_H(U)+h_H(W)-h_H(C)-h_H(S)
     =\log d+\tfrac c2 H_{\rm bin}(\ell/c).                        \tag{5}
\]
Omit the entropy term if c=0. Thus the price-corrected real determinant pays the full raw prime loss in this genuine nonadapted setting, not just its individual marginal ranks. It is an exact finite two-arm comparison with the indicated covariance and height terms, not an absolute degree assertion on the arbitrary rebuilt system.

## 3. Native true affine test with rank 5 and rank 8

Use the original finite plane-word control in [AP25S, finite checks](conditional-calibration-on-two-original-sites.md). The two effective original slots are three native planes apiece, with amplitudes \((3,2,2)\) and \((4,3,2)\), positive magnitude lists
\[
              (7,1,3,3),\qquad(9,1,3,5).
\]
In each named zero-pair basis the remaining original zero graph has matrix
\[
 F=\begin{pmatrix}2&1&1&1\\-1&0&-1&-1\\-1&-1&0&-1\\-1&-1&-1&0\end{pmatrix},
 \qquad F^2=I,\quad\det F=-1 .
\]
The two actual mixed-sign parts of the true sum cut, on the same residual chart, have generators \(f_i\otimes F^{-1}f_j\) when the first magnitude minus the second admits the cutoff and \(F^{-1}f_i\otimes f_j\) with the reverse comparison. Use threshold \(3/2\): this gives the same pairs as “difference at least 2,” but all comparisons are strict on a nonempty open set of the original sample amplitudes. Call these two primitive lattices U and W. Their primal charts are subsets of actual unimodular word bases. With zero-based indices the two lists of pairs are respectively
\[
   (01,02,03,21,31),\qquad(00,10,12,13,20,23,30,33).
\]
The one relation in their combined list has coefficients
\((-1,0,0,1,1;\ 0,1,-1,-1,0,0,0,0)\).
Drop the first U column. In the common lexicographic rows
\((0,1,2,3,4,7,8,10,11,12,14,15)\) the remaining square matrix has determinant \(-4\); all other rows are zero. Modulo 2 its rank is 11. Thus \(S\) is the literal twelve-coordinate primitive row space, the exact raw Smith list is \(1^{11},4\), and a simultaneous adapted integral ambient chart for the two cuts is impossible. The same raw map has two capped dyadic digits \(\min(h,2)\) and no losses at other primes.

Fix the Euclidean metric on this actual transported residual coordinate chart; it is not separately reset in either arm. The Gram determinants of U, W, their shared primitive line, L and S are respectively \(63,21,9,16,1\). These follow by multiplying the above columns and using the single primitive relation for the common generator. Consequently
\[
        \Xi=\frac{16}{147},\qquad
        \det(tP_U+sP_W)=\frac{16}{147}(t+s)t^4s^7 .
\]
The same-witness price identity (5) here has cost \(\log4+\tfrac12 H_{\rm bin}(\ell)\), \(0\le\ell\le1\). This exhibits the arithmetic surcharge already for two actual true affine pieces, rather than assuming a common arbitrary Gaussian magnitude law or an integral adapted ambient frame.

## 4. Exact product price with independently variable word prices

The interior profiles can be realized by actual marked selections whenever the indicated primitive scalar region is available: use primitive complements of C in both original source lattices. On a common independent primitive region of normalized rank \(\ell/c\) retain the whole U and the exclusive W complement; on its complement retain the exclusive U complement and the whole W. Both selections generate the identical raw L with unique output witnesses, and pay the same index. For example choose the original independent half when \(\ell=c/2\); a fixed finite lattice only has the discretely available occupations. The variational identity itself uses real profiles. This auxiliary gate chooses the original label carrying C, and does not create the native mixed index.

Form N disjoint **literal products** of the original cut pair, retaining all original word labels \(\omega\in\{U,W\}^N\); a word uses the product of those actual cut pieces, not a new summed-score cutoff. Their combined raw image is \(L^{\otimes N}\) by integral distributivity. The pushout and the selected unique witnesses tensor through the same product. Put \(G_i=\iota_i G_i^{\rm cut}\iota_i^*\) for the base operators, \(G_\omega=\bigotimes_j G_{\omega_j}\), and prescribe the joint word exposures \(d_\omega=\prod_j d_{\omega_j}\). For arbitrary positive word prices \(z_\omega\) take the operator \(\sum_\omega z_\omega G_\omega\) on the same \(S_{\mathbb{R}}^{\otimes N}\) and product metric. The exact product capacity is
\[
 \inf_{\{z_\omega>0\}}\left(
   \log\det\sum_\omega z_\omega G_\omega-\sum_\omega d_\omega\log z_\omega
                   \right)=Nr^{N-1}\Phi(d_U,d_W).                 \tag{6}
\]
For an interior base optimum \(t_i\), the logarithmic derivatives of the base determinant are \(t_i\operatorname{tr}(G^{-1}G_i)=d_i\). At the single product price \(z_\omega=\prod_j t_{\omega_j}\), the operator is \(G^{\otimes N}\); the trace and logarithmic derivative on the original word \(\omega\) are the products of the base derivatives. The objective is convex in all log prices, by the nonnegative Cauchy--Binet monomial expansion of the determinant of a positive sum of fixed real Gram matrices. Thus this stationary point is a global minimum even over independently varied word prices. Its value is precisely (6) by determinant and price exponent multiplication. The proof uses real factorization of the covariance operators, not a relabeling or factorwise selection of prime witnesses. The fractional labelled allocation described above also gives the original product occupations \(d_\omega\).

In the native rank-twelve example the **same** original raw product has exact dyadic clipped deficit
\[
       \sum_{j=0}^N\binom Nj 11^{N-j}\min(h,2j)
\]
and no other prime factors. Its full index charge is \(2N12^{N-1}\log2\), and the same-metric covolume and capacity corrections in (3) and (5) multiply by \(N12^{N-1}\). This is an exact same-witness price comparison for genuinely nonadapted original product cuts. It does not solve the selection problem for the general summed-score windows of AP24c.

## 5. Guard: marginal productive prices can miss the shared-source index

The addition criterion of §1 is about the original source overlap. For a further map A on a common source, simply replacing that overlap by the intersection of its two output images is not allowed. The missing index, when finite, is
\[
                 [A(U)\cap A(W):A(U\cap W)] .
\]
The smallest hypothesis for this correction to vanish is equality of these two actual raw images. A primitive equality relation keeping **two different preimages** is a different problem and need not pay the same-source charge.

Here is a native finite guard. Use the actual AP20d zero-graph residual, with a common independent original right wedge \(G=\{Y\ge0,\ X-\vartheta Y\ge0\}\) for independent signed real scores and \(\vartheta>0\). Denote the residual product on this gate by \(D_0\). In two coefficient rows use the actual horizontal and diagonal left lifts, plus two unchanged named full spectator coordinates. The two inputs are \(U=(x,0,z)\), \(W=(w,w,z)\) in \((D_0^2)^3\). Use
\[
 A(x,y,z)=x+Ty+qz,\qquad
 T=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},\qquad q\ge2.
\]
In the fixed row form \(Q=3^{-1/2}\bigl(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\bigr)\), T and \(I+T=-T^2\) are isometries; the latter is a genuine rotation, with no invariant real line. Use the native physical form on the two left directions and the same induced row metric \( (2/\sqrt3)Q\) on the labelled z variables and the target. Each separate productive map has raw image \(D_0^2\) and uses a unit isometric section independent of q, whereas their original common source is exactly z and its image is \(qD_0^2\). In the actual kernel parametrized by \((y,z)\), the two patches enforce \(y=0\) and \(y=-q(I+T)^{-1}z\), respectively. Their common-source gluing defect is \((D_0/qD_0)^2\); per unit scalar residual the charge is \(2\log q\) and the true p-depth length \(2\min(h,v_p(q))\).

The marginal productive profiles can give the two original q-columns zero exposure. For the ordinary array \([I,T,I+T,qI]\), set the other prices to one and let those q prices tend to zero; then the Gram matrix is \(\bigl(\begin{smallmatrix}4&2\\2&4\end{smallmatrix}\bigr)\) with determinant 12. This bounds that marginal real log-squared price by \(\log12\), while paying the same-source squared cost requires \(4\log q\), already larger at q=2. A total exposure a of the two q-columns changes the exact pressure by \(2a\log q\) compared with q=1, by substitution of their two prices. The q=1 pressure is uniformly bounded above by its unit-price value \(\log21\); paying \(4\log q\) uniformly therefore requires a=2, and the actual qI pivot pays at that exposure. At q=14 the exact marked failures occur at both 2 and 7. The guard deliberately uses a same-source gluing requirement in a native primitive wedge; it is not a counterexample to the unrestricted AP24c determinant bound or to the charge for two freely separate preimages.

For comparison, the **full** Gram operator of the actual shared-source map in the single transported metric above is explicit. With \(c_0=2/\sqrt3\), write \(H_E=(Q_{\rm ctrl}\otimes Q)\oplus c_0Q\), with target \(c_0Q\). The adjoint of T in Q is \(T^2\), so \(T+T^*=-I\). The two physical components contribute \(c_0^2(2I+\tfrac12(T+T^*))=2I\) to \(AA^*\), and z contributes \(q^2I\). Thus the genuine one-map real budget is \(\log\det(AA^*)=2\log(q^2+2)\), which **does** pay the same-source index with exact reserve \(2\log(1+2/q^2)\) per residual unit. The failure concerns taking a marginal productive profile that discarded the actual shared-source term, not the common transported metric.

**Verification and limits.** The true affine native Gram numbers and index were checked by exact integer cofactors and all 1,820 maximal row minors of the indicated basis, along with mod-2 rank. The determinant, price and product assertions follow independently from (1)–(6). The result is a two-arm pushout covariance theorem and an exact product pressure on that template. It neither asserts an absolute degree on arbitrary native charts nor supplies one unchanged marked joint frame for unrestricted interacting scores.
