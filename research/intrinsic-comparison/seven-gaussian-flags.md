# CP101-F. Seven Gaussian filtrations on one integral coefficient

15 December 2026 · Main/D, F0.7b · [CP-101](../../checkpoints/CP-101-witt-grids-and-seven-flags.md). [CP100-F](mixed-parity-and-capped-degree.md) excludes exact preservation of the within-plane step incidences of [T08](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/13f0107c7867357e07616d4e23a65e3d368a3204/checkpoints/CP-T08-noncommuting-entropy-filtration-and-joint-defect.md) on the seven binary labels. Here we change the incidences and test a different representation on all seven at once. We use the determinant and entropy arguments of [CP099-D1–3](parity-powers-and-entropy.md), including the contributions of T08 and S16-L. The targets are the independent product, rank, degree and column laws isolated from Alpöge, Anonymous and Claude in [CP096](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md). No general existence theorem is used.

## Claims and restrictions

Let $h=\log 2$. The model below has seven singleton filtrations $X_a$ indexed by the nonzero binary triples, with a genuine action of $\mathrm{GL}(3,2)$. On every binary basis of labels the three have a simultaneous integral splitting and independent centered Gaussian rank law of variance $h$ in the limit. Thus all their independent sums are available **with the chosen presentation retained**. In each such basis, arbitrary positive linear combinations have exactly the Gaussian joint laws prescribed by that common basis. Within a basis, reductions preserve every diagram of the coordinate steps made by joins and intersections. With five tensor copies, on the whole family of nonnegative combinations across different bases we obtain a common nonpositive additive determinant degree satisfying the elementary entropy, injection and cut tests, and both the successive-column and weighted column inequalities. All these estimates use the same coefficient, metric and prime indices. With 35 copies the column and elementary degree estimates here cover the seven singleton filtrations, their positive multiples and shifts. We use both sizes to distinguish the range of the entropy proof from the size of the addition error.

The missing identity can be quantified. For any three distinct labels $a,b,c$ in a binary plane, write $X_a+X_b$ for the filtration adding the weights in an adapted basis. With 35 copies and the rank-filtration distance,
$$
       \frac1{16}<
       \frac{\operatorname{dist}(X_a+X_b,X_a+X_c)^2}{h}
       <\frac23 .                                                   \tag{1}
$$
With five copies the squared ratio is between $2/7^5$ inclusive and $1.7$ exclusive. The desired answer here is zero, while a common diagonal assignment with pair independence gives 2. Thus genuine noncommuting examples can recover a substantial part of this comparison. The positive lower bound in (1) is for this example. CP100-F concerns a different defect and does not imply it.

There is no claim of the full action on arbitrary partitions, independence for all generated supports across different presentations, compatibility of arbitrary joins after reduction, or Gaussian pair laws across all composite filtrations. In particular these sums do not descend to well-defined full partition objects. This limitation also prevents identifying this coefficient with the grid rank of CP101-R.

## 1. The coefficient

Take the constant four-point function lattice, quotient by the constants and use the projected Euclidean metric. This is the dual of the trace-zero lattice with its point metric. In the classes of the first three point vectors the Gram matrix, after a scalar factor $4^{1/6}$ on lengths, is
$$
                 G=4^{1/3}(I-\mathbf 1\mathbf 1^t/4).
$$
It has determinant one. The metric choice is explicit. Write $V$ for this rank-three lattice and $L=\bigoplus_{j=0}^3\bigwedge^j V$ with its orthogonal exterior metrics. The rank is eight. In every exterior degree the full covolume is one, by taking exterior powers of a determinant-one basis change. For each binary label take the vector $v_a\in V$ with the same $0,1$ coordinates. Give the principal exterior ideal $v_a\wedge L$ sign $+1$ and the remaining quotient sign $-1$. This means a filtration, without a preferred complement.

Every independent binary triple has integral determinant $\pm1$. Of the seven dependent triples, six span planes over $\mathbf Q$ and the three vectors $110,101,011$ have determinant of absolute value 2. One can check directly by the determinant formula on the 35 unordered triples. The [checker](../../computations/CP-101/check.py) enumerates all orders. Any independent triple therefore splits the three filtrations in the basis of subset wedges. The signs in this basis are exactly three independent signs, one for each membership bit. At a dependent triple spanning a rational plane, the pair sum of the two sign filtrations is the same for any pair. Indeed its levels $2,0,-2$ count membership of both, one or neither plane letters. The top space is generated by the top wedge of the plane and the middle step by the plane itself. Any pair is primitive since it extends to an independent binary triple. At the exceptional triple all three signs can be simultaneously split over $\mathbf Q$, with independent rank law there. This particular splitting fails at 2.

## 2. Products, symmetry and Gaussian ranks

Take $b=5$ or $b=35$ copies. On the $j$-th copy precompose the labels with a uniformly sampled $g_j\in\mathrm{GL}(3,2)$ independently. Take the tensor lattice of the copies and the orthogonal direct sum over **all** choices of the $g_j$, with equal multiplicities. A label has a count $k$ of positive signs in an adapted tensor basis. The filtration for any increasing function of $k$ is well defined, since changing a complement only adds terms with more positive signs. Write $S_a=(2k-b)/\sqrt b$ for its first standardized score.

To obtain precisely Gaussian marginals, in addition sample independent uniform $u_a$ on $(0,1)$ for the seven labels. Let $p_k=2^{-b}\binom bk$, $s_k=\sum_{l<k}p_l$ and set
$$
          X_a(k)=\sqrt h\,\Phi^{-1}(s_k+u_a p_k),                  \tag{2}
$$
where $\Phi$ is the standard normal distribution function. In finite approximations take all dyadic cells of the seven uniforms of a fixed mesh, replacing the right side for each $k$ by its conditional average over its cell. These averages remain ordered. They converge in mean square by approximation of each of the finitely many square-integrable quantile functions by dyadic step functions. The action of a label change $a\mapsto ga$ permutes the samples by $g_j\mapsto g_j g^{-1}$ and $u'_{ga}=u_a$. It is a lattice isometry and gives a genuine group action.

For any fixed independent binary triple the three sign arrays in the split basis are independent even conditionally on the relabelings. The three uniforms are independent. In each coordinate the mixture of the uniform distributions on the contiguous intervals of lengths $p_k$, with weights $p_k$, is uniform. Thus the joint Gaussian assertion follows with the stated covariance. Pair and triple intersections at arbitrary thresholds have their exact product probabilities. For example, on any independent triple the intersection at the three zero thresholds has rank $1/8$. The equality for arbitrary sums of the three weight lists in that presentation follows by the same joint law. A step at any threshold is a coordinate subspace in the integral tensor basis, so both intersection and sum of these steps commute with every prime reduction within that basis.

For a nonnegative linear combination in this basis, a step is independent of the particular common adapted basis. One can write it as the sum of all intersections of the individual steps whose weighted thresholds reach the specified value, using the finite lists of weights. Equivalently, on each tensor layer order the basis by the total score and refine ties compatibly with replacing a lower letter by a higher one whenever this increases the score.

## 3. Degree and the ordering required for the weighted estimate

The lattice $L^{\otimes b}$ is stable in the covolume-one normalization. Each tensor of fixed exterior degrees is a volume-one summand. In degrees 1 and 2 the actions of $S_4$ are the standard three-dimensional representation and its sign twist. A commuting operator on the standard representation is scalar, since the four projected point vectors are permuted and the stabilizer of each fixes just its own line. The degrees 0 and 3 are one-dimensional. The product group on each tensor summand again has scalar commutant by expanding on the other tensor factors. Thus each is real irreducible. The minimal-slope sum argument of CP099-D3 proves stability, and the same projection proof there gives stability of the orthogonal sums. The determinant degree on any rational row subspace is the negative log volume of its saturated lattice divided by ambient coefficient rank. It is nonpositive, invariant under the indicated isometries, and additive. [CP097-L](finite-rank-defect-bridge.md) or the injection and cut proof in CP100-D with correction zero gives the stated matrix inequalities and finite prime sums.

### The ordering issue and the actual elementary family

The nonlinearity of (2) matters. The relative importance of two letters under a replacement can depend on the counts on the other copies. A fixed per-copy triangular change need not respect the order of every tensor word.

For $b=5$ we can pay for arbitrary orderings. For $b=35$ we will use a triangular calculation only for singletons. Both estimates hold for the **whole sample sum**. The weight matrix may couple the rows and need not be chosen separately on each relabeling.

In the notation of CP099-D2, given any full-row-rank integer matrix $B$ and one adapted unimodular basis in each group, let $d$ be the coefficient rank and $\ell_{ia}$ the log Gram–Schmidt lengths of the basis sorted in descending filtration order. The proof there gives a greedy basis $I$, column fractions $m_i=|I_i|/d$ and a supported weight matrix $w$ with row sums one, column sums $m_i$ and the shift subgradient property. It gives
$$
 \sum_p(\log p)(J-\Delta_p)
 \le C(B,w)-\tfrac12\sum_i H(m_i)+
                d^{-1}\sum_i\sum_{a\in I_i}\ell_{ia}.              \tag{2a}
$$
Here $J,\Delta_p$ maximize the sum of column weights divided by $d$, respectively without and with subtracting the minor valuation in the numerator, $H$ is binary entropy in nats, and $C(B,w)=\sum w_{ji}\log(|B_{ji}|/w_{ji})$ omitting zero weights. For both sizes we show the top fraction $u$ of each list of lengths has normalized sum at most $H(u)/2$. Applied to initial segments this proves the elementary degree bound, since a coordinate lattice in a unimodular basis is saturated. Combined with stability it supplies the hypotheses of CP099-D1 for the successive-column inequality, using the true prime-weighted saturation lengths. Applied to arbitrary selected subsets it absorbs the last term of (2a).

### Five copies, arbitrary nonnegative combinations

For a single label or pair complete to a fixed ordered binary basis before sampling. The adapted basis is the tensor of the three-letter wedge bases sorted by the actual total score, also when the ordering varies with all the counts. Regard its real matrix as a map from a standard orthonormal source. The sum of any $k$ log Gram–Schmidt lengths is at most the sum of the $k$ largest log singular values. Indeed each selected length can only increase if orthogonalizing against the earlier **selected** columns alone. Their product is then a $k$-volume bounded by the norm of the $k$-th exterior power. This proof includes sorting ties and permutations mixing orthogonal sample layers.

In units $u_0=(\log2)/24$ the three logs on the rank-three coefficient are $12\log_2\lambda-16$ for the eigenvalues $\lambda$ of $M^t(4I-\mathbf1\mathbf1^t)M$, where the columns of $M$ are the relabeled basis. Their sum is zero. On all eight wedge positions the list thus consists of two zeros and the three opposite pairs. The 168 ordered bases give the following three possibilities.

| Characteristic polynomial | Count | Upper bounds on the three absolute logs in units $u_0$ |
| --- | ---: | --- |
| $(x-2)(x^2-8x+8)$ | 72 | $4,14,18$ |
| $(x-4)(x^2-7x+4)$ | 72 | $8,25,17$ |
| $(x-1)(x-4)^2$ | 24 | $16,8,8$ |

The counts follow by enumerating the ordered triples and the bounds by enclosing the roots with rational endpoints and comparing twelfth powers. Singular values multiply under tensor product. Each symmetric pair may be enlarged before adding the independent scores, since a variable taking the two smaller values is a conditional expectation of a random choice between the two larger values. The maximum sum over a fraction $u$ can only increase under this operation, by pulling a fractional selection back along that coupling.

### Thirty-five copies, singleton scores

For a given label, order its completion with the distinguished letter first, and use the same chosen completion before each relabeling. Orthogonalize the three letters in order. In the exterior tensor basis the induced triangular changes replace letters by earlier letters, never decreasing the distinguished count. Resolve ties by a linear extension of these moves. The tensor of the wedge remainders is orthogonal and related to the sorted original basis by a unit triangular change. Hence in this case the log Gram–Schmidt lengths themselves are the sums of individual wedge logs.

For the three original letter lengths let $D_1,D_2$ denote the squared norm and the squared first-pair area in $G$. Then $D_1=4^{-2/3}m$, $D_2=4^{-1/3}q$. The three letter logs are $\frac12\log D_1,\frac12\log(D_2/D_1),-\frac12\log D_2$. Again the wedge lengths have two zeros and three opposite pairs. Enumeration gives the following rounded symmetric lists, in the same units as above.

| $(m,q)$ | Count | Bounds in units $u_0$ |
| --- | ---: | --- |
| $(3,2)$ | 96 | $4,1,4$ |
| $(4,2)$ | 48 | $8,4,4$ |
| $(4,4)$ | 24 | $8,8,16$ |

For instance $2^{19}<3^{12}$ and $3^3<2^5$ verify the two upward roundings in the first row. This calculation does not extend automatically to a sum of the nonlinear scores.

### Entropy certificates and passage to the limit

In each table reduce the counts by 24 and give each of the eight positions of each type that reduced multiplicity. Convolve this integer distribution $b$ times. Its mass is $D=56^b$. At a knot with $a$ positions and total score $s$ in the selected upper tail, test
$$
             2s\log2\le 24 D H(a/D).
$$
The [checker](../../computations/CP-101/check.py) confirms this using outward rational bounds for logarithms at 116 and 543 positive-score knots, respectively. If the lower bound on $-(1-u)\log(1-u)$ is negative from rounding, replace it by zero. The top fraction sum is linear between knots, so symmetry, concavity and the endpoints finish the estimate. The ratio of the two sides at the positive knots is at most $0.999$ and $0.990$ respectively.

For fixed $b$ all finite row diagrams are blockwise on the sample sum. Only finitely many flags, subspaces and integer indices occur per layer. Threshold steps converge in probability since nonconstant combinations in their chosen independent basis have a continuous law. Zero profiles are constant. Ranks of finite diagrams and normalized log volumes therefore converge. If two fixed expressions have limiting rank distance zero then the proportion of layers on which they differ tends to zero, since the rank per layer is fixed. For the weighted maxima only a finite list of full bases per layer is involved, and these maxima separate across the layers. Use the same fixed wedge bases before sorting. Mean-square convergence in (2) implies convergence of the normalized maxima by the Lipschitz bound for the maximum of a finite list of linear forms. Only finitely many primes can contribute in a fixed diagram. Compactness of the supported weight matrices gives a limiting matrix and the subgradient inequalities pass for each fixed shift. Thus the statements persist for Gaussian ranks. We do not extrapolate to unbounded diagram complexity or the whole metric completion.

## 4. How much addition is lost

For finite weighted flags, distance is the root mean square of the difference in a common adapted basis. This depends only on intersection dimensions, which determine the joint distribution. For clarity, the triangle inequality can be seen by splitting the two outside flags simultaneously and using the pivot subsets for each step of the middle flag in that basis. Pivots of nested spaces are nested, by the leading-index characterization. The resulting coordinate flag has at least as large intersections with every coordinate subspace as the original middle flag. Indeed pivots of the intersection occur in the corresponding subset of the pivots. This increases both upper joint tails with the outside flags and preserves marginal distributions. The two cross moments cannot decrease, by expanding the weights as constants plus nonnegative sums of step indicators. Thus replacing the middle flag by its pivot flag can only reduce the two distances. Apply the ordinary Euclidean triangle inequality there. The same argument applies after taking limits.

For the raw scores $S$ compare the presentations $S_a+S_b,S_a+S_c$ on a collinear triple. In each copy the common plane description gives identical sums with probability $6/7$. Here the additive tensor construction on the copies yields the same flag in either presentation, independent of the adapted basis. With probability $1/7$ the full triple is rationally independent, so the two sum lists are simultaneously diagonal and their difference is a centered difference of independent signs. Split both sums in each copy and tensor. Their squared distance is exactly $2/7$ by additivity of centered second moments and averaging. For the quantile scores an all-exceptional layer occurs with probability $7^{-b}$. On it the triple has independently distributed signs and uniforms, so it contributes $2h/7^b$ to squared distance after integrating. In particular there is a strictly positive defect at either finite tensor size.

Write $e_b$ for the root mean square difference between (2) divided by $\sqrt h$ and $S$ on one label. For any independent pair these centered errors are independent. Thus the distance between its standardized sum and the raw sum is $\sqrt2 e_b$. The triangle inequality in both directions gives
$$
 \left|\frac{\operatorname{dist}(X_a+X_b,X_a+X_c)}{\sqrt h}
                   -\sqrt{2/7}\right|\le 2\sqrt2 e_b .
$$
Here the index $b$ on $e_b$ denotes the tensor size. By integrating the normal quantile on each interval and telescoping,
$$
          e_b^2=2-\frac4{\sqrt b}\sum_{k=1}^{b-1}
                           \phi(\Phi^{-1}(s_k)).
$$
The checker certifies $e_5<0.270$ and $e_{35}<0.099$. It uses symmetry and rational upper bounds on absolute quantiles. An odd Taylor polynomial for $\exp(-t)$ on $t\ge0$ is a lower bound by the Taylor remainder. Integrating it verifies the proposed endpoints and evaluating it there bounds the corresponding densities below. Floating point only proposes endpoints. This proves (1) and the stated five-copy upper bound.

As $b$ grows, quantile transport alone has error tending to zero by the central limit theorem and uniform integrability of the squares (the fourth moments are bounded by three). Hence even without requiring the degree and column bounds at larger powers, this family has limiting squared addition error $2h/7$. The exceptional triple must be addressed by a different mechanism. The loss of rank at 2 in the exceptional triple is another issue to keep separate from the simultaneous column bounds.
