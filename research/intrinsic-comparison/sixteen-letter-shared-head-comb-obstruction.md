# A shared-head obstruction on the original comb component

Fix physical heads $1,2,4$, with shared head $1$, partner $3$ for heads $1,2$, and partner $5$ for heads $1,4$. For each head let $K_i$ be the seven nonzero masks omitting bit $i$. The unit requirements are q_1 on BOTH P3 and P5 onto X1, q_2 on P3 onto X2, and q_4 on P5 onto X4. Require only [q_1,q_2]=[q_1,q_4]=0; q_2 and q_4 need not commute. With unchanged images and actual carried marks, no such maps exist over Q on the entire original primal comb plus its true annihilator dual, even with arbitrary mixing of its geometries, signs and equal-multiplicity regular copies. This is a within-component obstruction, not a no-go for cross-template mixtures or for two heads using other partner menus.

## Actual matrix support, without imposing a routing ansatz

On each actual comb geometry m=1,...,15 use the given normal mask of its inside hyperplane and the simultaneous natural primitive head projections e_i. They commute; their joint word basis only supplies coordinates for the proof, with all original cuts kept. For any proposed marked q_i with fixed image X_i, the difference q_i−e_i kills X_i, lands in X_i, and preserves each of the other head cuts because those actual labels are in K_i. Thus it strictly raises its own word bit and never lowers another. It preserves all seven actual marked cuts of K_i.

For every ordered source and target geometry, write the linear conditions on the entire indicated matrix support. The equation for source generator u of a literal carry and target annihilator v is Σu_a v_b x_ab=0. The [exact replay](sixteen-letter-shared-head-comb-obstruction.py) reconstructs all natural comb projections from their rational character equations, all actual cut/annihilator generators in their primitive word bases, and performs exact rational elimination. In the 675 primal→primal systems, the only available directions between geometries are m→m−i where bit i lies in m and m≠i: exactly 21, each dimension 3. There are no diagonal, other-geometry or two-head-deletion block changes. In all 675 actual dual→primal systems the Hom space is zero. This last result makes the full primal comb a quotient of the combined comb component, regardless of available primal→dual maps. The partner and head on that quotient have equal rank 36 per common complete primal copy, so invertibility of each full restriction forces invertibility on the primal quotient.

Two label pullbacks with the same physical normal differ by the actual affine comb stabilizer, whose signed integral character permutation and v↦q_u carry the physical marks and preserve the natural reference choices. Thus these 15 representatives cover the regular inventory. Every system is entrywise on the pair of replica indices, so the support classification holds also when replicas are arbitrarily mixed. Equal multiplicity is the specific original regular inventory condition (1,344 per geometry per GL4 register before any common amplification).

## The two exact squares

Work at the true high geometry m=7 (all three head bits outside). Since the only possible first-order correction on edge between geometries m→m−i belongs to q_i, commutation with a different required q_j forces that edge to commute separately with native e_j. No two-step path contributes to that edge. Therefore q1 edges in both needed squares raise only their own word. The top q2 and q4 edges are already pure; the optional lower edge in each square is pure under the one required commutation with q1 (the exact marked classification, after the one word guard, verifies precisely these seven edges). No assumption of q2–q4 commutation or a pure-word global ansatz is used.

On each of the displayed actual edge bases, name the three top shared-head coefficients A0,A1,A2; name the three top other-head coefficients B0,B1,B2 in the first square and B′ in the second. Let U0,U1 and U′0,U′1 be the lower coefficients after the shared head (the optional bottom arrows); let V0,V1 and V′0,V′1 be the bottom coefficients after the other head (the lower shared-head corrections). **Ordered matrix products below use ordinary target×source convention, and remain exact for arbitrary replica coefficient matrices.**

The (1,2) square, ending at m=4, has two actual coordinate equations:
- from local word coordinate 0 to target coordinate 6: U1(A1+A2)=0;
- from source coordinate 2 to target coordinate 6: U1 A1−V1 B1=0.

The (1,4) square, ending at m=2:
- from source coordinate 0 to target coordinate 7: U′1(A1−A2)=0;
- from source coordinate 3 to target coordinate 7: U′1 A1−V′1 B′1=0.

These are two entries of each full actual commutator; there is no other block that can supply either equation. The replay verifies the corresponding bilinear tensors in the primitive basis rather than inferring signs from mod-2 geometry.

Each required partner restriction decomposes into single geometries and disjoint pairs m,m−i, since these are the only possible strict marked macro directions. On the high source in each of the four partner restrictions, invertibility forces the 3-dimensional deficiency block to be a unit (rational invertibility suffices for the obstruction). The relevant top coefficients act on three independent rank-one deficiency pieces; the relevant mandatory bottom coefficients V0,V1 act on independent rank-1 and rank-2 pieces (V′ likewise). The replay verifies these ranks and verifies that the sum of the pieces has determinant ±1 in primitive deficiency bases. Therefore their images are a direct splitting and their stacked domain maps are an isomorphism: with arbitrary equal-size matrix coefficients on replicas, the pieces conjugate to diagonal blocks A0,A1,A2 or V0,V1,V1, and all the needed coefficient matrices are invertible. This does not treat them as commuting scalars.

Thus V1B1 and V′1B′1 are invertible, forcing U1 and U′1 invertible. The first square forces A1=−A2 and the second A1=A2, so 2A1=0 over Q, contrary to its required invertibility. The signs belong to actual primitive comb marks. The argument does not assert either an obstruction in characteristic two or an obstruction to incorporating other original calibrated templates.

Run the adjacent Python file; it requires only the standard library and reconstructs the linear marked equations, the two ordered commutators and the deficiency ranks.

## Odd-characteristic fields

The obstruction also holds over every odd-characteristic field. In the [independently assembled replay](sixteen-letter-shared-head-comb-odd-field.js), all 1,350 actual carried linear systems and the eight guarded systems have integer elimination using only unit pivots \(1,-1\). There is no division by a row content. The displayed kernel basis matrices also have a full-rank unit-pivot certificate. Thus the same allowed supports and guarded kernels hold after reduction, including at the small odd primes. The physical deficiency blocks have the same direct splittings because their identifying matrices are unimodular. The ordered products in the two squares therefore remain exactly as displayed; the sole characteristic restriction is the contradiction between the invertibility of \(A_1\) and \(2A_1=0\). No conclusion in characteristic two follows from this argument.
