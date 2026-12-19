# A simultaneous signed product on the ten graph observations

There is one integral signed model for the four literal bits and their six pair parities. It realizes all balanced triangle/spectator comparisons and complementary-triangle products within these ten labels, including the selected native signed projections and both discrete quotients on rational grids. All independent four-form frames in this family have the uniform positive word diagram and genuinely commuting literal bit projections. The physical vertex action on these ten labels carries the complementary partitions and maps. The five other nonzero binary linear observations are not included; this is not the full signed sixteen-letter comparison.

## Two quotients of the integral edge lattice

Use five vertices $0,e_1,e_2,e_3,e_4$, with the ten physical labels their binary differences. Let $v_{ij}$, $i<j$, be the free oriented-edge generators. The boundary sends $v_{ij}$ to $e_j-e_i$ in the vertex root lattice. Its kernel has integral basis
\[
  y_{ij}=v_{0i}+v_{ij}-v_{0j},\qquad 1\le i<j\le4 .
\]
Thus the triangle residual for $0ij$ is $y_{ij}$; for $ijk$ it is $y_{ij}+y_{jk}-y_{ik}$. Start with the free edge lattice and quotient by the listed triangle residuals in either of the following sets:
\[
  R_3=\{012,014,023\},\qquad R_4=\{014,024,034,123\}.
\]
Write $L_R$ for the quotient. Both quotients are free. In $R_3$ the surviving cycle basis is $a=y_{13}, b=y_{24}, c=y_{34}$. The seven broken residuals are
\[
  013:a,\quad 024:b,\quad 034:c,\quad 123:-a,\quad
  124:b,\quad 134:a+c,\quad 234:c-b.
\]
In $R_4$ use $a=y_{12},b=y_{23}$ and $y_{13}=a+b$; the six broken residuals are $a,a+b,b$, on $012,013,023$ respectively, and again on $124,134,234$ respectively. Each broken residual is primitive. Any two broken residuals in complementary triangles span a primitive rank-two sublattice. For $R_3$ the pairs to check are $013/024,013/124,013/234,024/123,024/134,034/123,034/124$, each with a unit minor. For $R_4$ equal residuals occur only on triangles sharing an edge and hence not complementary; two different residuals form a basis. The [exact replay](../../computations/check_sixteen_letter_ten_label_signed.js) checks these tables and all graph frames.

## Positive diagrams and their product weights

On $\bigwedge^\bullet L_R$ mark edge $ij$ by the exterior ideal of the line of $v_{ij}$. A graph forest extends to a spanning tree and its edge basis splits integrally from the cycle kernel, in both quotients. Thus independent binary lists are primitive coordinate occupation diagrams. For a graph triangle with independent spectators, keep two triangle edges and the spectators as forest edges. If the third edge's residual vanishes, its triangle has the full exterior diagram of a plane with three lines. Otherwise the primitive residual completes its three active directions to independent coordinate directions. For two complementary triangles the corresponding construction uses a forest of four edges and as many as two broken residuals. Their primitivity checked above is precisely what makes the two triangle diagrams a literal tensor product. There is no six-cycle on the five vertices. These statements concern the integral cuts, so all the indicated decompositions survive base change.

Take all 120 vertex permutations of each block, with one copy per permutation. Their respective ranks are $2^7$ and $2^6$, so their rank weights are $2/3$ and $1/3$. The action permutes vertices and carries oriented generators, including the orientation signs, to those in the transported quotient. It acts through genuine physical relabelings of the ten observations. In $R_3$ exactly three of ten triangles are retained and exactly one of fifteen unordered complementary pairs is jointly retained. In $R_4$ these counts are four and three. Since the vertex action is transitive on each family, a triangle is retained with probability $1/3$ and a complementary pair is jointly retained with probability $1/9$. The indicators of retention for a complementary pair are thus independent. In each retained plane, its exterior degrees give an empty scalar, a two-dimensional three-line diagram and a full scalar. In a broken triangle the three independent occupation signs are fair. Mixing gives exactly the native type weights, and the independent retention indicators give the complete complementary product weights. Both spectators split integrally in each block. This proves the full positive zero-cut product on the ten observations. The [intrinsic grid refinement](sixteen-letter-discrete-refinement.md) gives the two discrete flags on the same integral diagrams, using independently indexed parameters for actual physical triangles.

## One shared signed complement per actual partition

Let $K$ be the actual hyperplane of form labels of a carried complementary partition. Give vertex $i$ its value $k_i\in\{0,1\}$ under the defining binary functional, and set
\[
   h_K(v_{ij})=k_j-k_i .
\]
The functional factors through the graph boundary, hence through either quotient. A mark with its label in $K$ has value zero; every edge outside $K$ has value $+1$ or $-1$. The exterior subspace
\[
   Y_K=\bigwedge^\bullet\ker h_K
\]
is therefore a single integral complement to the upper ideal of **every** edge outside $K$. The projection onto the ideal of any chosen such edge along $Y_K$ restricts to a unit isomorphism on the ideal of any other such edge: both are graphs over the piece with one occurrence of the chosen transverse direction. This construction uses the same $Y_K$ for all partners, not a reset after passage to another chart. It is covariant under the physical vertex action: a common flip of the binary vertex values negates $h_K$ and leaves its kernel unchanged.

For an independent four-edge frame, its four dual hyperplane functionals evaluate diagonally with entries $\pm1$ on the four frame vectors. They split off the literal four directions from their common kernel, and the exterior occupation projections commute. In particular the three original complementary pairings of the four literal sites share one actual signed word-cell decomposition. Each projection preserves all its complementary positive marks. In a selected two-triangle decomposition, the dual functionals vanish on the other factor and on the hidden cycle directions; the projections respect the product factors. The common-complement projections onto the two triangle marks preserve the intrinsic discrete steps (they preserve the third cut). Their restrictions to those steps remain unit. On the bins below the median the complementary cut contains the other bit cut, and on the bins above it is contained there, by the native positive intersection ranks. The leakage is $v-(2v-1)_+$ on the discrete quantile, so integrating gives $1/4$ and the image length modulo $p^a$ is $a/4$ after normalization. These are the selected native signed comparisons, not full continuous score laws.

This provides a common signed structure beyond the [isolated-pair repairs](sixteen-letter-carried-signed-pairs.md) on the ten graph observations. The vertex group preserves those ten labels; it is not the full group of changes of basis on all fifteen. Extending to the remaining labels, retaining the already verified full positive product and relating the result to the original fine signed and unbalanced observations are separate requirements. No total arithmetic degree or complete comparison follows from this finite construction.

The [extension obstruction](sixteen-letter-ten-label-extension-obstruction.md) shows that the five missing observations cannot be attached while leaving these signed projections unchanged and requiring full carried spectator preservation. A solution on all fifteen must change the signed maps, not just append new positive cuts.

By redesigning the signed maps, an [eleven-observation extension](sixteen-letter-eleven-label-signed-product.md) adds one of the five missing binary forms and retains the old positive products. This does not leave the old carried projections fixed.
