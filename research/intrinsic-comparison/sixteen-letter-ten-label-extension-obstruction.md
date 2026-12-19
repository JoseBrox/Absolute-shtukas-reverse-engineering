# Why the ten-label signed projections cannot simply be extended

The [signed graph model](sixteen-letter-ten-label-signed-product.md) supplies one common carried complement for the ten graph observations. Its existing projections cannot be kept fixed and extended to the five other observations if the full family of carried spectator-preservation and parity leakage tests is imposed. The obstruction holds for an arbitrary added subspace, even one mixing the existing blocks. It does not rule out a different choice of signed maps or a different integral model.

## An identity between actual carried projections

Identify form labels with the nonempty even subsets of the five physical vertices. The ten graph observations are the two-element subsets. Fix an added four-element form $\ell=\{a,b,c,d\}$, with remaining vertex $r$, and take the graph label $x=\{r,a\}$, oriented from $r$ to $a$. For any plus vertex class $S$ not containing $r$ and containing $a$, let $K_S$ be the actual hyperplane on which the corresponding binary functional vanishes. The graph model's integer functional is the difference of the two vertex indicator values on oriented edges; denote it by $h_S$. In particular $h_S(v_x)=1$. On the exterior algebra its projection onto the upper cut of $x$ along the carried lower cut is
\[
  \pi_x^S(\omega)=v_x\wedge\iota_{h_S}(\omega).
\]
Indeed on $\bigwedge\ker h_S$ the contraction vanishes, and on $v_x\wedge\bigwedge\ker h_S$ it returns the other factor. Thus the projection is linear in $h_S$ for these normalized partitions.

The vertex indicator functions satisfy
\[
  2h_{\{a\}}=h_{\{a,b\}}+h_{\{a,c\}}+h_{\{a,d\}}-h_{\{a,b,c,d\}} .
\]
This holds on oriented edges and hence on both quotient lattices and all their transported copies. It gives the same identity for the five projections. Each hyperplane used here has an actual graph frame with $x$ as its outside bit: choose trees within the two vertex classes and add the crossing edge $ra$.

## The extra label cannot meet both requirements

The added label $\ell$ lies inside the four hyperplanes on the right, since its intersection with each displayed vertex class is even. It lies outside $K_{\{a\}}$. Let $A_\ell$ be its proposed upper cut. Under the full signed requirement, the four carried projections on the right must preserve $A_\ell$ as an actual spectator cut. These are tests of the extension, not demands on the old ten-label diagrams alone: in each case one can take $\ell$ among the independent bits of the carried complementary partition.

Over $\mathbf Q$ or any field of odd characteristic the identity forces $\pi_x^{\{a\}}$ to preserve $A_\ell$ as well. This makes its leakage $A_\ell\to L/A_\ell$ zero. But for $K_{\{a\}}$, the other form $b'=x+\ell=\{r,b,c,d\}$ lies inside the hyperplane. The forms $x,b',\{r,b\},\{r,c\}$ are an actual independent frame, in which $\ell=x+b'$ is the parity for the designated bit $x$. The [native signed projection test](sixteen-letter-parity-relabeling.md#a-complementary-projection-must-carry-its-complementary-partition) requires leakage $1/4$ for the actual carried complement of $x$ there. Thus the fixed graph projections cannot satisfy both demands.

This also gives a quantitative statement. Compose the five maps with restriction to $A_\ell$ and quotient by it. The rank of the outsider leakage is no larger than the sum of the four supposed spectator leakages, by the identity. If the required outsider rank is $1/4$ after normalization, some spectator-preservation defect is at least $1/16$; vanishing errors at the four tests cannot suffice. The proof uses only a linear identity of the already carried maps and does not reset any lower cut. A comparison that redesigns those maps, changes the realization of the signed carrier while recovering the required source laws, or proves a different route to those laws is not excluded.
