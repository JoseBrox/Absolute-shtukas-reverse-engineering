# An auxiliary integral comparison and its calibration obstruction

The [calibrated summand](sixteen-letter-two-complete-axes.md) admits all seven partner restrictions on each of two axes. A mixed correction gives a unit in the cokernel of an additional comparison on the third axis, but does not commute with the fourth retraction on the original lattice. Here a new marked lattice restores commutation without removing the unit. The construction also exhibits a positive defect that prevents these auxiliary variants from entering the original calibration as a direct summand.

## A commuting square of integral maps

Index the axes by \(0,1,2,3\). Let \(C\) be the original rank-768 tensor product of the lower and upper annihilator-dual components, with its actual intersection marks. Let \(T\) be the rank-24 lower component. Write \(p_i^C,p_i^T\) for the original commuting retractions. The exact replay uses a sparse map \(G:C\to T\) that preserves the required carried marks, commutes with the first two retractions, and goes from the negative space of \(p_2^C\) to the positive space of \(p_2^T\). The commutator
\[
  p_3^TG-Gp_3^C=J=p_3^TG(1-p_3^C)
\]
has rank one. Factor it as \(J=jb\) through a new lattice \(H\), with fourth retraction the identity on \(H\). The fourth retraction on the sum includes the map \(b:C\to H\); the third includes \(G\) and \(j:H\to T\). The only cross term to cancel on \(C\to T\) is \(Gp_3^C+jb-p_3^TG=0\). The other cross terms vanish by \(p_3^Tj=j\) and \(bp_2^C=p_2^H b\). Each cross term raises its own sign and no two can be composed within one retraction, so the resulting maps are idempotent and preserve their literal images.

One can use a copy of \(C\) for \(H\), with \(b=1-p_3^C\) and \(j=J\). Replace the mark with index \(8\) by all of \(H\), and project marks \(9,10,11\) onto the image of \(Q=1-(1-p_0^H)(1-p_1^H)\). These projected marks remain primitive: each has a head in its support and gives a graph over the original head image, since \(p_iQ=p_i\). The new mark projections do not change any old column.

The smaller choice is
\[
 H=(1-p_3^C)C/\big((1-p_3^C)C\cap\ker p_0^C\cap\ker p_1^C\cap\ker J\big).
\]
The denominator is primitive and preserved by \(p_0^C,p_1^C,p_2^C\). Here \(b\) is the negative projection followed by the quotient. Use \(H_\ell=b(C_\ell)\) for \(1\leq\ell\leq7\), \(H_8=H\), \(H_{12}=H_4\), and \(H_\ell=Q(H_{\ell-8})\) for the remaining indices. Both new maps preserve the required carried sublattices. On indices \(1,2,3\), the map \(j\) preserves the marks because \(J\) does on \(C\); on index 8 its image is in \(T_8\); on \(9,10,11\) it kills the projected marks. The first two head comparisons are unchanged on the original columns and remain primitive on \(H\). The existing comparison at index 12 is an isomorphism on the added diagonal block.

For the comparison at index 5 on axis 2, the compressed \(H\) has source rank 316, target rank 212, and image rank 183. An original kernel vector still maps to a primitive cokernel line via \(G\), and the leg via \(H\) has image in that same line. The gain is exactly one relative to the diagonal maps on the **same enlarged lattice**. Applied on disjoint primal and annihilator-dual summands of the enlarged rank-7,354 model, the two gains leave a comparison of rank 2,617 against target rank 3,677. Its corank is 1,060, compared with 900 before adding the auxiliary. This is not a full third-axis isomorphism.

## Why these auxiliary marks cannot carry positive weight

For a triple of subspaces put
\[
 d(A,B;S)=\dim((A+B)\cap S)-\dim((A\cap S)+(B\cap S)).
\]
This is nonnegative, additive under direct sums, and invariant under simultaneous annihilator duality. Indeed it is the sum of the three individual dimensions, minus the dimension of their sum, minus the sum of the three pairwise intersection dimensions, plus the triple-intersection dimension. For a tensor product of two independent factors, if \(A,B\) come from the first factor and \(S\) from the second, splitting the second factor by its mark gives \(d=0\). This equality is required in the original complementary-triangle product.

Take \(A=H_1\) and \(B=H_2\). The compressed lattice has rank 485, and the full auxiliary has rank 768. In the full case the three test marks lie in the rank-624 subspace \(QC\). Exact unit elimination gives:

| Auxiliary | Index of \(S\) | \(\dim((A+B)\cap S)\) | \(\dim((A\cap S)+(B\cap S))\) | Defect |
|---|---:|---:|---:|---:|
| Compressed | 7 | 315 | 248 | 67 |
| Full copy | 11 | 396 | 294 | 102 |

These are literal independent triangles: the first is \((1,2,3)\), and the second is \((7,8,15)\) or \((11,4,15)\), respectively. No direct sum with nonnegative weights can cancel a positive defect, including sums with the annihilator duals or positive averages of relabeled copies. This excludes the two stated auxiliary constructions as positive summands of the original calibration, not redesigned marks or other ways of coupling the original lattices.

The [construction replay](sixteen-letter-third-axis-auxiliary.js) checks the marked maps, the physical unit, and the exact rank calculations. The [independent replay](sixteen-letter-third-axis-auxiliary-audit.js) recomputes the comparison ranks and the distributivity defects. Both run with Node.js. The triple meet is computed from the kernel of the incidence map with columns \((a,0),(b,b),(0,s)\).
