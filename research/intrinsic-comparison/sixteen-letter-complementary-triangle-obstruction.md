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

The total of the thirty-five binary triangle defects is therefore at most $10/4$, whereas the original comparison requires $35/12$. This rules out the stated class without assuming symmetric weights. It also rules out convergence within that class: summing the mixed defects over all complementary pairs bounds the weight of the excluded summands, and their total single-triangle contribution is bounded. The argument does **not** apply to selected homogeneous exterior degrees, arbitrary marked subspaces, or arbitrary modifications of active cuts. Nor does it remove any of the signed, unbalanced, arithmetic or real-place requirements of the original comparison.

The six-cycle witness was derived and independently checked within the Ultra team. The finite span bound was replayed independently using the determinant bound above. No formal verification is asserted.
