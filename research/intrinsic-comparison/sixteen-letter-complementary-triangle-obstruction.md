# An obstruction to exterior powers for two complementary triangles

An [integral exterior-algebra construction](sixteen-letter-exterior-balanced-model.md) compares one triangle of binary observations with both independent spectator bits. The next requirement is stronger: when the two complementary binary two-planes each carry a triangle, the **two marked diagrams** must be a product. We show that this fails in an entire class of exterior-algebra constructions, even with arbitrary coordinate decorations and partial removal of graph relations. The result is not a nonexistence theorem for the sixteen-letter comparison.

## The necessary distributivity identity

Write the six upper cuts as $A_1,A_2,A_3,B_1,B_2,B_3$ and put $X=A_1+A_2+A_3$, $Y=B_1+B_2$, $Z=B_3$. A product of the two diagrams has $X=X_0\otimes E_B$, $Y=E_A\otimes Y_0$, $Z=E_A\otimes Z_0$ on each product summand. Hence
\[
 X\cap(Y+Z)=(X\cap Y)+(X\cap Z).
\]
The dimension of the quotient of the left side by the right side is always nonnegative and additive under direct sums. A block with a positive defect therefore cannot be repaired by adding other blocks.

## A six-cycle forces a positive defect

Use the six vertices $0,e_1,e_2,e_3,e_4,e_1+e_2+e_3+e_4$ in $\mathbf F_2^4$, with the fifteen edges labeled by their differences. A Hamiltonian cycle, split into its alternating matchings, gives two complementary binary triangles. Work over $\mathbf Q$, first on the rank-five root space $V$ of the six vertices. For a subspace $U\subset V$, write $I_U=U\wedge\bigwedge V$. Sums of such ideals are ideals of sums, and their codimensions are $2^{5-\dim U}$.

Take the $A$'s and $B$'s to be exterior ideals of the six edge lines. Both matchings have independent edges. The union of the two matchings has rank five; the union of the first matching with the first two edges of the second also has rank five, while adjoining just its third edge gives rank four. Thus
\[
 \dim(X\cap(Y+Z))=25,\quad \dim(X\cap Y)=21,\quad \dim(X\cap Z)=14.
\]
To find the triple intersection, project onto $\bigwedge(V/U_A)=\bigwedge V/X$, where $U_A$ is the span of the first matching. In a basis containing the three $B$-edges, $Y\cap Z$ is spanned by wedges containing the third edge and at least one of the first two, so its dimension is 12. Its image is exactly the one-dimensional top exterior power of $V/U_A$: each pair of distinct $B$-edges projects to a basis of $V/U_A$, since that pair together with $A$ is a spanning tree. The triple intersection therefore has dimension 11 and the defect is $25-21-14+11=1$, or $1/32$ in normalized rank. On the root lattice the same tree bases and projection give a unit top exterior power.

## Allowing inactive edges and partial quotients

In each decorated summand, allow any subset of the edges to be active. An active edge gives its literal exterior ideal. An inactive edge may be assigned the zero or full cut independently in each coordinate summand; no condition of independent coordinate decorations is imposed. More generally, start with the free vector space on the fifteen oriented edges, and quotient by any rational subspace $S$ of the graph cycle space. Arbitrary extra directions do not matter. Count a graph cycle as retained when all its edges are active and its cycle vector lies in $S$. Within the span of the six cycle edges, a retained Hamiltonian relation is the only possible relation: the intersection of the graph cycle space with those six coordinates has dimension one. Tensoring by exterior powers of a linear complement gives the same normalized defect $1/32$. Thus every summand of positive relative weight must avoid retained Hamiltonian cycles; in a limit their total relative weight must vanish.

On these summands a binary triangle can contribute to its own modularity defect only if all three edges are active and its graph triangle relation is retained. A nongraphic triangle consists of disjoint edges and has no graph relation. When one mark is zero or full the defect vanishes, and three independent active edges give simultaneous coordinate cuts in an exterior basis. For a retained graph triangle the defect is $1/4$, the degree-one plane in the exterior algebra of its two-dimensional span.

At most ten of the twenty graph triangles can be retained without a Hamiltonian relation. Indeed, the span of the retained triangle vectors is contained in $S$, so it suffices to search spans of subsets of the twenty triangle vectors. Removing the five edges of the star at vertex zero gives ten integral cycle coordinates. In those coordinates the triangle vectors have Euclidean norm at most $\sqrt3$, and the Hamiltonian vectors have norm 2. Every minor needed for independence or membership is bounded in absolute value by $2\cdot 3^{9/2}<281$, by the determinant bound for row norms; a minor involves at most one Hamiltonian row. Hence ranks and membership over $\mathbf F_{1009}$ agree with those over $\mathbf Q$. The [exact enumeration](../../computations/check_sixteen_letter_complementary_triangles.js) branches over the twenty triangle vectors and discards a span as soon as it contains any of the sixty Hamiltonian vectors. The maximum is ten; the six maximizing closures are the triangle sets on five vertices. The same replay separately enumerates all $2^{15}$ active-edge sets as a check for the ordinary graph case.

The total of the thirty-five binary triangle defects is therefore at most $10/4$, whereas the original comparison requires $35/12$. This rules out the stated class without assuming symmetric weights. It also rules out convergence within that class: summing the mixed defects over all complementary pairs bounds the weight of the excluded summands, and their total single-triangle contribution is bounded. The argument so far applies to whole exterior algebras. The next section extends it to individual exterior degrees. It does **not** apply to arbitrary marked subspaces or arbitrary modifications of active cuts. Nor does it remove any of the signed, unbalanced, arithmetic or real-place requirements of the original comparison.

## The obstruction also holds in individual exterior degrees

Consider the same partial quotients and inactive coordinate cuts, but allow each summand to use any single exterior degree $k$ of an ambient space of dimension $d$, including arbitrary additional directions. The following argument rules out this larger class for the simultaneous balanced tests.

**A retained six-cycle obstructs every nontrivial degree.** First work on its dimension-five span, and let $U_A,U_B$ be the two alternating matching spans. Their intersection is a line carried by the cycle relation; it meets the span of every proper subset of the three $B$-edges trivially. For degree $1\le k\le3$, take $X=\bigwedge^k U_A$, expressed as the sum of all $k$-fold intersections of the $A$-cuts. Let $Y=B_1$ and $Z=B_2+B_3$ denote the indicated exterior cuts. The intersections of $X$ with $Y$ or $Z$ vanish: exterior projection away from each proper $B$-span is injective on $X$. But the kernel of projection away from their combined span, restricted to $X$, has dimension $\binom{2}{k-1}>0$. This is a failure of the product identity. In degree four, the exterior pairing with degree one identifies the positive cuts with the annihilators of the degree-one lines. Annihilator duality gives a failure of the reversed distributivity identity in the named cuts. Any nontrivial exterior degree in a padded ambient space contains one of the degrees one through four on the cycle span, by splitting off a linear complement and using the exterior grading. The corresponding defect is nonnegative on other summands and cannot cancel. Total exterior degrees zero and $d$ produce only coordinate cuts.

**Measure the triangle planes using positive cuts alone.** For a triple $T=(A,B,C)$ use the modularity quotient
\[
  \Delta_T=\frac{A\cap(B+C)}{(A\cap B)+(A\cap C)}.
\]
A positive cut $Q$ induces on $\Delta_T$ the image of the corresponding quotient of the triple restricted to $Q$, under the natural map. Explicitly, its numerator is the image of $(A\cap Q)\cap((B\cap Q)+(C\cap Q))$; no identification with the intersection of $Q$ and the original numerator is assumed. The dimension of $\Delta_T$ counts one line per triangle plane, so multiply by two to measure the rank carried by those planes. If $Q_1',Q_2'$ are the induced spectator cuts, measure their mismatch by
\[
  M(T;Q_1,Q_2)=2\bigl(r(Q_1')+r(Q_2')-2r(Q_1'\cap Q_2')\bigr).
\]
Here and below $r$ is normalized by the entire ambient rank. For two complementary triangles $T,T'$ measure the joint plane rank by $4r(\Delta_{T'}(\Delta_T))$, applying the second modularity quotient to its induced marks. In a product of marked diagrams the successive quotient is literally the tensor product of the two quotients. The native positive laws therefore require joint plane rank $1/36$ and spectator mismatch $1/12$: the single plane rank is $2/12=1/6$ and two independent half spectators disagree on half of it. These definitions do not require common choices of lower complements.

**Count in a summand without a retained six-cycle.** Let $a$ be the number of retained active graphic triangles, $b$ the number of unordered complementary pairs among them, and $m$ the number of active edges. A triangle quotient is zero unless its graphic relation is retained. For a retained triangle, its two-dimensional span splits from any two independent active spectators; their combined graph is a forest after keeping only two triangle edges. On the triangle-plane part, the exterior degree in the remaining $D=d-2$ directions is $j=k-1$. Put $c=\binom{d-4}{k-2}$, interpreted as zero if the indices are out of range, and put $n=\binom{d}{k}$. If $d<4$, the joint plane rank is zero and the inequality below is immediate. Otherwise, when both spectators are active, their occupancy differs on $2c$ of the outside basis wedges; when just one is active and the other is zero or full, it differs on at least $c$, by Pascal's identity. Multiplying by the plane dimension two gives contributions $4c/n$ and at least $2c/n$, respectively. Arbitrary correlations of the fixed zero-or-full choices do not affect these lower bounds.

Each retained complementary graphic pair has two complementary primitive triangle planes before taking exterior powers in the ordinary graph lattice, and complementary two-planes over the rationals in a partial quotient. It contributes $4c/n$ to the joint plane rank. There is no contribution if either graphic relation fails to be retained. Indeed, after a retained first triangle is removed, an inactive second mark still induces zero or full; with all second marks active, any dependence modulo the first plane must come from a relation supported on the union of the two triangles. Two graphic triangles meet in at most one vertex and the only cycle generators on their union are their own cycles. If the second triangle is a matching, its edges attach the three exterior vertices to the first triangle, so the first triangle is the only cycle.

Average over the 35 binary triangles, with 48 unordered independent spectator pairs each, and over the 280 unordered complementary triangle pairs for the joint plane rank (equivalently over the 560 orders). Every edge outside a triangle occurs in exactly eight independent spectator pairs for that triangle: its two-dimensional binary quotient has three nonzero classes of size four, and the other spectator can be in either of the other classes. An outside active edge thus contributes two units of $c/n$ for each such occurrence. The averages satisfy
\[
  \overline M\ge\frac{c\,a(m-3)}{105n},\qquad
  \overline{\mathrm{joint\ plane\ rank}}=\frac{c\,b}{70n}.
\]
The exact enumeration proves $14b\le3a(m-3)$. To see why it suffices to enumerate subsets of the twenty graphic triangles, take just the retained active triangles of the summand. Their edge union has size at most $m$, and their relation span is contained in the actual relation space. If this span contains a Hamiltonian cycle supported in the union, the original summand is already ruled out. The [graded replay](../../computations/check_sixteen_letter_graded_exterior.js) visits 70,266 branches and checks the inequality on all 20,359 surviving subsets, using the same determinant bound as above. It includes a triangle even when its boundary is already in the current span. The inequality is sharp, for instance on the ten triangles of a complete graph on five vertices.

Consequently any mixture in the class satisfies
\[
  \overline{\mathrm{joint\ plane\ rank}}\le\frac9{28}\,\overline M.
\]
The prescribed values violate it by $1/36-(9/28)(1/12)=1/1008$. The same inequality obstructs convergence to the prescribed ranks. On a summand containing a retained six-cycle, the two fixed product tests given by the degree-two and degree-three witnesses detect, after padding, at least
\[
  \binom{d-5}{k-2}+\binom{d-5}{k-3}=\binom{d-4}{k-2}
\]
dimensions of mixed defect altogether. Terms outside the allowed degree range are zero. The joint plane rank of that summand is bounded by $4\binom{d-4}{k-2}/\binom dk$, regardless of the cycle: each complementary pair of retained graphic triangles still splits into two planes, and all other pairs contribute zero. There are finitely many actual choices of cycle and ordering and each mixed defect is nonnegative. Thus their normalized sum tending to zero forces the total contribution of the bad summands to the average joint plane rank to tend to zero. This argument does not assume bounded ambient dimension or a positive lower bound on the mass of any fixed exterior degree.

A [mixed integral construction](sixteen-letter-plane-product.md) outside the class attains the native plane entries but still fails the scalar entries. Thus the obstruction is specific to the stated exterior constructions, not to the required numerical plane entries themselves.

The result is a rational obstruction for these models, not for general integral marked subspaces. In particular it does not identify a general obstruction to the full sixteen-letter comparison.

The six-cycle witness was derived and independently checked within the Ultra team. The finite span bound was replayed independently using the determinant bound above. No formal verification is asserted.
