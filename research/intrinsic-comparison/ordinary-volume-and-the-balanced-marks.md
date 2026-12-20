# Ordinary determinant volumes cannot give the height of the balanced marks

**AP-006.9a · F0.7a / F0.7b.** An obstruction on the original physical observations and their powers. It applies to arbitrary finite lattices with arbitrary Euclidean metrics, even if the required rank identities hold only in the limit. The earlier [parity-power obstruction](parity-powers-and-entropy.md#5-cp099-d5-no-determinant-metric-repairs-the-failing-orbit-on-the-generated-domain) kept a particular lattice and its layer decomposition. Here we retain just the ranks on single frames. No assumption on how different frames are assembled is needed.

In particular the [metric degree](metric-degree-and-the-ordered-comparison.md) cannot come from ordinary normalized determinant volumes of such approximations. The obstruction is at the original arithmetic scale. It does not apply to a degree divided by a scale tending to infinity. A [companion argument](ordinary-matrices-detect-the-volume-obstruction.md) detects a gap using integer matrices alone under a stronger finite-stage requirement.

## 1. Statement

Use $b$ independent blocks of two physical bits. The three readings on a block are its two bits and their XOR. Any two form a bit frame. Write $h=\log 2$ and let $G_i$ denote the positive flag of reading $i$, with variance $h$. In a frame containing $i,j$ write
$$
          X_i=(G_i-G_j)/\sqrt{2h},\qquad C=(G_i+G_j)/\sqrt{2h}.
$$
The first flag is independent of the choice of the other reading $j$ as a **named flag**. Its ordered labels are the reading $i$ and then the full pair. The second reports the full pair. Here and below a score with a minus sign uses the negative flag in the specified frame. $X_i,X_j$ are opposite and $C$ is independent of either in that frame. These are statements on pairs. There is no common scalar sample of all three $X_i$.

Choose one $i$ per block, independently and uniformly for averaging. For a subset of blocks add their chosen $X_i$'s, using zero elsewhere. These are the **signed** tests. For the **positive** tests add also the sum of all $b$ flags $C$. All resulting scores then have nonnegative bit coefficients. Each sum uses a single frame on the whole alphabet. Scaling the score and threshold together allows the original algebraic bit weights and dense cut levels of [AP-006.3](balanced-tests-and-all-physical-flags.md). In particular one may leave off the common normalization.

Suppose we have a sequence of free integral lattices of ranks $D$, allowing $D$ to vary. Give each one any positive Euclidean metric. For a rational subspace $T$ use its primitive lattice and set
$$
 r(T)=\dim T/D,\qquad
 f(T)=D^{-1}\big(\log\operatorname{vol}(T)-r(T)\log\operatorname{vol}(M)\big)
$$
where $M$ is the ambient. Equivalently set the ambient volume to one. Impose these requirements, separately for either family.

* Inside any one frame the limiting ranks on finite sums and intersections of named cuts are the scalar Gaussian answers of Test 1 in AP-006.3. Identifications are in limiting rank distance zero. Only frames and identifications used above are needed.
* On every fixed expression in sums and intersections of the cuts, $\liminf f\ge0$. This includes expressions mixing frames.
* On elementary cuts $T$, $\limsup f(T)\le\kappa H_{\rm bin}(\lim r(T))$, with a common constant $\kappa$.

The second condition uses only the generated domain. Global semistability of the approximating lattices is unnecessary. The conditions can be imposed on any dense set of levels containing those needed for the zero score. An average over metrics or over archimedean embeddings, with the usual product-formula normalization of volumes, works as well.

**Theorem.** More generally use blocks of $2k$ bits, with $m=2^k+1$ readings of $k$ bits each, any two jointly bijective. Take the linear projections of $\mathbb F_{2^k}^2$ with the different one-dimensional kernels. Use $\sqrt{2kh}$ in the denominator and sums of the $k$ bit scores in each reading. Set
$$
 a_m=\frac12\log\frac{2(m-1)}m,\qquad
 C_*=\int_0^\infty H_{\rm bin}(\Pr\{Z\ge t\})\,dt,
 \qquad Z\sim N(0,1).
$$
A necessary condition is
$$
 \boxed{\quad \frac{b\,a_m}{\sqrt{2\pi}}\ \le\
       2\kappa C_*\sqrt{v},\qquad
 v=b\ \text{(signed)},\quad v=2b\ \text{(positive)}.\quad}           \tag{1}
$$
In the positive case we use the elementary upper bound also on the intermediate flags. Coordinate changes in a block are physical bijections. The theorem on two-bit blocks already uses only the original bit and parity observations and copies.

For the half-entropy price of AP-006.5, the following numbers of blocks suffice for a contradiction.

| bits per block | readings | signed | positive |
|---:|---:|---:|---:|
| 2 | 3 | 248 | 496 |
| 4 | 5 | 93 | 186 |
| 6 | 9 | 62 | 124 |

For the full entropy price multiply those block counts by four. These are sufficient counts. We have made no optimality claim. [Integer bounds](../../computations/check_ordinary_volume_obstruction.py) verify the constants by an upper Riemann sum, alternating Taylor bounds and rational logarithm bounds. In fact (1) precludes **any** fixed entropy multiple on all powers.

## 2. A real inequality that survives the limit

On the finite lattice write $P_U$ for the orthogonal projection to $U$ and $\tau$ for trace divided by $D$. For rational $U,V$ set
$$
 d=r(U)-r(U\cap V),\qquad z=\tau(P_U(1-P_V)).
$$
Projection to $V^\perp$ on $U\ominus(U\cap V)$ has $dD$ positive squared singular values of sum $zD$. A basis of the primitive intersection extends on both sides. The concatenated basis gives the lattice sum inside the primitive join. The Jacobian of projection contributes the product of those singular values before squaring, and saturation can only decrease the volume of the join. The arithmetic-geometric mean inequality therefore gives
$$
 f(U)+f(V)-f(U\cap V)-f(U+V)
       \ \ge\ J(d,z):=\frac d2\log(d/z).                              \tag{2}
$$
Use $J(0,0)=0$ and $J(d,0)=+\infty$ for $d>0$. We have $0\le z\le d$. Over a number field average the real or complex traces with the local degree weights. The index term is still nonnegative and $J$ is convex. This also proves (2) for metric averages. In particular for $0<c\le1$ one has the linear lower bound
$$
             J(d,z)\ge \tfrac12(1+\log(1/c))d-z/(2c).               \tag{3}
$$

Here is a precise passage to limits. Take an ultralimit on the sequence, with the ordinary rank distance $r(U+V)-r(U\cap V)$, then the rank completion of the generated lattice. One may equally use a subsequence on countably many expressions and traces. Each fixed expression has bounded limiting volume by (2), induction and the assumed lower bound on both outputs. Different expressions of rank distance zero could still have different limiting volumes. Define $f$ on the completion by the lower semicontinuous envelope
$$
 f(T)=\lim_{\epsilon\downarrow0}\inf\{\lim_{\mathcal U} f(E):
           E\text{ a fixed expression},\ d_{\rm rk}(E,T)<\epsilon\}.
$$
It is nonnegative, vanishes at zero and the whole object and retains the elementary upper bounds, including by density at continuous levels. Sums and intersections are rank continuous. Normalized Hilbert–Schmidt distance squared between projections is at most rank distance, by subtracting their common part. Thus the projections and all their bounded trace products pass to the completion, in the tracial limit or just by continuity of traces. Inclusions still give nested projections. We do **not** assert that projected meets are operator meets.

Applying (2) to approximating expressions approaching the two infima, and using lower semicontinuity on both outputs, proves (2) for the envelope. In particular finite joins and meets of finite-cost objects have finite cost. All projection calculations below use only nested differences and trace inequalities valid at finite stages, hence survive this procedure. This accounts for rank errors even when volumes of small exceptional pieces are uncontrolled.

## 3. Increment of the integrated height

For a flag $F$ let
$$
                       \mathcal H(F)=\int_{\mathbb R} f(F_{\ge t})\,dt .
$$
The integrands used here are measurable by lower semicontinuity and the rank laws. Fix any of the backgrounds $Y$ obtained by omitting the current $X$ and put $F_i=Y+X_i$. For every $i\ne j$ these three flags have a common split in the rank lattice. In that split their scores are
$$
                   Y,\quad Y+X,\quad Y-X
$$
with $X$ standard Gaussian independent of $Y$. In the positive tests this independence holds also in the current block by orthogonal change of Gaussian coordinates. The rank laws on one frame give the split calculations for any finite list of thresholds. For measurable combinations used below, take limits of grid sets in rank distance. Equality of two such sets up to measure zero means equality of their subobjects.

We claim
$$
       \frac1m\sum_i\mathcal H(F_i)
             \ \ge\ \mathcal H(Y)+\frac{a_m}{\sqrt{2\pi}} .           \tag{4}
$$
This will be proved by taking a finite sequence of subquotients of $Y$. The angular calculation uses all $m$ flags on each subquotient while the rearrangement uses just two at once.

### 3.1. A conditional angle estimate

Partition the $Y$ axis into bounded intervals covering $[-K,K)$, each of radius at most $\eta$, and two tails. For a bin $[l,u)$ let $A=Y_{\ge u}$ and $B=Y_{\ge l}$, allowing the extreme subobjects at infinity. Its mass is $g=r(B)-r(A)$. In the interval $[A,B]$ restrict any cut $T$ by
$$
             T_b=A+(T\cap B), \qquad f_b(W)=f(W)-f(A).
$$
Here $b$ as a subscript denotes the bin. For every $T$,
$$
                     f(T)\ge\sum_b f_b(T_b).                         \tag{5}
$$
Indeed apply submodularity to $A,T\cap B$ and telescope. For $T$ in the $Y$ chain this is equality. For two inputs in this interval, (2) holds with $f_b$. The projections to use are the differences from $P_A$, in $P_B-P_A$.

In a bounded bin with center $y$ put, for $x>0$,
$$
 U_i=(F_{i,\ge y+x})_b,\quad V_i=(F_{i,\ge y-x})_b,\quad
 P_i=P_{U_i}-P_A,\quad R_i=P_B-P_{V_i}.
$$
Then $P_i+R_i\le P_B-P_A$. Each trace $\tau(P_i),\tau(R_i)$ differs from $gQ(x)$ by at most $g\eta$, where $Q(x)=\Pr(Z\ge x)$. For different $i,j$ the excess rank of $U_i\cap V_j$ over $A$ is at most $2g\eta$. In their common split, at $Y=y+\delta$ this intersection requires $x-\delta\le X\le x+\delta$. The bounds follow from the density bound one.

Consequently $d_{ij}=r(U_i)-r(U_i\cap V_j)\ge g(Q(x)-3\eta)$ and $z_{ij}=\tau(P_i R_j)$. Put $P=\sum_iP_i$, $R=\sum_iR_i$. The diagonal products vanish. Therefore
$$
 \sum_{i\ne j} z_{ij}=\tau(PR)
   \le\tfrac14\tau((P+R)^2)
   \le\tfrac m4\tau(P+R).
$$
The first inequality uses $\tau((P-R)^2)\ge0$. The average $z_{ij}$ is at most $cg(Q(x)+\eta)$ with $c=m/(2(m-1))$. By (3) the average submodularity gap for the pairs $(U_i,V_j)$, ordered and distinct, is at least
$$
                        g\big(a_m Q(x)-4\eta\big).                    \tag{6}
$$
This estimate sees the actual angles. A rank-only submodularity inequality would have zero in place of its positive term.

### 3.2. Keeping the background height while charging the angles

Fix $L>0$ and truncate the threshold integral to $[-R,R]$ for $R>K+L$. In each bounded bin match the thresholds of $F_i$ with those of $F_j$ by reflection $t\mapsto 2y-t$ on $[y-L,y+L]$ and identity elsewhere. Use identity on the tails of $Y$. This preserves Lebesgue measure. Apply (2) to each matched pair in its bin. Keep the angular gaps (6) on the reflected part. Both halves give the same estimate after averaging over ordered pairs.

The remaining integrals of the bin heights of the meets and joins are at least
$$
              2\int_{-R}^{R} f_b((W_{\ge t})_b)\,dt,\qquad
 W=\tfrac12\big([Y+X]_R+[Y-X]_R\big),                               \tag{7}
$$
where $[u]_R=\max(-R,\min(R,u))$ and $W$ is formed in that pair's split. To verify (7), take independent uniform samples of the first thresholds and their matched thresholds. Replace each pair by its meet and join. Sort the whole list in descending order by successive comparisons, each comparison replacing two entries by join and meet. This cannot increase total height. In the split this simply sorts indicators, so the final list records the counts of the original indicators. Uniform empirical distribution convergence for both sets of thresholds gives the limiting fraction $(W+R)/(2R)$ at each scalar point. Thus the sorted cuts converge in rank distance at almost every quantile, by bounded convergence at continuity levels. Apply lower semicontinuity and Fatou's lemma to the normalized list, whose entries have the fixed lower bound $-f(A)$. The unsorted mean converges to the stated integral mean by the law of large numbers. Integrability follows from (5), the lower bounds on the other finitely many bins and the elementary height bounds. Equivalently one can take expectations of the sampled lists. This proves (7) for arbitrary matching as above, including the reflection which reverses order.

Now sum over bins. At $|t|>K$ the right side of (7), summed in the integrand, uses just $f(W_{\ge t})\ge0$. Indeed $W$ has the sign of $Y$ or is zero, and $|W|\le |Y|$, by oddness and contraction of clipping. Hence this cut lies in the top bin or contains everything above the bottom bin. At each continuity level $|t|<K$, as $R$ grows, $W_{\ge t}$ converges to $Y_{\ge t}$ in rank, also after restriction to each bin. Fatou on the bounded interval, with the fixed bin lower bounds, retains at least the integral of $f(Y_{\ge t})$ there by (5) with equality.

Combining (5)–(7), dividing by two after averaging over ordered pairs, and letting $R\to\infty$ gives
$$
 \frac1m\sum_i\mathcal H(F_i)\ge
 \int_{-K}^K f(Y_{\ge t})\,dt+
 \Pr(-K\le Y<K)\left(a_m\int_0^L Q(x)\,dx-4L\eta\right).
$$
Decrease $\eta$ to zero with $K,L$ fixed, then increase $K,L$ to infinity. Since $\int_0^\infty Q(x)\,dx=1/\sqrt{2\pi}$, this proves (4). The argument also covers the zero background.

## 4. Consequences and the finite version

Start with $Y=0$ for the signed tests, or the sum of the $C$'s for the positive tests. Apply (4) successively and average over the previous choices. The initial integrated height is nonnegative. Every final flag is Gaussian of variance $v$, so integrating the assumed upper bound proves (1).

For later use the same argument has an exact finite form. In a finite lattice let $Y$ be a step flag. Suppose for each pair the scores are $Y,Y+X,Y-X$ on a common split and the conditional law of $X$ on every atom of $Y$ is symmetric and the same for all the pairs. It may now vary with the atom. Then
$$
                 \frac1m\sum_i\mathcal H(F_i)
       \ge\mathcal H(Y)+\tfrac12 a_m\,\mathbb E|X| .                 \tag{8}
$$
No lower bound on $f$ for subobjects is needed here. Use the actual atoms of $Y$ instead of bins, so $\eta=0$ in (6) away from the finite tie set. Reflect over the full range of the conditional scores. There is no clipping for a large enough outer interval, and (7) gives $Y$ exactly. The zero heights of the two extremes allow integration over the whole line. Finite sums with common refinements of the threshold intervals give the same proof.

The conclusion concerns a specific interpretation of degree. It leaves open approximation of the numerical prime-power tests with no ordinary determinant formula for the real degree. In particular it does not contradict a measured solution of the tests or the comparison obtained by continuation in AP-006.5. It shows why replacing that degree by normalized ordinary covolumes on arbitrary finite models is an additional, incompatible requirement.
