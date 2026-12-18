# A certified parity-carry gap for every parity choice on the fixed literal star

## Result

Keep the 12800-row literal-bit three-edge star with its exact residual ledger, all original bit and split marks, and arbitrary duplication of the lattice or its unchanged scalar filler. Suppose the three new \(P_e\) realize the standalone parity comparisons used in the [90-mark construction](literal-star-standalone-parity.md). In particular each has variance 1, pairs as 1 with the joint of its tested bits, pairs as 0 with each individual tested bit, and by native independence pairs as 0 with \(B_x,B_e,C_e^+,C_e^-\).

For **any** such parity flags, the two physical equal-table pairs
\[
 (C_y^+*P_y,\,C_z^+*P_z),\qquad
 (C_w^+*B_z,\,C_w^+*P_w)
\]
have covariances at most \(1033/800\) and exactly \(3/2\) respectively. The gap is at least \(167/800>0\). The upper value \(1033/800\) is attained for the first pair in the residual-permutation class while satisfying the specific per-parity conditions used below. That attainment is for the isolated pair, not a check of every other standalone comparison. The incompatibility follows for the full list because it uses only necessary standalone conditions.

This is a theorem about the **fixed older star**, with the discrete residual distribution below. A redesigned star or nonfixed old marks are not excluded, and the lower bound need not persist for another residual distribution.

## 1. The standalone conditions force the necessary structure

By the general cut rigidity for literal parity comparisons, \(P_e\) is two-level: grade \(+1\) on its full ++ fibre plus the graph of an invertible map \(T_e:M_1\longrightarrow M_2\) between the tested parity-middle coordinate spaces, and grade \(-1\) on the remainder. This statement is over the field, sufficient for a covariance obstruction; it allows arbitrary primitive integral choices.

Identify \(M_1,M_2\) by the fixed word-index labels. On both spaces \(C_e^\pm\) is the diagonal score \(f^\pm=x+e/2\pm D_e\). No exceptional triad is in either space. For **each** upper cut of \(C_e^\pm\), the intersection with the parity graph has dimension at most the dimension of the corresponding first-space cut, by injective projection. The canonical graph \(T_e=I\) attains every maximum. Outside the graph middle the parity grade is fixed, so the new paired covariance cannot exceed the canonical one, which is zero. The required equality and positive grade jumps force each rank maximum. Consequently \(T_e\) preserves every \(f^+\) and \(f^-\) upper cut. Applying the same argument to \(B_x,B_e\) shows that \(T_e\) preserves their upper halves. No preserving of their literal lower complements has been used.

On the parity-middle spaces let \(g_e\) act by the identity on \(M_1\) and by \(T_e\) on \(M_2\); let it be the identity outside these spaces. It takes the canonical parity to \(P_e\) and preserves \(C_e^\pm\). Thus \(C_e^\pm*P_e\) is the transported actual convolution, with the grades of \(f^\pm+P_e\) in the transported canonical basis. For the same-edge right comparison above, \(B_z\) is constant on \(M_2\) for \(e=w\), so \(g_w\) also preserves the old \(C_w^+*B_z\) flag. The pairing is accordingly the canonical \(3/2\).

## 2. Two common degenerations for the distinct-edge pair

First apply the physical plus-count scaling by \(s^m\) on each physical word (identity on isolated active triads). A graph entry crossing \(x\) or \(e\) must increase at least one of these signs and decrease neither, hence has positive valuation under the scaling. Both parity maps simultaneously specialize to their diagonal blocks in \(x,e\); these remain invertible. Their original two split-flag preservation properties imply that each remaining block preserves \(D_e\)-levels, because at fixed \(x,e\), \(f^\pm\) are opposite orders of \(D_e\). This does not impose restrictions on its mixing of the other \(D\)'s. By rank semicontinuity, dimensions of all pairwise cut intersections can only rise under the common specialization, hence the original pair covariance is at most the specialized one.

Fix \(x\) and one of the two middle outer Hamming levels (one or two outer plus signs). There are three vertices. The two parity graph links have distinct supports and connect to a common vertex; call its index space \(V\). A coordinate change on each of the other two vertices makes both graph links the identity on \(V\). On the common vertex \(D_y,D_z\) are still diagonal. For the \(y\)-carry its two middle grading pieces now both have the central \(D_y\) grades, because \(T_y\) preserves \(D_y\). The potentially non-coordinate piece is its free-vertex \(D_y\) filtration, transported through \(T_z\); it is a direct sum over \(D_z\)-grades, with the original conditional multiplicities. The corresponding statement for the \(z\)-carry exchanges \(y,z\).

Apply a common diagonal one-parameter torus with sufficiently separated weights on \(V\), acting equally at all three vertices. It fixes the identity graph links and the two central diagonal gradings. Each free-vertex transported filtration specializes to a coordinate filtration, retaining the conditional multiplicities over the other central residual grading. For instance, choose integer weights with distinct subset sums; each exterior-power coordinate subspace specializes by its unique lowest-weight nonzero Plücker coordinate, simultaneously for the finitely many cuts. Each flag is always a direct sum within the other \(D\)-grading and preserves those block dimensions at the limit. As before, both filter dimensions are fixed and pair covariance can only rise. Thus it is enough to bound the residual permutation class, although the original graph maps were arbitrary.

## 3. Exact finite optimization

Write \(a,b\) for the common vertex \(D_y,D_z\) grades, and \(c,d\) for the surviving free-vertex \(D_y,D_z\) grades. All lie in \(\{-1,0,1\}\). Each of the three pair distributions \((a,b),(c,b),(a,d)\) has counts out of 800
\[
 \begin{pmatrix}2&32&34\\32&600&32\\34&32&2\end{pmatrix}
\]
in the order \(-1,0,1\). Indeed each coordinate difference has 32 rows per sign, every cube sign occurs once, and the other 600 indices are zero on these middle Hamming levels. Exceptional \(D=\pm2\) targets are in the isolated all-plus word and never enter this calculation.

At the two-plus Hamming level and after subtracting constant \(x\), take the three \(y\)-scores, scaled by 2, to be \(2a+3,\,2c+1,\,2a-1\) on \((e_2+e_3,e_1,e_2)\). For \(z\) they are \(2b+3,\,2d+1,\,2b-1\) on \((e_1+e_3,e_2,e_1)\). At the one-plus level subtract 2 from every doubled score on both sides. This does not change the *increase* over the canonical comparison, since the two marginals each preserve their means.

For each of 81 possible quadruples, compute the integer cost by sorting both sets of scores and using ranks of all prefix unions to pair grades exactly. The attached integer dual certificate majorizes all 81 costs and has objective \(-4240\) with the stated three marginals; the canonical assignment has objective \(-4768\). A nonnegative integral primal assignment with the prescribed marginals attains \(-4240\). Such an assignment can be realized locally: within each central \(D_z\) level choose the row permutation giving its candidate \(c\)'s, within each \(D_y\) level independently choose the permutation giving \(d\)'s. There is no further consistency required for this isolated pair on a Hamming tree. These maps are unimodular, and their pair inner graph splittings are primitive by the same incidence-tree calculation as in the standalone note.

This is a bound on pair **improvement**. The scores were doubled (factor 4 in the cost), and there are two middle Hamming levels at each of two \(x\)-values, with total lattice rank 12800. Hence the gain is at most
\[
 \frac{4\,[(-4240)-(-4768)]}{4\cdot12800}=\frac{33}{800}.
\]
The isolated extreme words and all exceptional triads are unchanged. Add the gain to the canonical \(5/4\) to get the stated \(1033/800\).

The common degeneration proofs use the elementary identity expressing covariance by a nonnegative weighted sum of intersection ranks plus terms depending only on the two fixed spectra. Thus they also apply when some individual score levels tie. The certified optimization is integer: `python scattering-check/check_parity_residual_permutations.py` needs only the standard library and checks all 81 costs, all dual inequalities, and an attaining integer plan, with no LP solver at verification time.


[Exact checker](../../computations/check_parity_residual_permutations.py).
