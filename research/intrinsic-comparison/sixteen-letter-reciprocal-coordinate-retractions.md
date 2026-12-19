# Reciprocal signed retractions on the original coordinate components

Fix axes $x_1,x_2$ in a physical frame and let $P$ be the mark of $x_1+x_2$. In each scalar component of the [positive model](sixteen-letter-balanced-product.md), the actual marks are coordinate subspaces on the regular physical linear orbit. Use the original three decoration masks: the complement of the triangle $\{1,2,3\}$, the empty set (or its full dual), and the complement of the pair $\{1,2\}$. This result changes only the two retractions. It does not change any original positive mark, rank weight, or calibration.

Write $e_i$ for the literal coordinate retraction onto $X_i$. For each coordinate basis vector in $P\setminus X_i$, let $N_i$ send the vector to the coordinate carried by the physical shear $\tau_i:x_i\mapsto x_1+x_2$, fixing the remaining axes. Make $N_i$ zero on all other coordinate vectors. The involution exchanges $X_i,P$ and fixes the seven marked labels in the other axis span. It gives a bijection from the coordinates of $P\setminus X_i$ onto those of $X_i\setminus P$. Consequently the map $N_i$ preserves each required carried mark, and also commutes with the other axis retraction. This is the actual action on physical copies, not a relabelling of a numerical cut.

Every $N_i$ sends a positive $P$ coordinate to a negative one, and is zero on all negative $P$ coordinates. Hence the products $N_iN_j$ and $N_i e_k N_j$ vanish even where the source coordinate sets of the two maps overlap. For $N=N_1+N_2$ the two retractions
\[
 q_i=(1-N)e_i(1+N)=e_i+[e_i,N]=e_i+N_i
\]
therefore commute and preserve the required actual marks. On the common positive cells of $P,X_i$, the restriction is the identity; on the remaining cells of $P$ it is the shear bijection. Thus both restrictions are integral isomorphisms. The same proof applies to the actual complementary decoration of each scalar component. No commutation with either untouched axis's marked comparison is asserted.

Each primal or dual regular orbit has 20,160 coordinate lines. For either chosen head:

| Decoration | Literal rank | Repaired rank | Literal rank on dual | Repaired rank on dual |
|---|---:|---:|---:|---:|
| Complement of a triangle | 12,672 | 16,128 | 576 | 4,032 |
| Empty | 0 | 0 | 20,160 | 20,160 |
| Complement of a pair | 14,976 | 17,472 | 192 | 2,688 |

The [exact replay](../../computations/check_sixteen_letter_reciprocal_coordinate_retractions.js) constructs each physical orbit, its two coordinate maps, all carried-mark tests on their nonzero arrows, and the two bijections on the actual partner restrictions. A separate exact enumeration recovered the same ranks and checked 166,656 carried-mark evaluations. This completes the coordinate decorations for one fixed reciprocal pair; the untreated components and simultaneous comparisons for different partner choices remain separate requirements.
