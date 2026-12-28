# Elementary crossed readings on one held CHAIN45 overlap

**Absolute Shtukas · Original marked lattices.** Proof by the Astra 6.2 Ultra score-projection worker, independently verified. This is a fixed-observation result on the original tagged chart, not a lower bound for arbitrary synthetic linear measurements.

Use the [previously fixed five marks][held] \(a=e_{95},c=e_{103},b=e_{102},x=v_{11},d=e_{105}\) and the two held charts \(A=\langle a,c,d\rangle\), \(B=\langle b,x,d\rangle\). Use identical copies of the original CHAIN45 frame on the literal auxiliary tags. Keep \(d\) fixed on tag zero. All choices of tags for the other four marks are allowed, but do not change the original name, its source axis, or the canonical prefix. The observer may ask for the signed cross of one specified literal pair among \((a,b),(a,x),(c,b),(c,x)\) at prefix 2. A literal two-mark sum norm carries exactly the same information after subtracting the held unary norms. A whole history of that one pair gives no extra tag relation.

For each fixed placement the canonical prefix sublattice is the copied original one. Between two placements with the same held chart metrics (specified below), swapping each affected original primitive axis between the corresponding tag copies induces a single integral prefix-preserving map. It maps the five literal named marks to their re-tagged copies, fixes \(d\), and gives isometries on the two held quotient charts individually: their only potentially nonzero internal crosses are \(a,c\) and \(b,x\), and the common label \(d\) is orthogonal while live and zero after entry. The integral map commutes with ordinary reduction, not necessarily with the choice of real orthogonal representatives. This is agreement of the held charts under the specified comparison, not equality of fully tagged ordinary image sets under the identity map. Aggregate lengths and old probes are unchanged as in the original five-mark comparison.

## The exact number of fixed pair queries

At prefix 2 all the four one-copy crosses are nonzero. Eight times their matrix (left order \(a,c\), right \(b,x\)) is
\[
  \begin{pmatrix}1&2\\-2&4\end{pmatrix}.
\]
In each slot keep that entry exactly when its two marks occupy the same tag. The held chart metrics say whether \(a,c\) have the same tag and whether \(b,x\) have the same tag, since their one-copy internal crosses are nonzero. They do not reveal the relations between the charts.

- If both pairs are internally together, all four cross entries are simultaneously present or simultaneously absent. One query suffices, and is necessary whenever both placements are possible.
- With at least three tags, one split pair and one together pair give three possibilities: one complete cross row (or column), the other complete one, or zero. Any fixed single pair query leaves two possibilities. Two queries on the split side suffice, so two are sharp.
- With at least three tags and both pairs split, the cross support is a partial matching between the two pairs. All four **fixed** pair queries are necessary in the worst case. For any proposed omitted edge, take the singleton consisting of its opposite edge, and the perfect matching adding the omitted one. Both placements exist on three tags and agree on every other pair query. Four queries trivially suffice. This is a statement about fixed, nonadaptive queries. On exactly three tags an adaptive procedure needs three in the worst case: ask one edge, and, if absent, the other in the same row. A positive answer leaves only the opposite edge to check. If both are absent, the other row contains exactly one edge, so one more query suffices. After any initial negative answer, there are three possible determinant classes (either singleton row, or the matching avoiding that edge), so one subsequent binary answer cannot suffice. On four or more tags even adaptive queries may need four, since the all-negative transcript must exclude a lone edge at every unqueried position.

With just two tags, one elementary comparison determines every cross once the two held relations are known: each chart's two tag values are either the same or opposite, and one cross determines their relative placement. If only one tag is used, no query is needed.

## The hidden entries change the cost, not just the signs

Normalize the joint Gram determinant by \(\det G_A\det G_B/\det G_{A\cap B}\) (this intersection has squared norm one). If \(a,c\) split and \(b,x\) are together, the normalized determinants for cross row \(a\), cross row \(c\), or zero are respectively \(14/15,1/2,1\). For example eight times the \(B\) matrix off the common label is \(\left(\begin{smallmatrix}5&2\\2&20\end{smallmatrix}\right)\), and its Schur subtraction relative to the \(A\) diagonal \(5,4\) gives the two decrements \(1/15,1/2\). The three different normalized determinants show that one omitted branch is not just a relabelling of the price.

If both pairs split, their diagonal blocks in that normalization have entries \(5,4\) and \(5,20\). A singleton in row \(a\) gives normalized determinant \(24/25\), one in row \(c\) gives \(4/5\), and either full matching gives \(96/125\). Thus the singleton-versus-matching adversary used above also changes the mixed normalized determinant. Conversely the two full matchings have the same determinant and normalized cross singular spectrum, but not the same signed crossed entries on the literal named marks. Neither an unlabelled spectral value nor an arbitrary synthetic weighted observation is what the fixed-query statement counts.

## Unit-weight mixtures at one fixed prefix

A different observation class allows the squared norm of any mixture of the five marked vectors with coefficients in \(\{-1,0,1\}\), at prefix 2 only. With four or more tags and both held pairs split, even this class needs two fixed-prefix readings to recover the cross data, or just its normalized determinant.

If an endpoint among \(a,c,b,x\) is omitted, the zero matching and an edge incident to that endpoint give the same reading and different determinants. If all four are present, factor out irrelevant signs on the two pairs. The possible cross weight patterns for \(8\) times the polarization have left coefficients \((1,\pm1)\), right coefficients \((1,\pm1)\), acting on weights \(1,2,-2,4\). For the two equal-sign choices the zero matching and the anti-matching agree on the polarization. For the other two choices the single edges \(a,x\) and \(c,b\) agree. Each collision gives different normalized determinants. The mark \(d\) can be included without changing this conclusion since it is orthogonal to the other four.

Two permitted squared norms suffice: use \(a+c+b+x\) and \(a-c+b+x\). After removing the held pure terms and multiplying the polarizations by eight, the two readings for the zero support, \(ab,ax,cb,cx\), diagonal matching and anti-matching are
\[
  (0,0),\ (1,1),\ (2,2),\ (-2,2),\ (4,-4),\ (5,-3),\ (0,4).
\]
They are all distinct. On exactly three tags the zero support is not possible when both pairs split, and one all-plus reading suffices. Arbitrary integer weights are also different: \(a+2c+b+5x\) separates all seven supports with one norm. The unit-weight result does not impose a two-query lower bound on histories of general mixtures over multiple prefixes.

The reciprocal exact replay used the literal initial CHAIN45 columns. It checked 978 tag assignments for two through five tags (with the common unit fixed), 2,934 Schur/Gram determinants, every elementary fixed query mask and 1,296 fixed-prefix signed-unit norm tests. These computations check the finite cases; the placement and collision arguments above give the stated exact query bounds.

[held]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c24e6e9c1e4da132787dc770048792773af9c8f/research/foundations-rebuild/two-held-quotient-metrics-on-the-original-chain45-overlap.md
