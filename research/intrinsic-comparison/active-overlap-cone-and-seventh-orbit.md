# The exact old-grade overlap cone for active nonlinear ports

This follows the [286-mark chart and six active orbit families](three-more-active-orbits-and-comparable-angle.md). It concerns the same rank-four signed private factor, no change of old words or root repair. An overlap is measured on the **old actual packet sectors**, not on an output distribution obtained by relabeling them.

## 1. A sharp three-moment envelope

Use plus counts \((a,b)\) in the two physical pairs. The graph of all actual upward grade steps on these nine word sectors has five connected components: the old doubly-bottom corner \(O=\{(0,0)\}\), the actual double-middle sector \(M=\{(1,1)\}\), the two low clusters \(L_A=\{(1,0),(2,0)\}\), \(L_B=\{(0,1),(0,2)\}\), and the high cluster \(H=\{(1,2),(2,1),(2,2)\}\). Their exact density weights are \(1/16,4/16,3/16,3/16,5/16\). The isometry of the registered packet decomposition is not assumed to follow from this word graph: the graph only lists where the actual packet arrows run, and constant amplitude on each component is a sufficient way to respect all those exact arrows.

Let \(c\) be a nonnegative private amplitude constant on these five components, with unit squared norm in the old word measure. Put
\[
 c_M=2{\bf1}_M,\quad c_O=4{\bf1}_O,\qquad
 d=\langle c,c_M\rangle,\quad o=\langle c,c_O\rangle,\quad m=\mathbb E c.
\]
Then the exact feasible \((d,o,m)\) are
\[
 \begin{gathered}
   d,o\ge0,\quad d^2+o^2\le1,\qquad w=m-d/2-o/4,\\
     \sqrt{3/16}\sqrt{1-d^2-o^2}
       \ \le w\le\
     \sqrt{11/16}\sqrt{1-d^2-o^2}.
 \end{gathered}
\tag{1}
\]
To see this, expand \(c\) in the five normalized indicators. Its first two coefficients are \(d,o\); the remaining three are a vector in the nonnegative octant of the sphere of radius \(\sqrt{1-d^2-o^2}\). The functional \(w\) has weights \(\sqrt3/4,\sqrt3/4,\sqrt5/4\). Its minimum is the smallest weight times the radius (the nonnegative \(\ell^1\) norm is at least the \(\ell^2\) norm), and maximum is the Euclidean weight norm times the radius. Unit indicator and parallel vector attain both. The positive-octant sphere is connected (and the radius-zero case is immediate), so the entire interval is attained. This is a sharp envelope in this explicit five-component class, not a lower bound for finer fill-dependent amplitudes.

All six old active amplitudes are \(1,c_M,c_O,c_M,\lambda c_M+\sqrt{1-\lambda^2}c_O,1\), in the order \(Y,Z,T,U_4,U_5,U_6\), with their respective known scalar coefficients. Hence their overlaps with any new amplitude in this class are determined exactly by \((d,o,m)\). The additional possible covariance against the old reveal-five antisymmetric fill is one ordinary Euclidean coefficient \(E\): if its norm is \(h_T\), an exact scalar fill achieving \(E\) costs at least \(E^2/h_T^2\), with equality by taking the multiple of that normalized sign mode. Orthogonal centered Walsh modes can spend remaining norm without affecting old comparisons. Within this class, therefore, the row-table equations for the six older orbit families reduce to three sector moments and a usual fill correlation, rather than a search over arbitrary grades.

This separates a genuinely infeasible comparable candidate from an unsolved phase. For instance, suppose that a new repeated private-ray mark has prescribed centered word grade \(L=J_A+(H/2-1)J_B\), entropy \(H=7/2-(7/16)\log_2 7\), and has the physical comparable test that the old reveal-five \(T\) is coarser. Its actual comparison against the word part of \(T\) would be \(H H_T/4\), so the required hidden covariance is \(\Delta=H_T(1-H/4)\). The hidden budget of the candidate is at most \(H-2<0.28\), whereas Cauchy requires at least \(\Delta^2/(H_T-H_T^2/4)>0.48\). These strict bounds follow already from \(1.62<H_T<1.63\) and \(H<2.28\) by integer logarithm bounds. No relocation of its private amplitude or correlation with the old antisymmetric fill removes this budget obstruction with those literal moments. In contrast a symmetric center \((H/4)J\) has a substantially larger hidden budget; one cannot transfer the obstruction to it solely from having the same two chart pictures or purported detector phase.

## 2. A seventh active orbit on the same rank-four register

Here is a new reveal-six family, different from the earlier **individually invariant** reveal-six partition that was not added to the chosen 286 base. At a local actual \(A\)-form \(\xi\), reveal precisely the following six words: \(A=B=++\); the three words with \(A\) equal to the other \(\xi\)-positive word and \(B\ne++\); and the two words with \(\xi\)-negative \(A\) and \(B=++\). Merge all other ten. The base physical key is \(0111123451116111\) and the entropy is \(H_0=27/8-(5/8)\log_2 5\). Include its genuine ray orbit and the exchanged \(B\) arm.

The exact table rows against the old complete 286 require equality of the new private overlaps against \(Y,Z\) (that is, \(m=d\)) and a zero total offset \(2E+W=0\) on the relevant reveal-five comparisons, where \(E\) is the old antisymmetric fill correlation and \(W\) its private bottom overlap, including their scale factors. They also equate the within-arm and cross-arm new comparisons. Take \(o=E=0\) and
\[
              c_7=\sqrt{3/7}\,c_M+(2/\sqrt7)\,(4/\sqrt3){\bf1}_{L_A}.
\]
It has norm one, and its mean is \(\sqrt{3/7}=d\). The formula stays exact with the transported low cluster on the other arm. Let \(N=H_0-H_0^2/4\). Take a fresh antisymmetric unit Walsh mode of the **existing old fill**, the normalized difference of \(F_{01}F_{02}F_{13}\) and its exchanged \(F_{23}F_{02}F_{13}\), so there is no correlation with the old reveal-five antisymmetric fill. Define the actual grades with the same rank-four private ray plane:
\[
 X^A_{7,\xi}=(H_0/4)J+\sqrt{N/3}\,\eta_7^-+
                       \sqrt{2N/3}\,c_7\chi_{A,\xi},
 \qquad X^B_{7,\xi}\text{ exchanged}.
\]
Both private supports are complete old packet-components, so active physical shears preserve every cutoff, as does each old physical ray port. The preserved private rays and shifted private-port support are exactly those already classified on the rank-four arm. In particular on the physical double-middle the grade is scalar in old physical ports, with the old typed private ray on its active plane and with the full other plane unchanged. There is no new coefficient or fill register.

Same-arm different-ray and cross-arm comparisons are both \(H_0^2/4-N/3\), since the former gets \(N/3-2N/3\) from its fill and private terms and the latter gets \(-N/3\) from its exchanged fill. The exact [seventh orbit checker](../../computations/check_seventh_active_overlap_cone.py) uses the complete 286 tables and checks 59 new table classes and six comparable occurrences (the full old joint, one per new flag), with no conflicts or independent nontrivial pairs. Some other flags with the same physical entropy in a different, unchosen catalogue do not thereby belong to this extension. The result is **292 chart marks, 87 common, and 54 universally stable under the old physical ports**, on the same minimal rank-four register. The corresponding fixed private-chart-compatible count is 40; universal physical *and* universal private remains 12 by the actual private matrix-unit algebra.

## 3. An overlap-saturation obstruction from the complete existing table

A tempting further partition on the four-by-four word square, in order \(++,+-,-+,--\) on each block, has key \(0123044450006000\). Its entropy \(H_8=2+p/2\) and its output marginal agree with the old sixth active orbit \(U_6\), but the partitions differ. Looking only at reveal-five, its comparable table could be met with a private/fill overlap within the budget of its symmetric center, as opposed to the asymmetric obstruction in §1. The **whole existing diagram** independently excludes it in the word-score/old-invisible-mode family.

Let \(R\) denote an actual proposed flag for the base candidate, with nondecreasing word sector part and centered invisible private/fill terms. Write \(x=\langle R,B_i\rangle\) for either \(A\)-bit and \(y\) for either \(B\)-bit. The comparable full joint gives \(2x+2y=H_8\). The complete physical tables of this candidate against two old positive splits, oriented on site 2 against site 0 and site 2 against site 3, are isomorphic. Their score comparison values in the stated family are \(\tfrac12x+y\) and \(\tfrac32 y\), since the respective old incidence residuals are invisible in this family. Thus \(x=y=H_8/4\). This last deduction uses the grade family; it must not be inferred for an arbitrary flag coupling to the old incidence residual.

The actual table of **candidate against \(Z^A_{\xi}\) with its base ray** is the same as the actual table of \(U_6^A{}_{\xi}\) against \(Y^A_\xi\) with that base ray. All these are old fixed labels in the comparison. The required centered covariance after subtracting sector-scalar literal joint parts is therefore exactly \(\sigma_6\sigma_Y\), with \(\sigma_6^2=H_8-H_8^2/4\). This is the **full** product of available norms: subtracting \((H_8/4)J\) from \(R\) gives squared norm precisely \(\sigma_6^2\), and subtracting the base joint part from \(Z\) leaves \(\sigma_Y c_M\chi_{A,\xi}\) of squared norm \(\sigma_Y^2\). These subtractions are actual grade shifts per preserved corner/middle sector, not differences of unrelated rank flags. Equality in the paired-grid Cauchy bound forces the actual normalized residual flag to be \(c_M\chi_{A,\xi}\) (distance zero in the rank-filtration metric). In particular there is no further invisible-fill or bottom-support budget, even if permitted in the ansatz.

But the actual old reveal-five \(T\) on the same base ray is physically coarser than this candidate. Its required comparison must be \(H_T\). The forced residual is orthogonal to the old \(T\) private term (disjoint \(M,O\)) and to its antisymmetric fill. The only possible comparison is then \(H_8H_T/4<H_T\), a contradiction. Both table aliases and comparability used here are explicitly checked in the [same certificate](../../computations/check_seventh_active_overlap_cone.py). This is a true table obstruction in the full 286/292 base, not an obstruction predicted from a partial catalogue or a numerical optimization. If the two literal moments can be pinned in another realization, the same residual equality rules it out directly; without that pin this proof does not claim that arbitrary register-dependent flags are excluded.
