# A rank obstruction to monotone tensor constructions

Consider the [eleven-observation exterior model](sixteen-letter-eleven-label-signed-product.md) with the other four physical observations represented by independent new lines. For each of the fifteen observations, form a positive subspace from a finite tensor product of copies of this model by applying a monotone Boolean function to its positive cuts. The function may depend on the observation. Each input copy may be relabelled by a fixed element of $\mathrm{GL}_4(\mathbf F_2)$, applied to all its marks. Allow finite direct sums, normalized rank mixtures, and limits.

**Theorem.** The average normalized modularity defect over the 35 physical triangles is at most $1/21$. If the Boolean function is the same at every observation within a tensor block, the sharp bound is $13/420$. The target defect for the sixteen-letter comparison is $1/12$, so neither construction can reach it. Equivalently, on the convention in which a two-dimensional block of three distinct lines contributes twice its defect, the corresponding bounds on the plane-rank statistic are $2/21$ and $13/210$, below the required $1/6$.

Here a monotone Boolean function means the following operation on subspaces: for each minimal accepted set of positions, take the tensor product of the positive subspaces at those positions and the full spaces elsewhere, then take the sum. This is independent of how any positive subspace is complemented. The theorem does not cover arbitrary functions evaluated using prescribed negative subspaces, or arbitrary new marked subspaces.

## A trace inequality for three subspaces

Let $A_1,A_2,A_3$ be subspaces of a real inner-product space, with orthogonal projections $P_i$, and let $P_{ij}$ project onto $A_i\cap A_j$. The addition map $S:\bigoplus_i A_i\to L$ has in its kernel the span $K_0$ of pair relations $(x,-x,0)$ and their cyclic versions. The only relations among those three families come from the common triple intersection. Consequently $K=\ker S\ominus K_0$ has dimension
\[
 d=\dim\bigl(A_1\cap(A_2+A_3)\bigr)-\dim\bigl((A_1\cap A_2)+(A_1\cap A_3)\bigr).
\]
On the orthogonal direct sum let $C$ have zero diagonal and blocks $(P_i-P_{ij})|_{A_j}$ off the diagonal. For $u\in K$, orthogonality to pair relations gives $P_{ij}u_i=P_{ij}u_j$. Since $\sum u_i=0$,
\[
 \langle u,Cu\rangle=-\|u\|^2-\sum_{i\ne j}\|P_{ij}u_i\|^2\le-\|u\|^2 .
\]
Thus at least $d$ eigenvalues are at most $-1$.

Write $C=Y-X$ for its positive and negative spectral parts. They are positive semidefinite and orthogonal for the Hilbert–Schmidt inner product. Their diagonal blocks agree. Let $D$ be the sum of the squared norms of these diagonal blocks, and let $a,b$ be the squared norms of the off-diagonal blocks of $X,Y$, respectively. Positivity gives $\|X_{ij}\|_{\rm HS}^2\le\|X_{ii}\|_{\rm HS}\|X_{jj}\|_{\rm HS}$: factor $X=R^*R$ and apply Cauchy–Schwarz to $R_i R_i^*$ and $R_j R_j^*$. Hence $a\le2D$ for three blocks. Orthogonality gives $D^2\le ab$. If $C\ne0$, then $a,D>0$, so $(D+b)/(D+a)\ge D/a\ge1/2$. It follows that
\[
 \frac32d\le\|C\|_{\rm HS}^2
   =2\sum_{i<j}\bigl(\operatorname{tr}(P_iP_j)-\dim(A_i\cap A_j)\bigr).
\]
The case $C=0$ is immediate. The equality follows by expanding the square of each off-diagonal block.

## Traces of the tensor cuts

For a fixed physical triangle, choose an inner product in each input that splits its scalar summands orthogonally and makes the three lines in each plane equiangular with squared cosines $1/4$. The metric may depend on the triangle; the ranks do not. If the triangle is retained with normalized weight $p$, its plane-rank contribution is $p/2$, and the count of planes divided by the total rank is $p/4$. Every input pair has four equal occupation cells in a simultaneous linear splitting. Its normalized pair trace is therefore $1/4+p/16$, and for $Z_l=2P_l-I$ its two-point correlation is $\rho=p/4$. Distinct labels determine a unique physical triangle.

Write $f_l$ for the Boolean function at label $l$, with mean $a_l$ and Walsh coefficients $\widehat f_l(E)$ over the fair input bits. The tensor projection is $f_l$ evaluated on the commuting sign operators for that label. Terms of unequal Walsh support disappear from the normalized pair trace, since an unmatched sign operator has trace zero. Also the actual pair intersection has normalized rank $a_l a_m$: use the simultaneous four-cell splittings of the input pairs and the complement independence of the monotone operation. The trace gap is consequently
\[
 \sum_{E\ne\varnothing}\widehat f_l(E)\widehat f_m(E)\prod_{i\in E}\rho_i(l,m).
\]
Parseval gives $\sum_{E\ne\varnothing}\widehat f_l(E)^2=a_l(1-a_l)\le1/4$.

## Averaging the bounds

Each input has exactly 13 possibly retained triangles, each with $p=1/3$: ten graph triangles and three matchings involving the added form. All other triangles contain one of the four independent added lines. A label occurs in at most four possibly retained triangles (three or four for a graph edge, three for the extra form, zero for the four independent forms). Thus $\sum_{m\ne l}\rho_i(l,m)\le 8/12=2/3$, unchanged by a fixed physical relabelling. For each nonempty support $E$, choose one $i(E)\in E$. Use $\prod_{i\in E}\rho_i\le \rho_{i(E)}$ and $xy\le(x^2+y^2)/2$. The average pair trace gap over 105 unordered pairs is at most $15(2/3)(1/4)/(2\cdot105)=1/84$. Each unordered pair occurs in one triangle, so the trace inequality gives an average normalized defect at most $4/84=1/21$.

For a common function all the products of coefficients are squares. Each input has mean $\rho=13/420$ over triangles. A nonempty product of correlations is bounded by the mean of its factors, so the average pair gap is at most $(13/420)/4$. The trace inequality gives the defect bound $13/420$. Taking the Boolean function to be one input bit gives back the original marked input, which attains it. The bounds hold blockwise and therefore for normalized mixtures and limits.

The obstruction already occurs in a single positive triangle statistic. It does not concern what may be obtained by changing the marked subspaces or introducing genuinely mixed integral maps rather than taking monotone tensor expressions.

The [finite exterior-threshold analogue](sixteen-letter-exterior-threshold-obstruction.md) treats a single exterior degree and arbitrary thresholds without assuming independence of the resulting occupation signs.
