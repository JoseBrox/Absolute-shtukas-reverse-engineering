# Exterior deletion with one parity bit per cloud edge

A finite-array companion to [Persistent’s AP-007.34i, §11](../print/realizing-equations-on-a-wire-register.tex#L533-L573). Put the register pairs \((i,c)\) in site-then-color order. Write \(M=B^t\otimes I_D\), with consistent row and register orders. For a retained set \(A\) and a hub \(k\)-wedge \(J\), the completed tensor \(Y^{[k]}(A;J)\) appends the \(k\) hub unit columns to the ordinary columns selected by \(A\), in the respective induced orders. The register is supplied: at site \(i\) its selection is \(T_i\), and its hub index is the exterior basis vector on \(T=\bigcup_i\{i\}\times T_i\), where \(|T|=k\).

From \(F\) and this marked register, test \(T_i\subseteq S_i\) locally, retain \(A_i=S_i\setminus T_i\), and erase the marked cloud tags. The determinant sign is corrected by
\[
 (-1)^{\sum_i \#\{(c,d)\in T_i\times A_i:d>c\}
                 +\sum_{i<j}|T_i|\,|A_j|}.
\]
Indeed the exponent counts exactly the moves of a marked column past a retained column. The first term is local. For the second, pass only the suffix parity \(\sum_{j>i}|A_j|\pmod2\) from right to left along consecutive cloud sites. The communication cost is at most \((\log 2)\sum_i \operatorname{dist}(x_i,x_{i+1})\), independent of \(k\) and \(D\). It is \(O(w_n)\) on the scaled cloud of the paper. Each supplied marked wire score cancels the score of its removed column, exactly as for one mark.

For a fixed output wedge \(T\), the resulting value at \(A\) is the corresponding coefficient of \((\bigwedge^k M)Y^{[k]}\). Cauchy–Binet and determinant multilinearity give
\[
 \sum_J \det M_{T,J}\,\det[\mathcal A(A),e_J]
   =\det[\mathcal A(A),(v_i\otimes e_c)_{(i,c)\in T}].
\]
The right-hand side is the reordering of the original determinant with precisely the sign above. A repeated pair in the marked list or between it and \(A\) gives zero by alternation. A noncanonical order on a supplied wedge must carry its own exterior sign; a common row basis permutation is fixed once. The result retains zeros as well as nonzero entries.

For example, with two colors and two independent site coefficients, take both site subsets equal to \(\{1,2\}\) and mark color 2 at the first site and color 1 at the second. There is one inversion within a site and one across sites, so dropping the suffix term reverses the sign. A reciprocal exact determinant replay checked 3,500 cases including zero entries, deliberately repeated pairs, and the empty and full exterior degrees.

This supplies a local map on already supplied exterior registers only. It does not construct those registers for free, control their centered determinant cost, or establish an arithmetic inequality or a map on original prime caps.
