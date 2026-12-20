# Tensor products of polynomial subobjects on the original marks

**AP-006.8b · F0.7a / F0.7b.** On disjoint registers in the [function-field construction](function-field-from-the-metric-degree.md) we prove the product rule for degree, specialization and height. Both inputs may use arbitrary finite systems of equations on the original marks and their supported word motions. They may use **the same varying scalar** $t$ in both factors. They need no common split into cells within either factor. The coefficient-degree distributions convolve. The full height formula extends to square-integrable filtrations by a two-sided bound on approximation by finite degrees.

The product is the intersection of the actual row and column conditions. It is exact on the generic subquotients. In the scaled local windows specialization gives exactly that intersection on the two specialized factors. All statements use the measured arithmetic system of [AP-006.7](elliptic-arithmetic-system-and-moving-primes.md). The external consistency input for the original balanced marks remains. No tensor functional from the elliptic RH manuscript is an input.

## 1. Disjoint registers

Here are the placement hypotheses and their realization. They distinguish products from formal tensor symbols.

Use the same system at all stages with $k_j=1$ in AP-006.8a. Take an inexhaustible supply of independent copies of each finite alphabet used. We allow all the finitely supported scalar diagrams of [AP-006.3](balanced-tests-and-all-physical-flags.md). A diagram on a finite set of letters means one on their joint word space. It can use arbitrary signed physical flags, including rank limits of their cuts on that support. Include the integral arrows of [AP-006.4b](permutation-arrows-and-arithmetic-volume.md) for motions supported on those letters. Use simultaneous word levels and the same ultrafilter. Include the physical permutations of the copies, and carry the chosen motions under those permutations.

The following elementary product law is needed **before** passing to the logarithmic scale. If $U$ is on one set $I$ in $m$ rows and $V$ on a disjoint set $J$ in $l$ rows, then
$$
 U\boxtimes V=(U\boxtimes Y)\cap(X\boxtimes V),\qquad
 |U\boxtimes V|=|U|\,|V|.                                            \tag{1}
$$
Here $X,Y$ are the respective whole ambient powers. In this section and below $|\cdot|$ denotes total rank. The first strip imposes $U$ in each column of an $m$ by $l$ array, and the second imposes $V$ in each row. This is the scalar product test of AP-006.3. We explain why it persists with supported group coefficients.

Choose the finite permutation groups in AP-006.4b to include the full word permutation groups on each finite family eventually, by increasing the finite set of physical letters. At a finite stage the groups used on $I$ and $J$ act on separate factors and their product embeds. In the regular sum decompose the coordinates into cosets of this product. Remove the common physical permutation of a coset. In coordinates $(g,h)$ in the product, the inputs of the first formula are $g$ applied to its marks, and the coefficients translate only $g$. They are the same in every $h$ column. The other formula is the transposed construction on $h$. Thus the two strips on this coset give the scalar rectangle with the enlarged row counts, on disjoint physical supports. The normalized rank identity follows on each coset by the scalar test. It passes to the limit for all the generated rational expressions by the rank construction of AP-006.4b. One can equivalently use the uniform primitive approximation there before passing to the rational operations. No factorization of local indices was used. The [further enlargement AP-006.6](integral-refinements-and-fields-of-flags.md#4-simultaneous-limit-and-preservation-of-the-old-graphs) preserves these old computations.

For constants $\mathcal C$ take the rank closure of all fixed generated diagrams just described. They have height zero. Form $\mathcal R$ as in AP-006.8a, and take its full rank closure. The independent physical permutations preserve this system and its polynomial degree $c$. The action on subobjects here includes conjugation of the coefficient arrows. A **register** on $I$ uses the subobjects fixed by every finitary permutation of like copies outside $I$. If desired take just the rank closure of its finite-degree fixed subobjects, which we do below. In particular every fixed constant on $I$ is included. This convention permits the largest constant and smallest constant operations of AP-006.8a to be made in the **one global system**. Those operations commute with the permutations, so their outputs on an invariant input are invariant constants. Sums, intersections and the structural linear operations preserve the register by continuity and the finite-degree rules. Coordinate projections cannot increase $c$.

Equation (1) holds in these registers. Indeed at each fixed logarithmic stage, scalar rational matrices depending on that stage are still ordinary rational matrices. Thus the product identity persists for expressions of finite disjoint support after the second limit. A constant can be approximated in rank by finite supported diagrams. A finite polynomial expression using such constants can be approximated by making these substitutions, since each fixed operation, including the moving matrix image, is rank continuous with bounds uniform in its coefficients. Hence every object under consideration has finite supported approximants. For two invariant objects on disjoint $I,J$ move the extra supports of their approximants separately to disjoint fresh copies avoiding $I\cup J$. The errors are unchanged. This proves (1) by continuity. The same argument applies to any fixed finite list on each side.

As in [AP-004.1, Section 6](adelic-subquotients.md#6-intrinsic-tensor-operations), tensoring in (1) preserves intersections, sums, images and kernels in either variable. For instance the kernel of a coordinate projection on the rectangle is the rectangle on its kernel. The image is contained in the rectangle on its image and has the required rank. Graphs and then quotients give the exact bifunctor. Explicitly the product of $S/S'$ and $T/T'$ is
$$
               (S\boxtimes T)/(S'\boxtimes T+S\boxtimes T').
$$
The two orders of applying morphisms agree by imposing the two graph conditions on the four input and output blocks. Projection onto the input is onto by exactness in each direction and the other blocks determine the composite. The same proof applies to constants, whose rectangles are constant by submodularity. Associativity and swaps are the identities of slice conditions on arrays. For repeated use of a register take independent placements first, retaining the tags of [AP-006.6](integral-refinements-and-fields-of-flags.md#6-the-original-overlap-and-the-role-of-the-tags). In the opposite categories the exact product on quotients is the quotient by the sum of the two strips.

## 2. The coefficient theorem

Use $K_n,k_n,U_i,D_i,d_i$ of [AP-006.8a](function-field-from-the-metric-degree.md#3-constant-coefficients-upper-approximations-and-duality). Suppose $U,V$ are of finite degree. Then
$$
 \boxed{\quad k_n(U\boxtimes V)=
   \sum_{i,j\ge1}(n-i-j+2)_+\,d_i(U)d_j(V).\quad}                    \tag{2}
$$
Equivalently the degree $i-1$ distribution with masses $d_i$ on either side gives the distribution on the product by convolution. In particular
$$
                  c(U\boxtimes V)=|V|c(U)+|U|c(V).                   \tag{3}
$$
These are sums of nonnegative terms. The product has finite degree by submodularity on the strips. We give the proof of (2) to account for the common parameter in both factors.

Filter $K_n(U)$ by the degree of the input generators, keeping all available shifts,
$$
 F_i K_n(U)=\sum_{b=0}^{n-i}z^b K_i(U)
                \qquad(1\le i\le n),\qquad F_0=0 .
$$
There is a canonical identification
$$
             F_i/F_{i-1}\simeq D_i(U)^{\,n-i+1}.                      \tag{4}
$$
Indeed send the summands to the shifted copies. This factors through $D_i$ and surjects onto the graded piece. The sum of the proposed ranks is exactly $k_n(U)$ by AP-006.8a, (3), so every surjection is an isomorphism. The maps of graded pieces induced by multiplication by $z^b$ just shift the copy indices when the target degree allowance is increased by $b$.

The coefficient space of the rectangle is the intersection of the two coefficient conditions on the same polynomial string, since $K_n$ preserves intersections and repeated rows. Impose first the condition $K_n(U)\boxtimes Y$. By [AP-006.8a, (8)–(9)](function-field-from-the-metric-degree.md#4-polynomial-kernels) the other condition is the vanishing of a finite or countable family of polynomial maps
$$
                   P(z): Y\longrightarrow Z
$$
on the second index, with constant coefficients and constant target subquotients. To see the form of a single map in (9), take $Z=Y^{D+1}/E$ and use the column $(1,z,\ldots,z^D)$ followed by the quotient. Use the decreasing upper approximants there for the general $V$.

For a map of degree $D$ these conditions act from $K_n(U)\boxtimes Y$ to $K_{n+D}(U)\boxtimes Z$ and preserve $F_i$. On (4) they act by the identity of $D_i(U)$ times the ordinary polynomial coefficient calculation in the second variable. Thus the graded piece of the joint kernel is contained in
$$
                         D_i(U)\boxtimes K_{n-i+1}(V).                \tag{5}
$$
We used exactness for constant subquotients and rank continuity for decreasing intersections. Conversely, polynomial multiplication sends
$$
                 K_i(U)\boxtimes K_{n-i+1}(V)
$$
into the joint kernel in $F_i$. Indeed it is the convolution of coefficient lists and the equations on either side commute with the shifts in the other list. Its image in (4) is exactly (5) by the quotient $K_i(U)\to D_i(U)$ and exactness of the product. This proves equality without assuming that taking a kernel always commutes with passing to graded pieces. Sum the ranks in (5) and use (3) of AP-006.8a to obtain (2) and (3).

The proof applies also in the opposite category. For clarity, the upper approximants and (9) there require the opposite first-coordinate test. In the original category its premise is $v_n B\subset C$ with $B,C$ constant. At the unit window at two this implies that the first coordinate copy of $B$ lies in $C$, by exactness for constants. Subtract this term and divide by $t$ to recover the other coordinate copies. The rank identities and equality of the two degrees were proved on both sides in AP-006.8a. Thus, for the sum of the strips, (3) on the opposite quotients gives
$$
 c\big((U\boxtimes Y)+(X\boxtimes V)\big)
                =(l-|V|)c(U)+(m-|U|)c(V).                           \tag{6}
$$

## 3. Specialization and whole grids

Adding (3) and (6) gives equality in the submodular bound for the strips. Since $h=c$ on every object involved, the [excess intersection inequality](elliptic-arithmetic-system-and-moving-primes.md#4-the-height-and-the-augmented-inequality) forces, on **every** measured place and window,
$$
       (U\boxtimes V)[a,b]
          = \big(U[a,b]\big)^{\oplus l}\cap
                                \big(V[a,b]\big)^{\oplus m},          \tag{7}
$$
with rows and columns in their indicated order. The sum of the strips is preserved too. The defect is zero individually at each place by strict positive length. No depth-dependent choice of a generic subobject is involved. Both equalities extend in rank to the specified registers because specialization at fixed width and the lattice operations are continuous.

Here is the stronger assertion needed when thresholding a sum of scores. Use increasing finite chains $U_0=0\subseteq\cdots\subseteq U_a=X$ and $V_0=0\subseteq\cdots\subseteq V_b=Y$ of finite-degree cuts. Write
$$
 p_i=|U_i|-|U_{i-1}|,\quad h_i=c(U_i)-c(U_{i-1}),
 \qquad q_j=|V_j|-|V_{j-1}|,\quad k_j'=c(V_j)-c(V_{j-1}).
$$
For an initial set $D$ of the product order, take the sum $Z_D$ of the rectangles for $(i,j)\in D$. Then
$$
            |Z_D|=\sum_D p_i q_j,\qquad
            c(Z_D)=\sum_D(h_i q_j+p_i k_j').                         \tag{8}
$$
All joins and meets on the grid specialize exactly.

For the rank formula use the two-chain grid of the two strips. For example, on adding a rectangle in decreasing order of its second corner index and increasing order of its first, its intersection with the preceding sum is the rectangle cut out by the previous first index and its own second index. The preceding sum lies in the preceding vertical strip, and the previous corner supplies the entire intersection. This computes ranks using (1), and proves the upper bound for $c$ in (8) using (3) and submodularity. Rank also gives that the grid respects intersections by inclusion and the valuation formula.

For the lower bound write $S_i=U_i\boxtimes Y$, $T_j=X\boxtimes V_j$. Successive submodularity with the $S_{i-1}$ gives
$$
     c(Z_D)\ge\sum_i \left[c\big((Z_D\cap S_i)+S_{i-1}\big)-c(S_{i-1})\right].
$$
The object inside is $B=S_{i-1}+(U_i\boxtimes V_j)$ for the last column $j$ in row $i$, using $j=0$ if empty. Apply submodularity to $B,T_j$. Their intersection is $U_i\boxtimes V_j$ and their sum is $S_{i-1}+T_j$. Formulas (3) and (6) now give exactly the desired lower contribution $h_i |V_j|+p_i c(V_j)$. This proves (8). Since $c$ is modular on the grid, all its meets and joins specialize by the same zero-excess argument as in (7).

The conclusion about specialized grids extends to finite chains in the rank closures. Approximate a chain by finite-degree cuts and restore nesting by cumulative sums. The same calculation then passes to the limit at fixed width. It gives operations on these actual specialized inputs, including their intersections before taking a quotient.

## 4. The height of the product of arbitrary filtrations

For filtrations $F$ of $X$ and $G$ of $Y$, write $F\otimes G$ for addition of the scores on disjoint factors in the rectangular array. For finite steps it uses the rectangles $U_i\boxtimes V_j$ and the levels given by the sums of scores. Use total rank units throughout, and set $c(F)=\int c(F_t)\,dt$. We claim
$$
             \boxed{\quad c(F\otimes G)=l\,c(F)+m\,c(G).\quad}        \tag{9}
$$
This holds on the full square-integrable flag spaces of the registers, including infinite heights. The row counts in this assertion are positive. Dividing by $ml$ gives plain addition in probability units.

We recall the metric facts used to take limits. For finite grids the joint displacement law for two products is the convolution of the two displacement laws in the factors, in probability units. Indeed take the two-chain grids separately in each factor. The ranks of intersections of their lifted initial sets multiply by (1). The grids therefore give the product grid, by the rectangle argument of [AP-003.2, Section 3](independent-integral-products.md#3-why-two-flags-per-block-survive-reduction-together). Equivalently intersection distributes over either grid by the rank equality, and adding the cells in a linear extension gives the products of their masses. This proves the asserted law and also gives simultaneous interpolation on segments. In particular with one factor fixed the squared distances multiply by its total rank. These facts extend by density. We use also
$$
             d_1(F,F')=\int d_{\rm rk}(F_t,F'_t)\,dt .
$$
This is the first absolute moment of displacement. The product satisfies the triangle bound $l\,d_1(F,F')+m\,d_1(G,G')$ for the change in both factors. Height is lower semicontinuous for $d_1$ by almost everywhere subsequence extraction on levels and Fatou's lemma. It is convex on segments by the layer proof of AP-006.7. For finite flags with finite-degree levels, integrating (8) gives (9). The constants at the full and empty levels are zero, and the sums of the increments $h_i$ and $k_j'$ are zero. Thus translating one chain by the score of a cell in the other does not change its integrated contribution.

### Two-sided bounded degrees

Call a subobject $S$ bounded in degree by $n$ on both sides when $S_n=S$ and $(S^\perp)_n=S^\perp$, in the notation of AP-006.8a. This says that all degree masses on each side occur at degrees $<n$. For such an $S$ there is a uniform lower estimate
$$
                       c(T)\ge c(S)-n d_{\rm rk}(T,S)                \tag{10}
$$
for **every** $T$. For $T\subset S$ use $k_n(T)\le k_n(S)$ in (1) of AP-006.8a and the equality at $n$ for $S$. For $T\supset S$ apply the same proof to the opposite subobjects. Combine by submodularity for arbitrary $T$.

A finite sum of objects generated at level $n$ is generated at level $n$, by functoriality of the coefficient spaces for inclusions. Each rectangle on two chains bounded on both sides by $n$ is generated at level $2n$ by (2). Every grid ideal is a sum of rectangles, and its opposite is a sum of rectangles of opposite cuts, using the reversed order. Indeed the complement of an initial set is a final set and the grid in the opposite category uses the opposite strips. Consequently all these ideals satisfy (10) with $2n$.

To construct nested approximations with such bounds fix $s>0$ and minimize
$$
                        c(T)+s\, d_{\rm rk}(S,T)
$$
over the register. There is a least minimizer $P_s S$. For existence the objective is lower semicontinuous, nonnegative and submodular with finite infimum. Take a minimizing sequence with summable errors. Each finite meet has error bounded by the sum of the errors, by submodularity. The increasing limit of the tail meets is a minimizer. Intersections of minimizers remain minimizers, so taking the infimal rank by further meets gives the least one. All these limits use completeness of the register.

If $S\subset S'$, $P_s S\subset P_s S'$. Indeed for $T,T'$ the sum of the distances to $S,S'$ cannot increase upon replacing $T,T'$ by $T\cap T',T+T'$ respectively. In the distance formula the rank terms cancel, and
$$
   |S\cap T|+|S'\cap T'|
       \le |S\cap T\cap T'|+|S'\cap(T+T')|
$$
by modularity and inclusion. Apply this to the two least minimizers, and use submodularity of $c$. The endpoints are fixed. Every output $T=P_s S$ is bounded on both sides by each integer $n>s$. Indeed replacing $T$ by $T_n$ saves at least $n(|T|-|T_n|)$ in degree by (2) of AP-006.8a. Its distance penalty increases by at most $s(|T|-|T_n|)$. Thus $T=T_n$. The same argument in the opposite category uses equality of the degrees. The opposite candidate corresponds to an allowed superobject here by the constant hull construction.

### Passing the height identity to the limit

Let $c(F)<\infty$. Take finite-step approximations $F^{(n)}$ with finite-degree levels, $d_1(F,F^{(n)})=o(1/n)$ and $c(F^{(n)})\to c(F)$. Clip to sufficiently large intervals and sample each fine mesh interval at a level whose degree is at most the interval average plus a prescribed small error. Monotonicity of the levels bounds the integrated rank error on the clipped interval by the mesh times the total rank. Lower semicontinuity then gives convergence of heights.

On these finite chains apply $P_{n-1/2}$ at every level to obtain $F[n]$. It remains a flag and
$$
 c(F[n])+(n-1/2)d_1(F[n],F^{(n)})\le c(F^{(n)}).
$$
First this forces convergence to $F$ in $d_1$. Lower semicontinuity then forces $c(F[n])\to c(F)$ and **$n\,d_1(F[n],F)\to0$**. Do the same for $G$ when both heights are finite. The finite product identity and lower semicontinuity give the upper bound in (9). Apply (10) with $2n$ at each level of $F[n]\otimes G[n]$. The integrated error tends to zero by the product distance bound. This proves the reverse inequality. A passage to the limit using just lower semicontinuity would give only the upper bound.

Finally, finite height of $F\otimes G$ forces finite height of each factor. Project onto a single row of the second factor. The projection commutes with the sums of rectangles by exactness, hence gives $F\otimes g$ where $g$ is the corresponding one-row image flag of $G$. Projection cannot increase height and extends to flags by contraction on the level distances. Use $N$ independent fresh copies $g_i$ in place of $g$. Their product flags with $F$ have the same height by symmetry. On the common grid, averaging the scores of these $N$ products gives $F$ plus the independent average of the $g_i$. These are ordinary sums on a common distributive grid, by the disjoint product rule, first on finite levels and then by completion. Equivalently take successive geodesic averages there. The variance of the last average is the variance of $g$ divided by $N$. The resulting flags converge to $F$ shifted by the scalar mean of $g$. Convexity, lower semicontinuity and translation invariance give $c(F)\le c(F\otimes g)$. Exchange the factors for $G$. This finishes the proof.

## 5. Scope and verification

In particular both coefficient systems can be built from all the reported partitions on the sixteen letters, their signed profiles and the three [supported overlap arrows](conditional-maps-on-the-original-marks.md#3-three-descriptions-on-sixteen-letters), placed on the two independent registers. One can change copies by constant isomorphisms. Their graphs preserve the coefficient spaces by applying the same map to every coefficient and using the inverse. The product construction on the actual subobject systems is compatible with simultaneous transport of the diagrams. Equations (7)–(8) compare the actual specializations, at all depths and all measured places allowed by the scaled construction. The concentrated and dispersed prime examples of AP-006.7 still apply.

The [exact computation](../../computations/check_polynomial_height.py) checks (2) independently on 54 coefficient spaces by solving the two joint systems of polynomial equations and comparing dimensions with the convolution computed on the factors. It also compares (8) with primitive Plücker degrees for all twenty initial sets of a three-by-three grid, and checks the fourteen scalar systems of AP-006.8a. These are tests of the finite algebra. The approximation and real-rank arguments are paper proofs.

This gives a tensor law with arithmetic for the indicated scaled geometry. The registers use separate physical supports. The window theorem concerns specialized generic inputs and grids. It does not assert a tensor operation on every unrelated modified local object. No conclusion that the height is a maximal extension, or that a lifted minimizer is global on a larger ambient cone, is needed or asserted. In particular this does not discharge the simultaneous digit theorem in the elliptic application or supply the original balanced numerical tests independently.
