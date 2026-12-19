# Recovering the two physical alphabets from the seventh moving orbit

**Scope.** In the [CP-349 chart of 292 marks](active-overlap-cone-and-seventh-orbit.md), the seventh moving orbit comprises six actual reveal-six word partitions. As an unlabelled family, these allow ten times as many word permutations as the physical alphabet group. One old typed observation suffices to recover the physical group. On the split integral word algebra, the six indicators recover the distinguished common word in degree three, and the degree-one and degree-two obstructions at 2 are sharp. These statements concern physical partitions and diagonal projectors, not all automorphisms of the filtered 292-mark lattice or its private and metric data.

## The six marks encode the edges of a complete graph

Write the two four-letter alphabets as \(0,1,2,3\), with \(0=++\) and each nonzero letter indexed by the unique pure test on whose positive pair it lies with \(0\). Label the six observations \(A_1,A_2,A_3,B_1,B_2,B_3\). The actual CP-349 base partition has key \(0111123451116111\) in the physical word order. It retains six singleton blocks and merges the other ten words. The six singleton words of \(A_i\) form the set
\[
 E_{A_i}=\{(0,0)\}\cup\{(i,j):j\ne0\}\cup\{(k,0):k\ne0,i\};
 \qquad E_{B_i}=\{(b,a):(a,b)\in E_{A_i}\}.
\]
The support set determines the corresponding partition up to relabelling its outputs.

The distinguished word \(o=(0,0)\) belongs to all six sets. A word \((i,j)\) with \(i,j\ne0\) belongs exactly to \(A_i,B_j\). A word \((i,0)\) belongs to the two \(A\)-labels other than \(A_i\), and \((0,j)\) to the two \(B\)-labels other than \(B_j\). Thus the other fifteen words are in bijection with the edges on the six labels: their two membership labels are the two endpoints. Every permutation of the six labels lifts to a unique word permutation preserving the six partitions as a family, and every such word permutation arises this way. The group is \(S_6\), of order 720.

## What one old observation distinguishes

The origin fibre of the old first-coordinate observation \(J_A\) consists of \(o\) and the three edges of the \(B\)-triangle. The origin fibre of \(J_B\) likewise gives the \(A\)-triangle. Requiring a chosen origin fibre to land on **either** old origin fibre recovers the partition of the six vertices into two triples, up to exchange. Conversely, every permutation preserving that bipartition is an actual independent physical relabelling of the two three-ray alphabets or its block exchange. The subgroup is \((S_3\times S_3)\rtimes C_2\), of order 72. Requiring the full chosen coordinate projection to land on either coordinate projection gives the same subgroup, since it must carry the intrinsic origin to the origin and hence map the corresponding origin fibre. If instead the chosen origin fibre must be **fixed** as a subset, exchange is prohibited and the subgroup has order 36.

There is also a test using just one old [reveal-five mark](second-active-orbit-and-private-port-boundary.md#3-reveal-five-an-exact-table-obstruction-and-its-antisymmetric-fill-cure). For \(T^A_i\), its exposed words are \((0,j)\) for \(j\ne0\) and \((k,0)\) for \(k\ne0,i\). In the edge notation they form the complete \(B\)-triangle and the two-edge \(A\)-star at \(A_i\). The unique triangle recovers the two arms. Consequently allowing one selected reveal-five mark to land on **any** of its six old orbit marks again gives exactly 72 permutations. Fixing the chosen mark as a partition preserves the two triples and must also fix its star centre; it allows \(2!\,3!=12\) permutations.

The extra constraint is on a subset of the original words, not only its marginal statistics. Two distinct reveal-six sets intersect in exactly two words. Each reveal-six set has the same unordered numbers \(1,1,1,3\) of singleton words in the four fibres of either old coordinate projection. Those counts determine the full pairwise contingency table up to independent output relabelling, since all revealed outputs are singletons and the merged block supplies the complementary column counts. Thus these anonymous pairwise tables **checked individually** exclude none of the 648 nonphysical permutations of the reveal-six family. This does not claim invariance of a jointly labelled array that records which fibre or which word supplied each entry.

## Integral reconstruction and loss of labels

Let \(R\) be a nonzero commutative unital ring, \(e_i\in R^{16}\) the six support idempotents, and \(\delta_o\) the indicator of \(o\). Let \(L_d\) be the \(R\)-span of the squarefree monomials in the \(e_i\) of degree at most \(d\), including the constant. Then
\[
 \{s\in R:s\delta_o\in L_1\}=4R,\qquad
 \{s\in R:s\delta_o\in L_2\}=2R,\qquad
 \{s\in R:s\delta_o\in L_3\}=R.
\]
Indeed, a linear expression \(c+\sum_i a_i e_i\) vanishes on all fifteen edge words exactly when \(c+a_i+a_j=0\) for each pair. Subtracting these equations gives \(a_i=t\) for all \(i\) and \(c=-2t\); the value at \(o\) is \(4t\). At degree two the edge equations determine the quadratic coefficients \(b_{ij}=-c-a_i-a_j\). The value at \(o\) is then \(-14c-4\sum_i a_i\), whose possible values are exactly \(2R\). Any product of three distinct \(e_i\) is precisely \(\delta_o\). Also \(e_i e_j=\delta_o+\delta_{\{i,j\}}\), where \(\delta_{\{i,j\}}\) is the individual edge indicator, so degree three spans the whole word algebra.

More precisely the **unmarked** degree-two submodule is
\[
             L_2=\left\{f\in R^{16}:\sum_{w} f(w)\in2R\right\}.
\]
The fifteen quadratics \(e_i e_j\) already span arbitrary edge values, with the origin equal to the sum of those values. Any residual supported only at the origin must be in \(2R\delta_o\), and conversely every such residual is obtainable. Since the difference and the sum of the two contributions agree modulo \(2R\), this proves the formula. Thus the submodule \(L_2\) by itself, forgetting the six named generators, is invariant under **all** sixteen-word permutations. At every odd prime-power depth \(L_2\) is the full word algebra; the origin alone is already recoverable in degree one there. At dyadic depth \(n\), the line supported only at \(o\) is recovered precisely to \(4R\) and \(2R\) in degrees one and two, for \(R=\mathbb Z/2^n\), including \(n=1,2\). The typed origin fibre supplies the missing bipartition even at 2 because distinct word-subset idempotents differ by a unit at some word over any nonzero base.

On the split free word basis, a linear automorphism conjugating each of the six named support projectors to a specified permuted one must also conjugate their cubic and quadratic expressions. Hence it maps each rank-one coordinate projector to its uniquely specified counterpart. Such a lift is a word permutation followed by one scalar unit on each coordinate. This fixes a single permutation of the six projectors; it makes no classification claim about relabellings varying over disconnected bases.

**Verification.** The [exact checker](../../computations/check_reveal_six_hidden_symmetry.py) reconstructs the six supports from the literal CP-349 key, checks all 720 lifts and the old observation stabilizers against physical relabellings, and verifies the anonymous pair counts. The integer evaluation matrices have nonzero Smith factors \(1^6,4\) in degree one; \(1^{15},2\) in degree two; and \(1^{16}\) in degree three. The checker verifies these factors and the explicit generators of the degree-two submodule.
