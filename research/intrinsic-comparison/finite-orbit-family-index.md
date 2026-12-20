# Arithmetic indices of a carried family and its internal sum

**Scope.** A downstream arithmetic-index consequence of the actual operators in [AP-006.4b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e952559287c417cce4b08df6d74ba781092ae227/research/intrinsic-comparison/permutation-arrows-and-arithmetic-volume.md#6-a-calculation-on-a-stabilized-unbalanced-cut). The group action and balanced-source hypothesis are inherited. This neither constructs the added arrows again nor supplies a real metric or canonically identifies unrelated enlargements. Lengths use the article's ordinary normalized local conventions.

## From a stabilized primitive mark to a carried finite orbit family

The source stabilized-cut formula (8) applies unchanged to an old **generated primitive subobject** S in a finite power, not only to a one-row elementary step. Here a finite subgroup H fixes S setwise in the ordinary limiting action. Indeed, the old graph enlargement conserves its scalar presentations and primitive lifts, so at a finite level its carried form is the direct sum of uS with the primitive local lifts. On each regular H-coset replace (uh)S by uS. The error at fixed depth n is bounded by the fixed number of input occurrences times n max_{h∈H} d_rk(h_j S,S), tending to zero. This uses action continuity on the generated marks and the primitive reduction contraction, not exact setwise agreement at each finite stage. In the repeated copies of one and the same pure cut, integer Smith changes preserve that cut, and a scalar pivot of valuation v gives image length (n−v)_+ times its rank. The source rank and residue formulas follow without change with a=rank S; take the increasing depth limit for the actual primitive cost. A raw nonsaturated modification is not governed by this pure-mass formula just from its rank, since its own normalized finite-layer weights need not be n a.

Let K be finite and I a finite K-set of labelled old primitive marks X_i, with actual W_k X_i=X_{ki}. The right invariant carrier when the individual marks move is the **external** family E_I=⊕_{i∈I} X_i with action
\[
 (T_k v)_j=W_k v_{k^{-1}j}.
\]
It is not the diagonal action on fixed labelled components and not an internal join. For one index orbit K/H choose a base mark X and coset representatives r_i. The componentwise actual W_{r_i}^{-1} takes all X_i to X, and conjugates the action on the i-to-ki block to W_{r_{ki}^{-1} k r_i}, a member of H. Thus matrices of this action become matrices over ZH on [K:H] copies of X. On H-regular copies their ordinary Smith form is exactly the K-regular matrix for the original group expression: with e_{i,v} on an H-regular block use the reindexing e_{i,v}↦e_{r_i v^{-1}} in the left regular K-space. Acting by k changes (i,v) to (ki,v(r_{ki}^{-1}kr_i)^{-1}), which maps to e_{k r_i v^{-1}}. Inversion identifies this left model with the article's right-regular convention. Thus for A with nonzero K-regular Smith entries d_ν the generic image rank, depth-n image length and total primitive cost on the external orbit family are
\[
 \frac{\operatorname{rk}E_I}{|K|}\#\{\nu\},\qquad
 \frac{\operatorname{rk}E_I}{|K|}\sum_\nu(n-v_p(d_\nu))_+,\qquad
 \frac{\operatorname{rk}E_I}{|K|}\sum_\nu\log|d_\nu|.
\]
For several index orbits sum the same formulas. No assumption of internally disjoint cuts is made, because the family really is external. If only an **internal join** is proposed as the carrier, verify its own primitive type and stabilization and use its own rank, never the sum of the orbit ranks.

## Actual original exchanged quarter pair and its two different indexes

Use the controlled physical exchange of j,k on i=1. Its genuine operator W has W²=1 and exchanges the zero cuts X,Y of the two observations U=1_{i=k=1} and V=1_{i=j=1}. The four contingency counts of (U,V) on the sixteen letters are (10,2,2,2) in order 00,01,10,11. Both Gaussian score variances are s, both zero cuts have rank a=1/2, and the AP-006.1 information bound gives 0<c(U,V)<s. Indeed the table is not independent (both one has probability 1/8 rather than 1/16) and U has positive conditional entropy given V. In the pair Gaussian law,
\[
 b:=r(X\cap Y)=\frac14+\frac{1}{2\pi}\arcsin(c(U,V)/s)\quad\text{lies in }(1/4,1/2).
\]
The two marks are elementary and their pair saturation in AP-006.3 makes the literal ordinary image X+Y its primitive lift in every normalized depth, by equal lengths and inclusion. The same holds for the primitive intersection. These are the old actual marks, not independent substitute events.

On the individual moving X, the ambient arrow 2−W does not restrict to an endomorphism: if it did then W(X)⊂X by subtracting 2−W from 2, forcing equality by equal rank and faithful inclusion, contrary to b<a. There are, however, two honest isogenies:

* On the **external** family E=X⊕Y use T(x,y)=(Wy,Wx). Under (x,z)↦(x,Wz) from X⊕X the map T is the literal exchange, so 2−T has Smith entries 1,3 on these replicated copies of X. Its primitive image index is a at p=3 and zero elsewhere, with total a log 3. This is a fixed finite-depth charge at every n≥1.
* On the **internal** join S=X+Y, use 2−W on that stabilized primitive cut of rank 2a−b. Applying the just-checked generated stabilization gives primitive index (2a−b)/2 at p=3, zero elsewhere, total (2a−b)log 3/2. Neither inference assumes W acts trivially on S or that the copies are internally disjoint.

The external and internal costs differ by b log 3/2>log 3/8. The comparison is actual: addition E→S is equivariant, including at the literal local levels by pair saturation. Its kernel is I=X∩Y embedded as x↦(x,−x), and on this kernel T corresponds to the **sign-twisted** action −W. The restricted operator 2+W on I therefore has Smith entries 1,3 in the order-two regular formula and index b/2 at p=3. This explicitly accounts for the gap on the common overlap. It is not a claim that arbitrary raw image or cokernel sequences commute with reduction; all indicated primitive/ordinary identities use the exact named pair.

The separate finite check [exact finite replay](../../computations/finite-orbit-family-index.js) verifies the original table and an independent 3-coordinate control with X,Y sharing one actual coordinate. It constructs the actual two group-indexed carried copies, checks four exchange pairs externally, three on the join, one on the meet, then exhausts the two scalar Smith matrices (including the sign twist) at nine prime/depth windows.

The restriction to old scalar-generated marks is essential. For example, in the order-two regular enlargement the new group-coefficient primitive mark $\ker(1-W)$ has rank $1/2$, but $W$ is the identity on it, so $2-W$ has no index there. Substituting its rank in the old carried-mark formula would give $(\log 3)/4$, which is not its index.
