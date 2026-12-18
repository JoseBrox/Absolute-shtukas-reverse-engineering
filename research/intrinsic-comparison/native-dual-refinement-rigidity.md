# Perfect inherited duality forces strict native pullback

This gives a sharp positive cancellation criterion for a native diagram of sixteen-letter tensor frames. It is an exact statement about the genuine CP086-G root coefficient and all its actual primitive controls, not a claim that the current mixed sixteen-letter model meets the criterion. It distinguishes a category whose fine objects merely have native duals from a restriction that preserves their native evaluation perfectly.

Let \(A\) be a complete DVR with uniformizer \(\varpi\), and \(R_N=A[z_N]/(z_N^N-\varpi)\) with its actual \(\mathbf Z/N\)-grading. Take a refinement \(N\mid mN\), let \(R'=R_{mN}\), \(z=z_{mN}\), and \(z_N=z^m\). Let \(F=\operatorname{Res}\) be the actual exact sum of components in degrees divisible by \(m\), regraded to \(R_N\) by dividing weights by \(m\). All modules below are finite graded free, and their arrows and evaluation are genuinely graded-linear. We use CP086-G §§G1–3 and the native tensor restriction in CP093-N on the stated root chart.

## 1. One diagonal test is equivalent to strict root pullback

Let \(M\) have a homogeneous \(R'\)-basis \(e_i\) of degrees \(d_i\). Put \(r_i=(-d_i\bmod m)\), \(s_i=(d_i\bmod m)\) with representatives between \(0\) and \(m-1\). Directly using the graded free decomposition of \(R'\) over \(R_N\), bases of \(FM\) and \(F(M^\vee)\) over \(R_N\) are
\[
                           z^{r_i}e_i,\qquad z^{s_i}e_i^\vee .
\]
Thus the comparison obtained by restricting the **actual** fine evaluation,
\[
                 \eta_M:F(M^\vee)\longrightarrow(FM)^\vee ,
\]
is diagonal with arrow entries \(z^{r_i+s_i}\), hence \(1\) if \(m\mid d_i\) and \(z_N\) otherwise. Its cokernel is exactly \((R_N/(z_N))^{k}\) as an ungraded module, where \(k=\#\{i:m\nmid d_i\}\); the individual loss coordinates have the actual induced degrees. In particular:
\[
 \eta_M\text{ is perfect}
 \ \Longleftrightarrow\
 m\mid d_i\text{ for every }i
 \ \Longleftrightarrow\
      R'\otimes_{R_N}FM\xrightarrow{\ \text{multiplication}\ }M
      \text{ is an isomorphism}.                                      \tag{1}
\]
For the last equivalence the indicated canonical map has diagonal entries \(z^{r_i}\). This also proves that the criterion is independent of basis. Equivalently, every grade of \(M/zM\) lies on the inherited grid. The same positivity is the obstruction to an inherited coevaluation satisfying the two duality identities with this very evaluation. Replacing the fine dual by a differently chosen coarse dual, or rescaling the evaluation, is not the stated compatibility.

On objects satisfying (1), any genuine grading-preserving arrow descends: in inherited homogeneous bases its coefficients all have degrees divisible by \(m\), precisely the \(R_N\) coefficients in \(R'\). Thus if a finite marked diagram meets the test on its actual objects, the **entire** diagram is strict pullback, by canonical identifications. It has exactly the old normalized base-DVR raw, primitive and relative profiles by flat pullback. Frobenius or extra arithmetic structure is covered only when its displayed arrows are genuinely in this category; no such realization is assumed here.

**A single common ambient can suffice.** A primitive graded mark \(S\subset M\) (torsion-free quotient) has \(S/zS\hookrightarrow M/zM\) by freeness of \(M/S\). If the common ambient \(M\) passes (1), then every such mark also passes it. This applies to primitive chains, restrictions and saturated marked outputs formed inside common on-grid ambients; finite direct sums, actual tensors and duals of these ambients are again on-grid. At each refining prime it is therefore enough to impose perfect inherited dual evaluation on the common actual ambient and any additional ambients not obtained this way. In a strictly dual-compatible tower no generation of native prime tail can be hidden in these operations. This is a local-to-diagram criterion, not a proof of the required common mixed alphabet ranks or of exact evaluation for the actual global comparison sought in the master plan.

## 2. Quantitative price bound from the explicit dual defects

For a fine lattice \(M\) let \(\widetilde M\) be the image of \(R'\otimes FM\). Write \(k_M\) for the defect rank in (1). From the same basis
\[
           \ell_{R'}(M/\widetilde M)=\sum_i r_i\le(m-1)k_M.             \tag{2}
\]
Thus the one-step change in its normalized lattice scale is bounded by \((1-1/m)k_M/N\). The coarse dual comparison itself has normalized \(A\)-length exactly \(k_M/N\).

For a marked pair \(A_0:D\to V,\ P_0:D\to W\), the \(\widetilde{\ }\) lattices give the strict pullback of its restricted old diagram. Compare to the fine actual one. The bordered image \(C\), actual primitive output \(M_{\rm prim}\), and projected image \(\pi C\) are nested between the two diagrams, with each enlargement length at most \(\ell_{R'}(D/\widetilde D)\): images and kernel-image quotients are obtained from \(D/\widetilde D\), using intersection with the common generic constraint kernel for the primitive one. The bordered saturation \(L\) enlarges by at most \(\ell_{R'}(V/\widetilde V)+\ell_{R'}(W/\widetilde W)\), by intersection with the fixed rational span; the same bound holds for \(E=\pi L\) by projection. The saturated primitive output \(Z\) enlarges by at most \(\ell_{R'}(W/\widetilde W)\). These statements are inclusions of the actual lattices at the marked coordinates, not only comparisons of determinants.

In any such nested pair of charge lattices \(Y\subset X\), the map \(\widetilde X/\widetilde Y\to X/Y\) has kernel length at most \(\ell(Y/\widetilde Y)\) and cokernel length at most \(\ell(X/\widetilde X)\). Its image is a quotient of the old and subgroup of the new module. The base-DVR Smith count of a subgroup or quotient is at most that of its ambient module at each layer. Therefore
\[
 \sum_{h\ge1}\left|\nu^A_h(X/Y)-\nu^A_h(\widetilde X/\widetilde Y)\right|
 \le \ell_{R'}(Y/\widetilde Y)+\ell_{R'}(X/\widetilde X).                \tag{3}
\]
Here \(A\)-length equals \(R'\)-length on finite modules because residue fields agree. Both arrays are in the same refined rank before normalization. Combining (2)–(3) bounds the normalized prime-wise \(\ell^1\) change for the primitive charge by \((1-1/m)(k_D+k_W)/N\), and for the bordered and relative projection charges by \((1-1/m)(k_D+k_V+k_W)/N\). These are per common generic unit before additionally dividing by a chosen common ambient rank. Multiplying by \(\log p\) and summing gives a quantitative sufficient criterion: throughout a tower, summable normalized one-step dual defects of the displayed ambients force weighted-\(\ell^1\) convergence and all-prime tightness of the joint controls. Perfect inherited evaluation makes all those losses zero. The known nested escape is only a counterexample without such a criterion.

**Checks.** The [exact checker](../../computations/native_dual_refinement_rigidity.py) checks the actual restriction basis, degreewise evaluation coefficients, canonical scalar extension Smith arrays, and the defect bound. The rank statements and the implications for all marked diagrams follow from the preceding proofs.
