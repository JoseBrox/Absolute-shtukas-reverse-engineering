# CP397: identical labelled raw Gram does not identify the fixed receiver’s source point

**G2810.** There are two cofinally agreeing lifts on the existing CP397 raw carrier with exactly the same inherited Gram of the whole labelled sample, not just the same one-view law. Every individual signed raw coefficient multiset is also identical between the lifts. Read through the *fixed original* receiver, their source generic points are still more than \(0.30\) apart. The construction uses an explicitly larger held sublattice on existing old axes; it is not an assertion about the unaugmented receiver section or about a source Gaussian-height witness.

## Literal old coordinates and an orthogonal copy

Let \(S(\kappa,c)=\kappa U+cV_{\rm col}\) be the original integral CP397 section from the [growing-graph replay](../../computations/support/cp397-growing-graph-pairing.js). Expand each tied coordinate in the actual Euclidean 168-axis carrier. The nonzero root tags in the union of the two columns are
\[
 0132,0231,0321;\quad1320;\quad2031,2103;\quad3021,3102,3120,3210
\]
grouped by their starting site. In the [literal embedding](../../computations/support/cp397-orthogonal-seven-local-split.js) a root at those sites has respectively \(4,4,4,3\) physical unit entries: its root, the active forward copies and one reverse copy. Thus the union has \(36\) physical root-and-tied axes and the two free entries \(0123/2/\{0,1\}\), for \(38\) in all. Their actual Gram is
\[
       \begin{pmatrix}19898&-960\\-960&5123047750\end{pmatrix}.
\]
It is computed by the same expanded Euclidean dot, not by treating every compressed root as weight one.

All \(48\) opposite-site free axes have zero rows in the original observer. The expanded holds use only the four free slots \(0123,0132\) at \(2/\{0,1\}\), as in the [common-holds replay](../../computations/support/cp397-common-holds-for-complementary-observers.js). Exclude those and also the two named unit ports \(0213/2/0,3012/1/1\). Take the following \(38\) old free ports: the remaining ones of \(0213,0231,0312,0321\) at \(2/\{0,1\}\); all \(1023,1032,1203,1230,1302,1320\) at \(3/\{0,1\}\); all \(2013,2031,2103,2130,2301,2310\) at \(0/\{0,1\}\); and the remaining ones of \(3012,3021,3102,3120\) at \(1/\{0,1\}\). Assign the \(38\) physical support positions to these disjoint ports in the fixed order of the [exact checker](../../computations/support/cp397-labelled-raw-gram-separation.js). The resulting coordinate copy \(C\) is orthogonal to the original support and invisible to the fixed old receiver and the stated holds. No new axes are used.

On \(S(\mathbb Z^2)\oplus C S(\mathbb Z^2)\) the coordinate swaps of the \(38\) pairs define one fixed integral orthogonal involution \(T\). This rank-four sublattice is split and primitive: use the old integral \((\kappa,c)\) left inverse on the first block after projection to its support, and its copied version on the second. Both summands are held. No assertion is made that arbitrary unsynchronized input in the other original axes remains held under \(T\).

## The same labelled real metric, but different fixed receiver readings

Take the actual two actors \(V=\kappa+ic\) and \(V_n=A_n V\) of [G2790](cp397-projective-cap-discontinuity.md), with positive integral \(A_n\equiv1\bmod(2N)^n\) on every point of the same original signed sample. Write \(x=S(\kappa,c)\). Define
\[
               L_n=x+C(A_nx),\qquad R_n=A_nx+C(x).
\]
They are in the same held raw module and have the same genuine sign rule on the pair of blocks. The actual old receiver still reads the first block and hence gives \(V\) and \(V_n\), respectively. Both lifts converge in the old caps to \(x+C(x)\). At the tested places the two projected receiver image lattices also agree at every depth for any fixed selection of graded columns, by the old local units \(A_n\). The augmented raw lattices are exchanged by \(T\); this is not pointwise equality of their separate marked axes or arbitrary named row images.

Because \(R_n=T L_n\) with the **same** \(T\) for every \(n\), for all sample labels \(\omega,\eta\) and levels \(n,n'\) one has
\[
   \langle R_n(\omega),R_{n'}(\eta)\rangle
       =\langle L_n(\omega),L_{n'}(\eta)\rangle .
\]
In particular every labelled distance and every centered sample Gram computed from these corresponding lists is equal. The physical coefficient permutation also preserves each signed coordinate multiset, including its whole absolute mass when read as an *unlabelled* column. This is stronger than an equality in distribution. It does not include mixed tests against separate fixed receiver-dual vectors: those are not transported by \(T\) and would distinguish the outputs.

The pinned source comparison of G2790 applies to the actual receiver variables unchanged: they have the same old right-local functionals and generic norm, but source distance \(>0.30\) for each fixed marked right profile. Thus the full labelled *intrinsic* real Gram of the enlarged held sample does not select the fixed receiver's generic source point. The raw involution is not a map preserving the independently fixed receiver. There is no contradiction with a reconstruction that retains the receiver rows in the metric, a proof of absolute Gaussian-height equality, or a full common source map.
