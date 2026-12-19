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

## The invariant subspaces in the fixed projection algebra

The same calculation identifies what kinds of added subspaces could be preserved by all the inside-$K$ operators, before asking for the outside leakage. Work over $\mathbf Q$ or an odd field. In each block use the star based at $r$ as the rank-four space $U$, with basis $v_{ra}$ for $a\in S$, and split off the cycle quotient $H$ as a complement. On the repeated and transported blocks write the total exterior space as $\bigwedge U\otimes M$, where $M$ is the direct sum of the exterior powers of the separate hidden complements; the root coordinates are identified by their actual graph labels. The class functionals $h_K$ kill all hidden cycle directions.

Write $E_{ab}=v_{ra}\wedge\iota_{h_{\{b\}}}$ for the action on the root exterior factor. The inside-$K$ projections generate all $E_{ab}$: the previous identity gives $E_{aa}$, and $\pi_{ra}^{\{a,b\}}-E_{aa}=E_{ab}$. The occupancy idempotents $E_{aa}$ split an invariant subspace by its occupied root subsets. The $E_{ab}$ replace $b$ by $a$ with unit coefficient when the corresponding occupied subset contains $b$ and not $a$. Hence the multiplicity subspace is the same on every root subset of a given cardinality. Any invariant candidate has the form
\[
  \bigoplus_{k=0}^4\bigwedge^k U\otimes B_k,\qquad B_k\subseteq M.
\]
There are further conditions from the internal edges. Write $v_{ab}=v_{rb}-v_{ra}+c_{ab}$ with $c_{ab}$ hidden (acting by its separate component in each block). Subtracting the already available root term in an inside-$K$ projection along which $ab$ crosses isolates the operator $c_{ab}\wedge\iota_h$. On a root wedge where $h$ evaluates on one chosen factor, this maps to the corresponding wedge of degree one less with a unit coefficient. Thus it requires $c_{ab}\wedge B_k\subseteq B_{k-1}$ for each internal edge. Conversely these inclusions suffice, since each inside-$K$ operator is the sum of its root action and one such operation. This describes the invariant subspaces even when the $B_k$'s mix the different blocks. It does not merely restrict the new mark to be generated by a line.

Even after changing the maps, an [all-fifteen principal-line obstruction](sixteen-letter-principal-line-obstruction.md) rules out exterior line cuts with the same unit-functional signature conditions. The result also covers homogeneous exterior degrees and mixtures. More general marked subspaces remain open.
