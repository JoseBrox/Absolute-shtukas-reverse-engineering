# Integral relations over the space of components

**AP-007.18d.** The integral diagram gives a sheaf of metric lattices over its compact space $X$ of components. The scalar lattice over a point is exactly its attainable value group. For general row spaces we allow integral relations with auxiliary positions, retaining in the limit only those insensitive to replacing their auxiliaries by fresh copies. On a compact set the continuous sections are precisely the uniform limits of such integral tests. This includes gluing different local choices of subobjects. Products on disjoint supports and elimination of witnesses act on the sections.

## 1. Tests with auxiliary positions

Use [AP-007.18a](integral-comparison-before-choosing-a-volume.md) and [18b](multiplication-of-integral-indices-and-the-space-of-components.md), assuming a nonempty volume space. Fix a finite set $s$ of register positions and an arity $a>0$. Use tests $P=(H,D)$ as follows.

* $H$ is a full integral modification in $b>0$ rows, using auxiliary positions disjoint from $s$.
* $D$ is a full integral modification in $ab$ rows on the union of $s$ and the auxiliary positions. The rows are an $a$ by $b$ array. There is no requirement that $D$ be a product.

For an additional test $Q=(K,E)$ form
$$
      \Delta_x(P,Q)=\rho_x(D\diamond K,E\diamond H),\qquad
      c_x(P)=v_x(D)-v_x(H) .                                         \tag{1}
$$
Always keep $s$ fixed and rename the two auxiliary systems to disjoint fresh positions, even for two copies of one test. Use the natural order of array indices in comparisons. Here $\rho_x$ is distance per row and $v_x$ volume per row at the component $x\in X$.

The comparison is symmetric and satisfies the triangle inequality by adjoining a third auxiliary base and using separate isometry. It bounds $|c_x(P)-c_x(Q)|$ but **can be positive on the diagonal**. At a fixed $x$, take sequences $P_i$ satisfying
$$
                      \lim_{i,j\to\infty}\Delta_x(P_i,P_j)=0
$$
including $i=j$. Identify sequences at limiting distance zero. This gives a complete metric space $\mathcal L_{s,a}(x)$. Indeed mutual distances converge by the triangle inequality. The distance $\Delta_x(P,L)$ of any test to a limit $L$ is well defined by passage to the limit. A Cauchy sequence of limits has representatives within successively vanishing errors, and these tests give its limit by the same triangle inequality. We use $d_x$ for the resulting metric on limits.

Ordinary modifications on $s$ use the trivial auxiliary, giving their usual normalized metric. The scalar $c_x$ extends by continuity to a normalized volume. Every test has a finite bound of the form
$$
                O^a[-M]\diamond H\subseteq D
                           \subseteq O^a[M]\diamond H                 \tag{2}
$$
by the integral unit bounds. The choice of $M$ in (2) is independent of $x$.

## 2. Operations and scalars

For several tests first make the auxiliary supports disjoint and adjoin each missing base to each numerator by $\diamond$. Use the product of all bases as the new base. Apply sums, intersections, direct sums and rational equations with witnesses on the original rows, using identities on the auxiliary indices. These operations act on the limit spaces. Indeed comparisons after adding common auxiliary bases are unchanged. Product with the additional bases commutes with the integral operations. The distance between two outputs is bounded by the sum of input errors in **total** distance, where a test in $a$ original rows now has total distance $a\Delta_x$. For joins and meets this uses contraction in each variable. For a common constrained rational output it uses projection splitting after a rational change of coordinates, first on nested inputs and then through the meet. Thus one may also replace repeated occurrences of a limit by disjoint approximations to it. The product on disjoint original supports uses the products of both numerators and bases. Its normalized error is bounded by the sum of the two normalized errors.

These constructions preserve the lattice and projection identities, and $a c_x$ is a modular volume with the coordinate change and projection rules. For example compute an identity on one common auxiliary base, multiplying the row counts by its arity before subtracting the base contribution. The identities are valid there, and using fresh copies for multiple occurrences of a limit changes the error by a quantity tending to zero. The same argument gives the disjoint product rule, with addition of $c_x$ on products, and interchange with constrained outputs.

On the empty original support in one row the tests are precisely pairs of integral modifications on auxiliary supports. Their diagonal errors are $\sigma$ of [AP-007.17e (1)](scalar-rigidity-at-extreme-integral-volumes.md#1-integral-diagrams-and-the-theorem). The scalar rigidity theorem there and [AP-007.17c (5)](the-value-group-of-integral-relations.md#3-realization-means-approximation-of-a-shifted-lattice) therefore give
$$
                       \mathcal L_{\varnothing,1}(x)=G_x              \tag{3}
$$
isometrically via $c_x$. In detail a Cauchy sequence has a limiting mean $t$ and distance to the corresponding shifted bases tending to zero. Conversely such realizations of $t$ are Cauchy by comparing both terms to the common product base shifted by $t$. Distances of limits are absolute differences. The product is addition, join is maximum and meet is minimum. Taking the product with such a scalar acts by the corresponding translation on the other spaces. This follows by the same comparison to translated bases, using substitution by a fixed integral modification as in 17c §3.

## 3. Sections

On a subset $K\subseteq X$ call a choice $L_x\in\mathcal L_{s,a}(x)$ continuous if for each integral test $P$ the function
$$
                         x\mapsto\Delta_x(P,L_x)
$$
is continuous on $K$. Equivalently, near each point the section can be approximated within any prescribed positive error by a single test, with the neighborhood allowed to depend on the error. The forward implication uses an approximant at the point. For the reverse, the distances between fixed tests are continuous by (1), and the triangle inequality gives the required local estimates. In particular these sections form a sheaf on the open subsets, since both specification and equality are pointwise and continuity is local. The operations of §2 preserve them by the error estimates. A scalar section as in (3) is continuous exactly when its real value is continuous. Distances of tests to that scalar are the corresponding mean absolute height errors, and conversely $c_x$ of a locally approximable section is continuous.

**Uniform realization theorem.** On a compact $K$, continuity is equivalent to
$$
                     \inf_P\sup_{x\in K}\Delta_x(P,L_x)=0.            \tag{4}
$$
Thus the section space is obtained by the same Cauchy construction as §1 with $\sup_K\Delta_x$. In particular the geometry on $X$ itself can be constructed using only the integral comparison order. For fixed tests (1) is the value of an interval between the meet and join divided by the array arity, so its uniform size on all of $X$ is given by the upper comparison rate of 18a. On a specified compact $K$, use the norm of the restricted function in $C(K)$, equivalently the quotient of $C(X)$ by the functions vanishing on $K$. This is not a finite certificate on an arbitrary subset.

We prove the assertion by combining two tests with a further auxiliary pair. The estimate below avoids adding an error proportional to the number of neighborhoods in the initial local approximation.

## 4. Combining choices

Take tests $P,Q$ on a common auxiliary base $H$ after padding as in §2, with numerators $D,E$ satisfying (2) for the same $M>0$. On a new support take a pair $(F,B)$ with relative height $y$ at $x$. Form the test
$$
          R=\big(H\diamond(F+B),\
                          D\diamond F+E\diamond B\big).              \tag{5}
$$
This preserves (2). Set $\theta_x=\Pr(y>0)$ and $p_x=\Pr(|y|\le2M)$. For every third test $T$ of bound $M$,
$$
 \left|\Delta_x(R,T)-(1-\theta_x)\Delta_x(P,T)
                              -\theta_x\Delta_x(Q,T)\right|
                      \le 6M p_x.                                   \tag{6}
$$
Padding either input in (5) with unused auxiliary bases does not affect its comparisons with fresh tests. For (6), if the fresh third base is $K$ with numerator $Z_0$, the common base is $H\diamond K$. The three numerators are $D\diamond K$, $E\diamond K$, and $Z=Z_0\diamond H$. Call the first two $D,E$ again below. The selector has separate fresh support.

By [AP-007.17g (6)](the-simplex-of-integral-volumes.md#3-the-law-at-an-extreme-volume),
$$
 v_x(D\diamond F+E\diamond B)-v_x(F+B)
             =v_x(E)+\mathbb E(\max(z,y)-\max(0,y)),
$$
where $z$ is the height of $D$ against $E$, independent of $y$ and supported in $[-2M,2M]$. The expression in the expectation agrees with $z\,1_{y\le0}$ outside the band, and the difference in the band is at most $2M$. Thus the left side differs from $(1-\theta_x)v_x(D)+\theta_x v_x(E)$ by at most $2M p_x$. Apply this also with $D+Z,E+Z$. Their combination in (5) is precisely the join of the old numerator with $Z\diamond(F+B)$. Twice the volume of the join minus the two volumes gives (6).

For any disjoint compact sets $K_+,K_-$, both $p_x$ on **all** of $X$ and the selection errors $1-\theta_x$ on $K_+$ and $\theta_x$ on $K_-$ can be made arbitrarily small. Start with an integral pair of mean at least one on $K_+$ and at most minus one on $K_-$, as in [AP-007.18c §2](scalar-sections-from-integral-comparisons.md#2-selecting-between-regions). Add $n$ copies, then an independent uniform integer from $-l$ to $l$ where $l=\lfloor\sqrt n\rfloor$. This last pair is a block direct sum of single-row scalar pairs, so it is available in the integral diagram. Uniform bounded variance per summand gives the sign estimates by Chebyshev's inequality since $l=o(n)$. Conditioning on the first sum bounds the band probability everywhere by $(4M+2)/(2l+1)$. In particular no condition on the vanishing set of the starting mean is needed.

## 5. Proof of uniform realization

For any $\epsilon>0$ take a finite relatively open cover $U_1,\ldots,U_m$ of $K$ with tests $P_i$ satisfying $\Delta_x(P_i,L_x)<\epsilon$ there. Take compact $K_i\subseteq U_i$ still covering $K$. Use a common bound $M\ge1$ for these finitely many tests. Start with $P_1$ and at step $i=2,\ldots,m$ combine the previous result with $P_i$ by (5), using $K_+=K_i$ and $K_-=K\setminus U_i$. Choose all the band and sign errors less than $\delta$.

By (6) the distance of the final result to any test of bound $M$ differs by at most $6Mm\delta$ from a convex combination of the individual distances. At any $x\in K$ the total weight of indices with $x\notin U_i$ is at most $m\delta$. Indeed at the first covering $K_i$ the previous weight is at most $\delta$ after that step, or there was no previous weight. Later choices outside their $U_i$ each receive at most $\delta$. Choose as comparison test a fresh $P_j$ with $x\in U_j$. The individual distances for good indices are at most $2\epsilon$ by the triangle inequality through $L_x$. All distances are at most $2M$ by the common bound. Adding the error from this comparison test to $L_x$ gives the uniform bound
$$
                             3\epsilon+8Mm\delta .
$$
Choose $\delta$ after the cover. This proves (4). A uniformly approximating sequence is Cauchy including diagonal errors by comparison through the section. Conversely a uniform Cauchy sequence gives pointwise limits and uniform convergence to them, so the description by completion follows.

The theorem uses new auxiliary positions, including a direct sum of integral translates in §4. It gives one auxiliary test for each tolerance, not one exact finite test for the limit. In particular it does not assert that a family of choices can be realized by a single unamplified subobject on the original positions.
