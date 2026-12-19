# A simultaneous signed product on eleven physical observations

The [ten-observation model](sixteen-letter-ten-label-signed-product.md) can be extended by one four-vertex form if its signed maps are redesigned. The result is a common integral model for the ten graph observations and one additional physical form. It realizes the complete positive triangle/spectator and complementary-triangle tables on this set, has commuting literal signed projections on its independent frames, and supports the two discrete quotients on the same rational grids. It does not identify the new signed maps with the fixed old maps or include the other four forms.

## The blocks and their weights

Use the $R_3,R_4$ oriented-edge quotients of the ten-observation construction. For a distinguished missing vertex $r$, the added physical form is the binary sum of the other four vertices. In a block, give it either one new free generator, or a sum $v_e+\epsilon v_f$ of two disjoint oriented graph edges on those four vertices with $\epsilon=\pm1$. Take the full exterior algebra in every block, with each mark the ideal of its named line. Label an unordered complementary incidence “new–old” when one triangle uses the additional form.

The weights are normalized rank weights and have denominator 30. The columns $c,d$ count, respectively, retained triangles using the new form and jointly retained new–old complementary incidences, before vertex averaging.

| Mode | Missing vertex | Added line generator | Weight numerator | $c$ | $d$ |
| --- | ---: | --- | ---: | ---: | ---: |
| $R_3$ | 0 | $v_{13}+v_{24}$ | 4 | 1 | 3 |
| $R_3$ | 1 | $v_{02}+v_{34}$ | 4 | 1 | 1 |
| $R_3$ | 2 | $v_{01}+v_{34}$ | 4 | 1 | 1 |
| $R_3$ | 3 | $v_{01}+v_{24}$ | 3 | 1 | 1 |
| $R_3$ | 3 | $v_{02}+v_{14}$ | 1 | 2 | 1 |
| $R_3$ | 4 | $v_{02}+v_{13}$ | 4 | 1 | 1 |
| $R_4$ | 0 | new free generator | 2 | 0 | 0 |
| $R_4$ | 1 | $v_{02}-v_{34}$ | 2 | 2 | 4 |
| $R_4$ | 2 | $v_{01}-v_{34}$ | 1 | 2 | 4 |
| $R_4$ | 2 | $v_{04}+v_{13}$ | 1 | 1 | 0 |
| $R_4$ | 3 | $v_{04}+v_{12}$ | 2 | 1 | 0 |
| $R_4$ | 4 | new free generator | 2 | 0 | 0 |

Carry each missing vertex to one fixed physical vertex, using all 24 vertex relabelings doing so. Their common stabilizer acts as $S_4$ on the other four vertices. The total weight for each missing vertex is four per $R_3$ and two per $R_4$; thus after these transports the **old positive** diagrams still have exactly their $S_5$-averaged distributions. This statement concerns the old positive diagrams, not equality of the old signed maps.

## Exact primitive products

A retained triangle has rank-two line span and three primitive lines, giving the exterior plane diagram. A broken triangle has independent spanning lines. For an independent frame, a triangle and its two spectators, or a complementary pair, discard one generator in each retained triangle and use the others as the independent columns. They span a primitive direct summand, with the indicated rank. Indeed the [exact certificate](../../computations/check_sixteen_letter_eleven_label_signed.js) checks the required unit greatest common divisor of maximal minors on all 2,412 frames, 3,144 triangle–spectator lists and 324 complementary pairs across the twelve rows. For a retained triangle, every pair of its marked lines extends to an independent frame. Primitivity of each such pair implies that the discarded line is an integral combination of the other two with coefficients $\pm1$. The checked lists therefore have actual primitive decompositions of their exterior cuts, not just ranks over chosen fields.

There are three new triangles, corresponding to the three matchings on the four included vertices. For a given matching, its four old complementary triangles consist of the missing vertex and one edge crossing the matching. Thus the stabilizer of the added form is transitive on its three triangles and on the twelve new–old incidences. In the table the weighted mean of $c$ is $1$, and that of $d$ is $4/3$, so retention is $1/3$ per new triangle and joint retention $1/9$ per new–old complementary pair. No two new triangles are complementary. The old rates stay $1/3$ and $1/9$. As in the ten-label construction, partial retention gives the empty/plane/full diagram and broken triangles give independent coordinate occupation. Combined with the actual primitive splits, these probabilities give the full desired type tables. The [intrinsic grid refinement](sixteen-letter-discrete-refinement.md) then carries both discrete quotient flags and the tested spectator factors.

## Redesigned carried complements

For each physical complementary hyperplane $K$, choose an integral functional $h_K$ on the indicated quotient lattice with value zero on the edge labels inside $K$ and value $\pm1$ on every marked generator outside $K$, including the added generator. On the old oriented edges, the signs are constrained to annihilate the retained triangle residuals. The replay checks existence for all 180 choices of row and hyperplane by enumerating the finitely many crossing-edge signs; on a new free generator its value is assigned directly. If the added generator is $v_e+\epsilon v_f$, its value is the same signed combination. These functionals are generally **not** the vertex-difference functionals of the old graph model. This is how the construction avoids the [fixed-projection obstruction](sixteen-letter-ten-label-extension-obstruction.md).

The same signed complement $Y_K=\bigwedge^\bullet\ker h_K$ works for every outside partner with that carried partition. Its projection onto an outside ideal is a unit retraction, since the value of $h_K$ on that line is a unit. Four compatible frame functionals evaluate diagonally with units on the four frame vectors. They give one integral splitting into those literal axes and their common kernel, and their occupation projections commute. In a selected product of two triangles, each functional vanishes on the other triangle's factor; subtracting the indicated literal axes from a leftover basis places that basis in the common kernel, integrally. Thus the selected signed maps and intrinsic discrete steps live on the same product decomposition. The signed nesting and depth-$a$ leakage $a/4$ follow as in the ten-label proof. The actual vertex stabilizer transports the chosen functionals by permuting the regular copies; it does not reset them to an old complement.

The construction therefore enlarges the selected signed comparison by one physical observation. The other four observations, full linear descent, native signed fine-score products, and the original unbalanced comparison remain open.

For the stated eleven-label alphabet, among linear physical relabelings this stabilizer is exactly the site-permutation group. The four omitted forms are $15+e_i$ in binary notation and form a basis, since $I+J$ is invertible in size four over $\mathbf F_2$ with $J$ the all-ones matrix. A linear relabeling preserving the eleven labels must permute that complementary basis; all 24 possibilities are realized by the literal site permutations.
