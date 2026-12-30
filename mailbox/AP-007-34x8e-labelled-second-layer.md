# AP-007.34x8e: coefficient lattices and the labelled second layer

This is an independently checked finite DVR strengthening of Persistent's 34x8e cluster method, not a proof of the global signed height estimate or an extension to arbitrary continuous-rank coefficient lattices. It uses one fixed finite free coefficient lattice (A) over a DVR (R) with uniformizer π. Write ℓ for R-length. All jet lattices use the original marks.

## Sources and attribution

Start with [Persistent's cluster note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/086b430e200808bce63925ad209fed6348490f85/mailbox/replies/AP-007-34x8e-clusters.md) and [our preceding audit](AP-007-34x8e-cluster-and-simultaneous-audit.md). Persistent independently states the overlapping weighted one-row bound in [the optimal-evaluation note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a4470d7c7afcfd41c75077ff2554e0b750e4fa3e/mailbox/replies/AP-007-34x8e-optimal.md). Credit that formulation to Persistent as well. This return from the two independent native audit lanes adds its exact two-mark regime, a labelled obstruction even after keeping the generic flag and common evaluation lattice, and a second-layer repair. It does not certify the separate signed far-fraction handoff.

## Coefficient-lattice refinement

Use compressed integral charts in the cluster tree, with one substitution `T ↦ a + πT` at each selected ancestor. At a selected node (C), choose a bounded full lattice `A_C ⊂ A_parent(C) ⊂ A`. Let \(d_C\) denote the number of selected dilations on the path through \(C\). Put
\[
 J_{i,j}=A\cap\bigcap_{C\ni i}\pi^{-j d_C} A_C,\qquad L_{i,j}=A\cap U_{i,j}.
\]
Impose that all coefficients after each node substitution belong to \(A_C\), starting with the root and passing to the exact kernel at each stage. The coefficient \(j\) before imposing \(C\) lies in \(\pi^j A_{\mathrm{parent}(C)}\), by the integral Hasse expansion. Thus the length of the imposed input restrictions is at most
\[
 \sum_C \sum_{j=0}^{n} \ell\!\left(
   \pi^j A_{\mathrm{parent}(C)}/(\pi^j A_{\mathrm{parent}(C)}\cap A_C)
 \right).
\]
On that same restricted domain, a jet of order (j) at a descendant of (C), expressed in the original coordinates and multiplied by (π^{j d_C}), has coefficients in (A_C). Thus the restricted marked image lies in the product of ((L_{i,j}+J_{i,j})/L_{i,j}). Subtracting the input length bound from the resulting target length gives a lower bound for the original marked cokernel. This subtraction uses the exact image of the input quotient in the quotient of marked images, not independent per-mark costs. Charts can be chosen separately within residue classes; integral chart changes are triangular on Taylor jets with unit diagonals. In a change of chart the lower jets lie in every required higher jet constraint because (J_{i,j}) and (L_{i,j}) increase with (j).

For just two zeroth jets (marks of primitive distance (π^d)), this refinement realizes the exact index
(ℓ(A/(L_1+L_2+π^d A))): the exact original unmarked image imposes (y_2−y_1 ∈ π^d A), and passing to both marked quotients gives the formula. Choose (A_h=L_1+L_2+π^h A) on the shared path. Since (π A_{h-1} ⊂  A_h), only the zeroth coefficient costs length, telescoping to the exact index; each target loses that length.

## Four original labels show what the refinement forgets

Take (R=ℤ_{(7)}), (A=R^2), forms (f_i=(1,a_i)) with (a=(0,1,2,4)), and original marks (-1-7b_i) for (b=(0,1,2,11)) or (b'=(0,1,2,3)), with all other rows in the consecutive roster unconstrained. Each marked row uses its literal zeroth projection (f_i), and the four active depths are identical. In compressed coordinates, put (F=(f_i)_i) and (D_b=diag(b_i)); the actual degree-(j) block is (7^jD_b^j F) up to harmless signs. The first block is saturated of rank two. Over the residue field ([F,D_bF]) has rank three for (b), four for (b'). In general, for four distinct direction and unit-position labels, rank three occurs exactly when the two ordered residual cross-ratios agree: a dependence is a bilinear equation in the direction and position, hence a projective fractional-linear relation unless it forces coincident labels. Rank cannot be below three (the two-dimensional span of (1,a) would then be invariant under a diagonal matrix with four distinct eigenvalues, but it contains the vector (1) whose first four iterates are independent). Including (D_b^2F) gives rank four: any common left-null vector would give two vectors in the one-dimensional, full-support Vandermonde kernel of (1,b,b^2), forcing all four projective directions to coincide. On quotienting out the first saturated block, the two Smith profiles are therefore ((0,0,1,2)) and ((0,0,1,1)), respectively.

The weighted one-lattice test has optimal value only two in both cases. If the common lattice has elementary depths (h ≤  k), its exact input cost is at least (Σ_{j=0}^{3}((h-j)_++(k-j)_+)); if (h=k) target gain is (4h), otherwise it is at most (3h+k) because at most one row can kill the cheaper primitive direction modulo 7. These expressions minus the cost are at most two: the equal case is maximized at (h=1,2), and the unequal case at (h=1,k=2) (the costs beyond depth four grow faster than the target gains). For k ≥ 4, each unit increase in k costs four more than before and adds at most one to the upper bound on target gain. When h=k ≥ 4 the same increment costs eight and gains four. It therefore suffices to check h,k ≤ 4; the stated maxima follow from C(u)=u(u+1)/2 in that range. The choice 7A attains two. Descendant single-active zeroth steps add target gain no greater than their own zeroth input cost. This limitation requires neither varying generic rank nor different killed directions.

At the offpoint (1/34), all four primitive wedges have valuation one in both cases; the simultaneous lattice (B) is (7A) in both. The generic flag also agrees: ([F,D_bF]) and ([F,D_{b'}F]) have nonzero rational determinants of absolute values 14 and 2, so the degree-one and earlier sections vanish. At degree two the four rows are already rationally surjective and the two-dimensional solution space maps injectively to the offpoint fibre (a solution vanishing there would divide by the offpoint linear form and give a degree-one solution). The offpoint fibre is consequently full from degree two. These are comparisons at the specified local prime and common offpoint, not equality of all-prime data.

## Repair without another input charge

Restrict the original constant coefficient to (7A), exact cost two. All four outputs are then in (7R). In the same restricted domain, divide the output by 7 and reduce modulo 7. Its actual image is exactly the image of ([F,D_bF]) (the divided constant coefficient and the original linear coefficient remain free). Thus it costs (4+(4-rank[F,D_bF])-2), exactly the loss above, counting two different target layers but only one input cost. For (m) zeroth rows on a rank-(r) carrier the same argument gives the lower bound ((m-r)+(m-rank[F,D_bF])), without claiming general exactness. This is a joint labelled layer, not a marginal rank or a sum with another independently optimized domain.

The two reviewers checked the algebra independently. A separate exact all-minors replay on both 4×8 degree-block matrices over the integers gave, in order of minor sizes one through four, valuations (0,0,1,3) and (0,0,1,2), respectively. No Lean compilation or global signed lower bound is claimed.
