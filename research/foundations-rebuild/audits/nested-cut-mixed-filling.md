# The two-power filling-column estimate for nested coincident cuts

The [AP-007.34a criterion][criterion] asks for one estimate on the **same** finite list of arbitrarily many \(E^n,E^m\) and empty blocks, with arbitrary relative placements and one family of integral filling columns. The estimate holds exactly if the literal cuts occurring at each shared physical position in the entire list form a chain by inclusion. Distinct cuts at that position may occur, with different ranks or names, as long as they are nested. The test includes all cuts used by the coordinate rows of a single copy of a power itself; an elementary presentation with two incomparable cuts on one of its own positions can fail before any inter-copy overlap. The joint cell calculation below does not require independent placements of the different summands.

For the normalized elementary state \(E=(\bigoplus_i U_i,G_E)\), write \(u_i=r(U_i)\), \(r_E=\sum_i u_i\), and use the exact source constant
\[
 C(E)=\frac{1}{2r_E}
  \inf_{z_i>0}\left[
     \log\frac{\det(G_E+\operatorname{diag} z)}{\det G_E}
                -\sum_i u_i \log z_i\right].
\]
The covariance \(G\) of the mixed list is block diagonal, but filling columns can couple its blocks arbitrarily. For any one sequence of integral \(v_j\) with positive weights \(a_j\) and
\(\sum_j a_j^2v_jv_j^\mathsf T\preceq G\), put \(S_j=S_{j-1}+v_jM\). Let \(d_j\) be the actual rank increment and \(q_j\) the actual sum of log-prime weighted indices from the primitive lift of \(S_{j-1}\) plus the integral column to the primitive lift of \(S_j\). With \(L(G)=\tfrac12\log\det G\), the estimate in this class is
\[
 \sum_j(q_j+d_j\log a_j)\le L(G)+r_n nC(E)+r_m mC(E).
\]
Here \(r_n,r_m\) are the total ranks of the two kinds of blocks, including multiplicities. Empty blocks add their \(L\) term but no rank. Thus \(e_n=0,\ g_n=mC(E)\) works with the prescribed \(n\ll m\ll n^2\). The restriction is on the physical cut collisions, not on \(G_E\), the filling columns, or the number of copies.

## Exact common cells, including at a finite cap

At each actual position take the union of all its distinct cut levels in the full list and complete the chain by \(0=U_0\subseteq\cdots\subseteq U_s=M\). Give its categorical band \(i\) weight \(r(U_i)-r(U_{i-1})\). Different **actual positions** are independent in this cell bookkeeping. An occurrence of \(U_j\) is active if \(i\le j\), so any further nested levels inserted by other copies only subdivide its band and do not change its marginal. In each Cartesian cell the coefficient subspace of the initial mixed list is the literal span of the active raw coordinate rows. During filling define \(F_j(\omega)=F_{j-1}(\omega)+\mathbf Q v_j\) in **every** cell with the same \(v_j\).

The extension of the [two-level cell lemma][cells] follows directly from the [primitive product identities][products], also for finite caps. At the last position, a decreasing family of coefficient systems on the other positions, \(A_1\supseteq\cdots\supseteq A_s\), gives the sum of \(A_i\boxtimes U_i\). When adding the next summand its intersection with the preceding sum is exactly \(A_{i+1}\boxtimes U_i\): the preceding sum lies inside the \(U_i\) cylinder and contains that smaller product. The separate support membership test gives the reverse inclusion; it is not reduction of a general intersection. The same proof applies with actual \((\Lambda_p U_i)_h\) and arbitrary capped coefficient modules \(A_i\). Modularity and the product-length rule give the weighted sum of the coefficient lengths with weights \(r(U_i)-r(U_{i-1})\). Iterate over positions. This gives both the rank formula and the ordinary coefficient length formula at each prime power on one common cell law.

For primitive ordinary coefficient lifts use their reductions at depth \(h\) in this formula. Their total cell length is \(h\) times the expected coefficient rank and their image lies in the actual primitive lift. Equality of length identifies the reduction with that lift in the paper’s completed finite sort (zero distance), not as simultaneous literal equality in every raw finite predecessor. Integer images use the same formula on the imaged coefficient modules, not on separately saturated images; taking each index by subtracting the finite length from \(h\) times the corresponding rank gives the expected ordinary index, by the source's depth limit. Applied to the actual extended relation \(S_{j-1}\oplus M\) and the matrix \([I\ v_j]\), this says exactly that \(q_j\) is the expected ordinary index of adjoining the one actual column. Likewise \(d_j\) is the expected rank jump. No filling columns or estimates are selected separately by cell or prime.

## The same greedy determinant controls both powers

In one ordinary coefficient cell let \(I\) be the set of initially active rows. Traverse the actual columns in order, and keep a column only when its class outside the previous span is nonzero. A rejected integral column is already in the primitive lattice of that span and has zero index and rank increment. An accepted column increases rank by one. Its new primitive index, multiplied by the preceding accumulated index, is exactly the index in the new primitive lattice of the span of the initially active basis rows and the accepted columns. This is the index chain for the two direct sums with the same new rank-one column. At the end the accepted columns projected to \(I^c\) form a square basis. With the weights \(a_j\) on their actual columns, the sum of the cell's log indices and log weights is
\[
 \log\left|\det V_{I^c}\right|
   \le \frac12\log\det G_{I^c,I^c}.
\]
The inequality follows by restricting the one global covariance bound to those rows and dropping the other columns. Empty complementary matrices have determinant one. Since the actual list is filled, every cell of positive weight is full at the end by the rank formula.

By Jacobi's complementary-minor identity the expected last bound is
\[
  L(G)+\frac12 E\log\det (G^{-1})_{I,I}.
\]
Block diagonal \(G\) splits this last term across summands, even though their cells may be correlated. In a block \(E^k\), its positions within the power are disjoint, so its active set is the Cartesian product of independent copies of the active set \(I_E\) of one elementary state. The principal submatrix of \((G_E^{-1})^{\otimes k}\) on this product is the tensor product of its principal submatrices. Thus its expected log determinant is
\[
 k r_E^{\,k-1} \,E\log\det (G_E^{-1})_{I_E,I_E},
\]
with zero when an empty factor makes the selected matrix empty. This is an expectation within one block; it does not assume independence between different overlapping blocks.

For any \(z_i>0\), the principal-minor expansion and the log-sum inequality give
\[
 \log\frac{\det(G_E+\operatorname{diag}z)}{\det G_E}
 \ge E\log\det(G_E^{-1})_{I_E,I_E}
     +\sum_i u_i\log z_i+H(I_E).
\]
Indeed the determinant sum includes \( \det(G_E^{-1})_{I,I}\prod_{i\in I}z_i\) for each \(I\), and use the actual probability law of \(I_E\). Take the infimum in \(z\) and discard the nonnegative entropy term. Each \(E^k\) now contributes at most \(k r_E^k C(E)\), all for the original one list and actual columns. Normalization \(G_E\preceq I\) ensures \(C(E)\ge0\). This proves the claimed exact bound.

An [exact finite check][checker] uses an overlapping list containing $E$, $E^2$, and an empty row, with all thirteen filling columns coupling the blocks. It tests all nine common nested band cells against the same global covariance bound, including nonzero prime indices. The ordinary rank mean is 7 and the log-index mean is \(6\log2\) in that fixture. The proof above is independent of it.

The nested hypothesis cannot simply be dropped from this proof. Already three distinct rank-one lines in an ordinary rank-two plane have equal relative rank \(1/2\) and pairwise zero intersection. A Boolean cell model with a separate activation event of mass \(1/2\) for each line and exact intersections is then impossible. This is a failure of that common cell description for incomparable cuts, **not** a counterexample to the mixed estimate itself. For any restricted generated geometry that meets the other AP-007.34a hypotheses and guarantees these chains for every permitted elementary state and placement, its stated sufficiency criterion now gives the exact product law on independent products in that restricted geometry. The unqualified estimate and the full real product law of the original system remain open.

[criterion]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/032b80960d267270d92991f4913d62f539ef9691/research/foundations-rebuild/print/powers-of-one-elementary-system.tex#L134-L223
[cells]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/032b80960d267270d92991f4913d62f539ef9691/research/foundations-rebuild/print/powers-of-one-elementary-system.tex#L377-L433
[products]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/032b80960d267270d92991f4913d62f539ef9691/research/foundations-rebuild/primitive-products-at-every-depth.md#1-statement
[checker]: ../../computations/support/nested-cut-mixed-filling.js
