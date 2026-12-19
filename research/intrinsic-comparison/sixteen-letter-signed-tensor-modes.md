# An obstruction to assembling a signed frame from scalar cells

The [signed local constructions](sixteen-letter-carried-signed-pairs.md) realize a chosen pairing and its carried complementary partition. A natural way to try to put all pairings into one literal four-bit decomposition is to give each pair one of its elementary two-bit signed forms, tensored with the identity on the two spectator bits. This fails even if the choices of forms are arbitrarily correlated. The obstruction uses the positive rank of an independent three-edge star and the joint plane rank of complementary triangles, not a reset of any lower cut.

## The scalar-cell hypothesis

On a rank-sixteen summand put one coordinate in each literal word cell of four bits, with commuting coordinate bit projections. For a pair $i,j$, suppose its parity cut acts only on its four-dimensional two-bit factor and has primitive projections onto both upper bit cuts. Assume the corresponding elementary scalar-slot form on that factor is one of
\[
 \begin{split}
 M&=\langle e_{10}+e_{01}, e_{11}\rangle,\\
 R&=\langle e_{10}+e_{01}+e_{00}, e_{11}\rangle,\\
 S&=\langle e_{11}+e_{10}, e_{11}+e_{01}\rangle.
 \end{split}
\]
We only need these forms after reduction to $\mathbf F_2$. The choice may depend arbitrarily on the pair and summand; no independence between choices is required. These are precisely the unit scalar forms of the usual signed graph ansatz: write the parity plane as $(Ra+Qb,Ta+Sb,a,b)$ in cells $00,01,10,11$. Unit projections onto the two bit cuts give $T$ invertible, and maximal pair-intersection ranks force $Q=RT^{-1}S=0$. For rank-one slots over $\mathbf F_2$, $T=1$ and at most one of $R,S$ is nonzero, giving the three forms above. The theorem does not impose this ansatz on general signed subspaces or higher-rank slots.

For its own triangle $(A_i,A_j,P_{ij})$, the $M$ form has an empty coordinate, a full coordinate, and one plane with three marked lines. The $R$ form has three singleton coordinates and one full coordinate; the $S$ form has three double coordinates and one empty coordinate. Hence the native own-triangle plane rank $1/6$ would require the $M$ form on one third of the normalized mass for each edge.

## An independent star forces the modes to agree

For a fixed vertex $i$, the three parity labels $i+j$ on its incident edges are linearly independent on the four-bit alphabet. Their positive cuts must have the native coordinate star diagram. In particular every modularity defect
\[
 \dim(A\cap(B+C))-\dim((A\cap B)+(A\cap C))
\]
must be zero, since that is so for coordinate occupancy cuts. Evaluate these defects in a scalar-cell summand over $\mathbf F_2$. The [exact rank replay](../../computations/check_sixteen_letter_signed_tensor_modes.js) checks the 27 possibilities for the three forms. If all edges use $M$, or none does, all three defects are zero; the pair intersections, triple intersection and sum have ranks $4,2,14$, respectively. In all 18 mixed cases the three defects are each two, and those same ranks are $4,1,15$. The computation takes the actual tensor cuts in the sixteen word cells; it does not assign independent signs to the parity labels.

Defects are nonnegative and additive under direct sum. Thus each star forces homogeneity of the property “uses $M$” on its three edges in every summand of positive relative mass. The four stars connect all six edges, so in each summand either all edges use $M$ or none does. This still holds in a normalized-rank limit, since there are finitely many assignments and any mixed one contributes a positive defect to at least one of the four stars.

For two complementary triangles given by disjoint edges, the joint plane rank is therefore $1/4$ on every all-$M$ summand and zero otherwise. The own-triangle plane rank requires all-$M$ mass $1/3$, giving joint plane rank $1/12$, three times the prescribed $1/36$. This contradicts the calibrated complementary product. The obstruction rules out this particular assembly of elementary signed diagrams. It does not rule out higher-dimensional word cells with coupled cuts, sign choices that vary through spectator cells, or the full original signed comparison.

## A boundary example that retains one signed frame

The failure above is not a failure of all one-triangle tests on these ten labels. An explicit construction attains them. Give weight $1/3$ to the full exterior algebra of the rank-four root lattice of five vertices $0,e_1,e_2,e_3,e_4$, and weight $2/3$ to the uniform mixture of the $2^6$ assignments choosing $R$ or $S$ independently on each of the six edge pairs of the four-bit frame. Keep the same literal bit projections in the exterior occupation basis or the original word basis, respectively.

For the coordinate part, set $w_0=e_0+e_1,\ w_1=e_1$ on each site. This is a unit basis change and the upper bit cut is still the span of $w_1$. On each edge, $R$ is the span of the two equal-bit $w$-cells; $S$ is the span of the two unequal-bit cells. Thus the independent $R/S$ choice makes the six parity signs independent and fair, also independent of the four literal bit signs in the $w$-basis. The signed projection maps used in this example are nevertheless those of the original $e$-cells, not the projections of this auxiliary coordinate basis. Their restrictions to each incident parity are integral isomorphisms.

For the exterior part, the ten labels form the actual five-vertex graph. The three-cut plane of each graphic triangle and both independent spectator axes split in forest bases. On a literal edge triangle the exterior part has the $M$ form on each spectator occupation sector, up to the integral exterior signs (which disappear in characteristic two). The coordinate part has all eight scalar patterns equally frequent. The stated mixture therefore has the native triangle types and both spectator restrictions for all 150 applicable triangle–spectator lists among these ten labels. The independent-list cuts split, and the same literal bit projections work for all six incident edge comparisons. They preserve the intrinsic discrete steps of those literal edge triangles, giving the signed leakage on those grids. But the complementary-pair joint plane rank is still $1/12$, not $1/36$. Thus the extra product constraint, not just the single-pair leakage, is essential.

[A higher-rank construction using square-zero operators](sixteen-letter-nilpotent-signed-channels.md) does put all three original disjoint-pair products on one literal signed frame. Certain other complementary-triangle tests then fail, so that construction identifies a remaining constraint beyond the scalar-cell obstruction.
