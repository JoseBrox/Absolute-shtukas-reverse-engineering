# Constructing prices by finite replacements

**AP-007.9g.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4139ec6f701fe697561ccfe30e15eef5e9eb14d0/research/foundations-rebuild/constructing-prices-by-finite-replacements.md)); independently reviewed and clarified by Euler’s team. The quadratic argument of [AP-007.9f §2](from-four-sites-to-all-tree-transfers.md#2-a-finite-rule-for-combining-replacements) also constructs the price separating the four wires. We give a proof of asymptotic spectral comparison and extension in the bounded positive case, with a rate formula for any finite menu of supplies. In particular **prescribed prices on an arbitrary list** can be tested using replacements among products from that list. The list need not be closed under sums or products.

The starting data are a preorder, products, and synchronized sums. The construction uses finite systems of homogeneous linear inequalities with alternatives, one quadratic estimate and compactness. In the applications we use the elementary arithmetic properties of the preorders. We invoke no spectrum theorem. For the prior results and the direct-sum and seed arguments see [OpenAI's rational comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L925-L1094) and [blocked comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L580-L743), which use the semiring version of Strassen's theorem.

## 1. Rate and extension

Let $R$ be a commutative semiring with a preorder preserved under addition and multiplication. Write $\Delta_r=r\cdot 1$ for $r\in\mathbb N$, $D=\Delta_2$. Assume

* $0\le X$ for all $X$ and $\Delta_r\le\Delta_s$ only if $r\le s$,
* for every nonzero $X$, $1\le X\le\Delta_{N_X}$ for some finite $N_X$.

In particular sums and products of nonzero elements stay nonzero. A **price** is $\log_2 f$ on the nonzero elements, where $f:R\to\mathbb R_{\ge0}$ is a monotone unital semiring homomorphism preserving zero. Each price takes values in $[0,\log_2 N_X]$ on $X$. We price zero at $-\infty$.

For a finite list $X_i\ne0$ and a vector of nonnegative integer counts $a$, let $T(a)=\prod_i X_i^{a_i}$. Fix a nonempty finite menu $B=(b_j)$ of such vectors. Let $L_n=L_n(a;B)$ be the least number of terms in an inequality
$$
          T(na)\ \le\ \sum_{\ell=1}^{L_n}
                 T\left(\sum_j m_{\ell j}b_j\right),\qquad
          m_{\ell j}\in\mathbb N,\quad\sum_jm_{\ell j}=n.          \tag{1}
$$
This number is finite by the bounds. Write $a\to B$ if $\log_2 L_n=o(n)$. Empty products are allowed.

**Theorem.** Prices exist. With $y_i$ the prices of the listed elements,
$$
  \lim_{n\to\infty}\frac{\log_2 L_n}{n}
       =\max\left(0,\ \max_{\rm prices}\{y\cdot a-\max_j y\cdot b_j\}\right).       \tag{2}
$$
Real numbers prescribed on any set of nonzero elements extend to a price exactly when they respect $y\cdot a\le\max_j y\cdot b_j$ for every $a\to B$ using only that set and $D$ priced at one. If $D$ was prescribed as well, require this normalization.

In particular a price on a subsemiring extends if it respects the inequalities of $R$ on its elements. This last assertion also holds along a unital homomorphism sending nonzero elements to nonzero elements, provided the price respects the pulled-back inequalities. Indeed (1) is then such an inequality for each $n$. Apply the given price, divide by $n$ and pass to the limit. Equal images have equal prescribed prices.

## 2. The finite inequalities

Use a nonnegative coordinate $y_X$ for every nonzero $X$. For the moment impose no normalization. Put $[X]$ for the unit count vector at $X$. Require the linear tests of the following instructions. An instruction $p\to\{q_j\}$ imposes $y\cdot p\le\max_j y\cdot q_j$.

1. Use $[X]\to[Y]$ for $X\le Y$ and both directions between $[XY]$ and $[X]+[Y]$. Include $[X]\to M_X[D]$ with $2^{M_X}\ge N_X$, using $M_D=1$.
2. For $Z=X+Y$ and $s\ge1$ put $r_i=\binom{s}{i}$, $0\le i\le s$. Use the individual lower tests and one upper test
$$
\begin{split}
    [\Delta_{r_i}]+i[X]+(s-i)[Y]&\ \longrightarrow\ s[Z],\\
    s[Z]&\ \longrightarrow\
        \{[\Delta_{(s+1)r_i}]+i[X]+(s-i)[Y]:0\le i\le s\}.          \tag{3}
\end{split}
$$

Every instruction holds as a replacement in (1). The individual tests are exact inequalities, using the binomial expansion and $0\le X$. For the upper test raise that expansion to a further power $l$ and group by the counts of its $s+1$ summands. There are at most $(l+1)^{s+1}$ count vectors. Each multinomial multiplicity is at most $(s+1)^l$, already paid for by the extra factor in (3).

A solution with $y_D=1$ is precisely a price. The individual tests give monotonicity and additivity on products, including $y_1=0$. Trapping $r^l$ between consecutive powers of two gives $y_{\Delta_r}=\log_2 r$ for $r\ge1$. With $f(X)=2^{y_X}$, (3) traps $f(Z)^s$ between the largest term of the numerical binomial expansion of $(f(X)+f(Y))^s$ and $s+1$ times that term. Taking $s$th roots gives additivity. Conversely (1) evaluated at a price gives the required test for every replacement.

Thus each finite subsystem, with the normalization, is a finite union of rational polyhedra. One can choose an alternative at each maximum and solve linear inequalities. We next show when these subsystems are feasible, including strict separation by a fixed margin.

## 3. From finitely many inequalities to actual products

Suppose a finite number of the homogeneous tests imply $y\cdot a\le\max_j y\cdot b_j$ for all $y\ge0$. We prove $a\to B$ in $R$.

Here is the quantitative step. For those elementary instructions $p_i\to\{q_{ij}\}$ put
$$
   F(y)=y\cdot a-\max_j y\cdot b_j,\qquad
   G(y)=\max\big(0,\max_i(y\cdot p_i-\max_j y\cdot q_{ij})\big).
$$
There is an integer $k\ge1$ with $F\le kG$ on the orthant. Subdivide the unit simplex into finitely many polytopes of linearity for both functions. Bound $F/G$ at their vertices where $G>0$ and use the implication at all other vertices. Interpolation and homogeneity suffice.

Starting with zero outstanding counts $y$, repeat $m$ times. Choose $b$ maximizing $y\cdot b$ among the target alternatives. Add $a$ and if $G(y)>0$ use an instruction attaining it, with $p=p_i$ and padding $u=(kp-y-a)_+$. The response is $kq$, with $q$ any convex combination of the $q_{ij}$ for that instruction. When $G(y)=0$ take $p=q=u=0$. Carry forward
$$
               y'=(y+a-b+k(q-p)+u)_+ .
$$
The dot product of $y$ with the increment apart from $u$ is at most $F(y)-kG(y)\le0$, and $y\cdot u\le k^2\|p\|_2^2$. The full increment is bounded. Squaring shows $\|y'\|_2^2\le\|y\|_2^2+C_0$ with a constant depending only on the finite lists. Hence $\|y_m\|_1\le C_1\sqrt m$ on every branch.

To implement this in $R$, work in units of $l=\lfloor n/m\rfloor$ copies and fix $m$ before taking $n$ large. Each chosen instruction at length $kl$ gives a sum as in (1). Its individual terms have integral counts and give precisely the responses used above, after division by $l$. Padding is allowed by $1\le X_i$. Setting aside the already covered factors uses
$$
                 T(v)\le T(lb)\,T((v-lb)_+)
$$
for the integral counts $v$ just before that step. Keep the $T(lb)$ factor in each term. Distributivity and monotonicity justify doing this separately on every branch. In total the $m$ choices account for $ml$ supply slots. Each elementary step has at most $2^{o(l)}$ terms for fixed $k$ and fixed lists. The outstanding products cost at most $2^{M C_1\sqrt m\,l}$ copies, with $M=\max_i M_{X_i}$. The fewer than $m$ residual demands are covered by $2^{O(m)}$ copies of arbitrary supplies for those slots. Dividing the log by $n$, taking the upper limit and then letting $m$ tend to infinity proves the replacement.

## 4. Compactness, the rate and interpolation

The normalized finite systems are feasible. Otherwise append the bounds $y_X\le M_X y_D$ for the finitely many variables of an infeasible system. Any solution of its homogeneous tests must have $y_D=0$, so $[D]\to\{0\}$ follows by §3. Here $0$ denotes the empty vector. This would give $\Delta_{2^n}\le\Delta_{2^{o(n)}}$ with integer multiplicities, impossible. Taking the compact product of $[0,M_X]$ now gives a price.

For (2), multiplication gives $L_{n+n'}\le L_n L_{n'}$, so the limit exists. Applying any price to (1) proves the lower bound. Let $p/q$ with integers $p,q>0$ strictly exceed the right hand side of (2). Compactness gives a finite subsystem whose normalized solutions all satisfy
$$
                 qy\cdot a\le p+\max_j qy\cdot b_j.                \tag{4}
$$
Indeed the closed opposite weak inequality is inconsistent with the full system. Include the bounds for all variables of that subsystem and the target. Homogenize $p$ to $p y_D$. The result holds also when $y_D=0$. By §3,
$$
              qa\ \longrightarrow\ \{qb_j+p[D]:j\}.
$$
At length $l$, expanding the extra diagonals gives $L_{ql}\le 2^{pl+o(l)}$. This proves (2). In particular, if a proposed replacement fails at positive rate, every smaller positive rational gap can be imposed in the finite systems simultaneously with normalization. Equivalently, take a cluster subnet of normalized solutions indexed by the directed set of finite subsystems (with supports bounded as above). The finite intersection property gives the separating price even when there is no countable exhaustion.

For the extension assertion, necessity was proved in §2. If the prescribed coordinates are absent from the projection of the compact price space, some open rational box on finitely many of them containing the prescription misses that projection. Every price therefore satisfies at least one of a finite list of weak inequalities
$$
                         y\cdot u_j\le y\cdot v_j
$$
which the prescription strictly violates. Here we cleared denominators and used $[D]$ for constants, moving negative terms to the other side. With $a=\sum_j u_j$ the disjunction says
$$
                 y\cdot a\le\max_j y\cdot(a-u_j+v_j).
$$
By (2) this is a replacement on the prescribed set and $D$. It excludes the prescription, proving sufficiency.

## 5. Exact prices and upper bounds together

We will need a one-sided version. Let certain nonzero generators have prescribed prices, adjoining $D$ at one. On products $A$ of those generators write $h(A)$ for the sum of the prescriptions, using the given expression. Require only upper bounds $t_i$ on additional generators $U_i$. There is a common price if and only if every inequality in $R$ of the form
$$
      A\le\sum_j B_j\prod_i U_i^{m_{ji}}
$$
with $A,B_j$ prescribed products satisfies
$$
              2^{h(A)}\le \sum_j 2^{h(B_j)+\sum_i m_{ji}t_i}.       \tag{5}
$$
In fact it suffices to have (5) with **any fixed finite multiplier** on the right, independent of the inequality. A violation of (5) can be powered.

Only sufficiency needs proof. If there is no extension, use compactness as before, now with constraints $y_{U_i}\le t_i$. By compactness of the finite price projection, a finite system that fails exactly still fails in sufficiently small rational neighborhoods. Use open rational intervals around the prescribed values, and open rational conditions $y_{U_i}<t'_i$ with $t'_i>t_i$ for the bounds. Their complement is a disjunction of weak inequalities. Each inequality involving an upper bound has $U_i$ on the right only, of the form $p y_D\le q y_{U_i}$ for $t'_i=p/q$, moving $p y_D$ to the right with reversed sign if $p<0$. The construction at the end of §4 therefore gives a replacement with **only prescribed factors on the left**. Its formal left price exceeds every formal right price by some $\gamma>0$. At length $n$ in (1), the right side of (5) divided by the left is at most $2^{o(n)-n\gamma}$. This proves the claim even with the multiplier.

## 6. The arithmetic preorders

Use tensors on a fixed list of at least two sites, with products grouping legs at each site and sums carrying the same summand tag at all sites. Use mutual exact restriction as equivalence. We consider three preorders.

* Ordinary restriction over any field uses one linear map per site.
* [Rational modular comparison](one-integral-comparison-in-three-presentations.md#1-three-tests) uses integral representatives and, for every $\epsilon>0$ and positive integer $c$, tests all sufficiently large $n$. The demand power equals a sum of at most $2^{\epsilon n}$ restrictions of the supply power by dyadic maps of log height $O(n)$, plus an integral multiple of $2^{cn}$ and an entrywise error at most $2^{-cn}$.
* [Blocked comparison](a-three-site-height-obstruction-over-the-base-field.md#2-precisely-which-order-is-used) over a number field $K$ uses divisibility in $\mathcal O_K$ and smallness at all archimedean embeddings, with an additional universal seed condition. For every fixed seed bound, apply the test for every partition of the positions into seeds of at most that size. Each term operates on bounded blocks coarsening the seeds, by integral maps per site from a fixed finite list on the blocks, and one dyadic scalar in $\mathcal O_K[1/2]$ of log height $O(n)$. The bounds and lists may depend on the test parameters.

Here are the preorder details to specify exactly what is being used from the cited sources. For ordinary restriction the axioms follow by projection to a nonzero entry, coordinate expansion, and matrix rank for the diagonals. In the two arithmetic cases one may round a scalar with bounded exponential sizes independently at infinity into $2^{-an}\mathcal O_K$ with error $O(2^{-an})$, by rounding in an integral basis. Thus one may clear the denominators of any fixed finite list of block maps over $K$ into an exterior scalar and round last. Start with slack in the small error and take $a$ large enough for the exponentially bounded counts and sizes. This proves inclusion of exact restriction, also in the unblocked rational case. For transitivity choose the outer comparison first with slack, then the inner one with enough precision to pay for all outer denominators, sizes and counts, splitting the allowed term rate. In the blocked case use the outer blocks as inner seeds. Tensoring by an integral tensor costs only an increase of small-error precision.

For addition, expand the power of a direct sum into words. With $X\le Y$ and a common summand $Z$, apply the comparison at length $j$ on the positions occupied by $X$, when $j\ge\theta n$, using extra accuracy for $n/j$ and $Z$. For smaller $j$ use $R^j$ exact restrictions for a fixed $R$ by coordinates when $Y\ne0$. All words with that count can share the same terms by block diagonal maps reading the word at each site. In the blocked case first collect seeds into groups of sizes between $d$ and $3d$ for large fixed $d$ at least the seed bound. Accumulate to size $d$ and join a final short remainder to the last group. Split the words by their counts in these groups. There are at most $(3d+1)^{n/d}$ patterns. Use the nonempty first-summand portions of the groups as seeds for the inner comparison, ordering the positions in each group. Enlarge the resulting blocks to the full groups, keeping empty groups separately. Thus all words of a pattern still share the terms, with only bounded blocks. Use large $d$, small $\theta$ and small inner rate. The zero-supply case follows from the integer test below and exact restriction to the unit.

A blocked comparison on rational tensors gives a rational modular comparison. Take an integral basis containing $1$, which exists by primitivity. Project to that coordinate. The divisible error is preserved and the small error increases by at most a constant factor. In each term combine the blocks at each site, absorbing the scalar at one site, then expand the matrices in the basis. Projection of the product needs only boundedly many rational dyadic terms of the required height as there are fixed numbers of sites and basis elements. Use slack in both test parameters.

Finally a rational comparison $\Delta_r\le\Delta_s$ with $r>s$ would approximate $I_{r^n}+2^{cn}Z$ by a matrix of rank at most $2^{\epsilon n}s^n$ across a cut, with $Z$ integral. Take the square submatrix indexed by constant labels on each side of the cut. The displayed matrix has odd determinant for integral $c\ge1$. All its singular values are at most $2^{O(n)}$ by the height bounds. All but at most $2^{\epsilon n}s^n$ are at most $r^n 2^{-cn}$ by the error bound. Take $2^\epsilon s<r$ and $2^c>r$. The product tends to zero, impossible. This completes the checks for §1.

For either arithmetic preorder, (2) with one supply implies that price inequalities alone suffice for comparison. To see the last step, suppose $X^k\le L_k Y^k$ with $\log_2 L_k=o(k)$, using $L_k$ synchronized copies. Choose $k$ so the log rate uses less than a third of the allowance. Batch seeds of each cardinality in groups of $k$ seeds. In each batch align their first positions into a unit of length $k$, their second into another, and so forth. The batch is a seed of bounded size in these units. There are boundedly many leftover positions. Apply the comparison in the units with large enough precision and small enough rate, then expand the $L_k$ choices per unit. This respects every original seed. Tensor the errors with the actual integral residual target and supply the residual by boundedly many exact restrictions with scalar rounding last. For the unblocked comparison simply use consecutive units. The zero cases follow by projection. For ordinary restriction (2) gives the asymptotic statement, with no passage to a single-copy restriction asserted.

In addition, **every rational modular price extends to a blocked price over $K$**, by the projection argument and §1 applied to rational classes in the ordinary restriction semiring. The inclusion of the rational classes need only respect operations and the pulled-back inequalities for the specified price.

## 7. A four-site price and insertion of segments

Let $X,Y,Z$ be the products of the two binary wires on the pairings $13,24$ and $12,34$ and $14,23$, respectively. Apply (2) to $X\to\{Y,Z\}$ in the rational modular preorder. Its rate is positive.

Indeed, at zero rate fix a large $k$ with $\log_2 L_k/k$ arbitrarily small. The comparison (1) at length $k$ is a modular comparison with a synchronized sum of $L_k$ mixed supplies. Apply it at power $t$ and expand the $L_k^t$ words. Every term is now a restriction of a perimeter on $n=kt$ bits. Request accuracy $Ck$ in the power $t$ for any large fixed integer $C$ and a small term rate. Multiply by $2^{-Cn}$ and split the four dyadic matrices into signed digits. This adds only a polynomial factor in $t$, since $k,C$ are fixed. Terms with nonnegative resulting binary exponent are integral. The other terms, together with the integral and small errors, give exactly [AP-007.9f (1)](from-four-sites-to-all-tree-transfers.md#1-statement) at arbitrarily small positive rate. This contradicts the uniform positive exponent there. Only §§1–5 of that proof enter.

Consequently §§1–4 construct a rational modular price with
$$
                    y_X>\max(y_Y,y_Z).
$$
Pricing a binary wire by its log value gives a pseudometric, since contraction joins wires. This one violates the tree four-point condition. The extension to $K$ preserves that violation.

For clarity, we also give the direct segment step in either arithmetic order, using §5. This recovers the [modular insertion](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1144-L1230) with the same argument for arbitrary fractions in the blocked order. Fix an old price and adjoin $z$. Prescribe the old values with trivial new leg and the enlarged full diagonal $D$ at one. Use the arbitrary-list assertion of §5, not a purported additive embedding: adjoining a trivial site does not preserve synchronized direct sum. On the two binary wires $az,bz$ require just the upper bounds $\rho d,(1-\rho)d$ for $0\le\rho\le1$, where $d$ is the old distance $ab$. Assume $a\ne b$. The triangle inequality will give equality.

In a test of (5) erase $z$ on the left by the all-ones covector on its full diagonal tags. This leaves an old tensor of price $h(A)$. On the right keep all diagonal tags on the old sites and replace $u,v$ copies of the two wires in each summand by
$$
                     \lceil \rho u+(1-\rho)v\rceil
$$
wires $ab$. The resulting comparison holds on the old sites. Indeed apply the target contraction on every copy, at exponential cost in absolute precision and with no loss of divisibility. Pull it back through the map at $z$. In each supply word and for each choice of full diagonal labels, the remaining table is a matrix between two bundles of sizes $2^U,2^V$, for totals $U,V$ of the wire counts. Send the shorter index to the opposite end and insert the table there. In each block sum the already rounded per-summand counts, without changing the old seeds or rounding a second time. Fix spare wire labels rather than summing extra copies. The available number of wires is at least $\rho U+(1-\rho)V\ge\min(U,V)$. The word and the diagonal labels are readable at both ends. Combine the maps on these sectors with the old output maps. In the rational case their dimensions, magnitudes and dyadic denominators remain exponentially bounded. In the blocked case do this on each block, leaving the exterior scalar untouched. The resulting block maps are integral from a finite list, with unchanged seed compatibility.

The old price on this comparison gives (5) with a factor $2^d$ from rounding in each summand. Section 5 therefore inserts the desired point with all old prices fixed. In particular one may form the geodesic realization starting at the four-site price just constructed.

**Scope.** This is a paper proof. It replaces the separation and extension inputs through segment insertion. Passing to the Euclidean plane still uses the metric argument of [AP-007.6c §5](the-plane-and-two-ranks-over-finite-rings.md#5-why-a-witness-gives-a-plane), including the crossing upper bound and the curvature results there. Compactness constructs prices by finite feasibility. No assertion about a computable choice of an infinite price, or computable thresholds for the arithmetic orders, is made.


**Audit.** The abstract argument was independently checked with 398,217 adversarial integer-unit replies, nonclosed prescription lists, and zero-rate comparisons that do not hold at a single copy. The arithmetic audit checked 19,076 seed-compatible alignments, 1,024 number-field projections after multiplication, and 2,655 signed sector matrices. Forgetting the synchronized tag, choosing the wrong rounding direction or projecting each local factor before multiplication can fail. The price and exact segment extension use no pre-existing spectrum theorem; completion and the construction of the plane are distinct steps.
