# The all-prime two-ended comparison on a line

**AP-007.22f.** Both ends of the same word may carry arbitrary signed affine binary frames, independently recoded in every column. For a single row, or a single column relation, the sharp determinant inequality holds **at all primes together**, without any bound on the weights. This includes every pair of four-letter readings, since all permutations of four letters are affine over $\mathbf F_2^2$. The new step is a lower polygon of column tags. It pays for the opposite displacements in [22e](a-vertical-tag-for-split-group-digits.md) by an exact width identity.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bddc759ddfe316fced799ebbc3cda50a43c1f070/research/foundations-rebuild/the-all-prime-two-ended-comparison-on-a-line.md).*

## 1. Statement

Use $J,f_p$ from the original signed two-ended array of [11a](separating-opposite-readings-of-the-same-word.md), with the simultaneous choice of prices in [11d](two-sided-prime-volumes-and-the-ordered-estimate.md). At $p$ the scalar $p$ has price $-1$. Use an alphabet with a fixed identification with $\mathbf F_2^s$ on each end (the identifications need not agree). Each frame on that end is affine in the chosen coordinates. There is no common-basis requirement across columns. The conclusion also applies on separate word supports. For the common word, separation is an equality of the whole tables after the prescribed limits, not independence of the finite word at its two ends. Shifts are arbitrary.

Let $B$ be an integral $m$ by $l$ matrix of full row rank, where $m=1$ or $l=m+1$. For every $a\in\partial J(\beta)$ and every $z_i>0$,
$$
  \boxed{\quad 2\sum_p\log p\,(J(\beta)-f_p(\beta))
       \le \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z .\quad}  \tag{1}
$$
In the one-row case set $d_i=B_i$, $b_i=a_i$. In the second case one can use the maximal minor $d_i$ omitting $i$ and $b_i=1-a_i$. Then $b$ is a probability on the nonzero $d_i$, and the infimum on the right is
$$
                     2\sum_{d_i\ne0} b_i\log|d_i|+H_{\rm Sh}(b),      \tag{2}
$$
where $H_{\rm Sh}$ is Shannon entropy with natural logarithms. A rational matrix has the same estimate, using the signed losses at denominator primes, and one may use any finite set containing those primes.

In fact for a row of ones we prove the following stronger comparison for every probability $b$, using the convex conjugate in all shifts:
$$
   0\le \phi_p^\star(b)-J^\star(b),\qquad
   2\sum_p\log p\,{\bf E}\big[\phi_p^\star(b)-J^\star(b)\big]
                                                    \le H_{\rm Sh}(b). \tag{3}
$$
Here $\phi_p$ denotes the joint limiting sample as in [13b §2](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples), with signs as in [22b §2](a-uniform-radius-for-the-sharp-mixed-determinant.md#2-a-comparison-with-one-moving-cut). The first inequality holds on the support. One may replace the sample by its mean. For nonzero entries $d_i$ the difference in (3) is corrected by subtracting $\sum b_i v_p(d_i)$ as in 13b. The content is therefore removed at the very multiplicities being tested.

## 2. A polygon below the anchor

Use the split abelian product array of 22e, allowing arbitrarily many registers on both rays. For the moment $m=1$. Fix a power with prescribed column counts. Let $I$ be the log number of column sequences divided by the power $N$. The hub has only register outputs and no nontrivial row tag. Let $L_k$ be the log size of group $k$ per slot, and $\ell_{kj}$ its digit log sizes, summing to $L_k$. Use positions $x_{kj}\ne0$ of absolute value at most $r$ on their respective rays. In this section $b_0>0$ denotes a height, unrelated to the probabilities in §1.

First take a polygon $K$ of width one translated to contain zero at minimum height. Allow also a segment. Put
$$
     A=\tfrac12\int_{u_y<0} h_K(u)\,du,\qquad
     q_+=\text{lowest leftmost point of }K,\quad
     q_-=\text{lowest rightmost point of }K .
$$
Use $q_+$ for positive registers and $q_-$ for negative ones. The sign labels refer to digit positions after reversal. Choose $0<\delta<b_0/4$. In addition to the tags at the anchor and cloud occurrences use the following copies of the column tag.
* Place a tag at $(0,b_0)$.
* Place tags at $(0,-b_0)-\delta q$ for all vertices $q$ of $K$, and at $(0,-b_0)$.

Write $T$ for the resulting **unscored projection**. All new tags are read from the same column sequence. Their cost at any price is at most $N(2b_0+\delta)I$. For the bottom tags first reach their center by a wire, then use an independent synchronized label of width $\delta$ and check equality there. On the full scored test the cost per slot is at most $(2b_0+\delta)\log l$. Tagging has made no change to the squared norm.

We claim
$$
 \frac{g_{H,T}(K)}N \ge 2\sum_k L_k
       -\sum_{k,j}\ell_{kj}\mathcal E_{\epsilon_k}(K-q_{\epsilon_k},
                                                     |x_{kj}|/b_0)
       -O(I r/b_0),                                                 \tag{4}
$$
where $\epsilon_k$ denotes the sign of the ray and $\mathcal E$ is [22e §1](a-vertical-tag-for-split-group-digits.md#1-format-and-result). The constant in the last error is absolute. The derivative is taken with the array fixed and $h>b_0$. No assertion about a preferred horizontal direction of $H$ is needed.

**Proof.** In the copying tensor at scale $t$ start by adding just the tag taps to every translate, leaving the data fixed. The gain per $Nt$ is at least $I A$. Indeed the slot-permutation action is transitive on every column tag. Apply [11c (5)](copying-two-chains-with-a-shared-matrix.md#2-symmetries-and-a-displacement) as in 22e. Every original site except the hub has a tag. In every lower direction the extreme is attained off the hub, so the support increases there by $t h_K$.

At the coincident configuration of these tag taps choose a supporting linear form of the geometric price in **all** the site coordinates, attaining the tag-only right derivative. This is possible by finite convexity. Pair it with displacements and divide by $N$. Let $p_\pm$ be its two vectors for translating all data in the respective registers, including the outputs, leaving tags fixed. The argument of [22e §4](a-vertical-tag-for-split-group-digits.md#4-two-orientations-and-a-displacement-condition) gives
$$
 \frac{g_{H,T}(K)}N\ge I A+p_+\cdot q_++p_-\cdot q_-+2\sum_k L_k
                -\sum_{k,j}\ell_{kj}\mathcal E_{\epsilon_k}
                         (K-q_{\epsilon_k},|x_{kj}|/b_0).            \tag{5}
$$
Indeed use this supporting form for the simultaneous tag extension and data displacement $tq_\pm$, then the removable inputs and directional actions from there. The lower polygon does not move under the digit actions.

Let $F$ be the value of the same normalized linear form on the following displacement alone. Move each lower polygon vertex tag with velocity $-q$, keeping all copies of that tag together. All other velocities are zero. Then
$$
                        F\ge I(1-A)-O(I r/b_0).                     \tag{6}
$$
To see this take a small $0<s<\delta$ and compare the smaller polygon of scale $\delta-s$ with the one of scale $\delta$. Starting at the smaller configuration add the vertex taps at the larger polygon. The inner taps can be retained for free since they lie on the segments to the center. For $u_y<0$ and $b_0|u_y|>r$ the lower polygon is extreme throughout, and the support increases by $s h_{-K}(u)$. The gain is bounded below using slot transitivity as before. In the excluded lower arcs the increase is nonnegative, and the missed integral is $O(r/b_0)$ since diameter is at most one. Now $\tfrac12\int_{u_y<0}h_{-K}(u)\,du=1-A$. The backward secant is a lower bound for every supporting slope in this direction, proving (6).

Finally combine those lower movements with velocities **$-q_+$ and $-q_-$** for the respective data. Convex homogeneity bounds the supporting linear form above by the value at the displacement configuration. Every position in that configuration lies in $-K$. More importantly, conditional on the column sequence the data of each orientation form a separate tensor, all at **one** point for that orientation. The coefficient is a scalar. Thus this whole configuration is a restriction of a single common label of size $\exp(NI)$ on $-K$. At the point of each group insert its conditional vector, at the tag sites output the requested labels, and include the coefficient once. This works also when several of the points coincide. This uses the one-row hypothesis: there is no nontrivial row tag whose correlated values must be supplied at different displacements. Hence
$$
                         F-p_+\cdot q_+-p_-\cdot q_-\le I.           \tag{7}
$$
Combining (6) and (7) pays exactly the possible deficiency in (5), proving (4). In particular there was no need to prove that either horizontal variation vanished.

For the compact convex shape $K$ in [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) take a **fixed** inner polygon $P$ with zero and both prescribed extrema, and $d_{\rm Haus}(P,K)\le\xi$. Use $P$ for the lower tags. Apply the proof with copying polygons $K'$ approaching $K$ from inside, containing $P$, keeping the initial array and its power fixed. In (6) use $h_{-P}$, so the bound is at least $I(1-A)-O(I(r/b_0+\xi))$ independently of $K'$. In (7) the common label on $-K'$ costs at most $NI$. In (5) use $W(K')$ multiplying the group charges and the lower integral of $h_{K'}$ in the tag charge. By continuity (4) follows for $K$ with an extra $O(I\xi)$. In particular the number of auxiliary sites is fixed while taking the copy derivative. There is no growing-format continuity assumption.

Suppose now that $r=O(n^{-1/2})$, $\sum L_k=O(n)$ and $l$ is fixed. With this **single** $K$ the sector term tends to zero at fixed $b_0$ by 22e (2) and its reflection. This holds uniformly in all powers and count projections since $\sum_j\ell_{kj}=L_k$ and $I\le\log l$. It follows that
$$
     g_{H,T}(K)/N\ge 2\sum L_k-\rho,\qquad
       \rho=o_n(1)+O((\log l)\xi),                                  \tag{8}
$$
where the word limit precedes $\xi\downarrow0$ and $b_0\downarrow0$.

## 3. Application to the actual readings

The following points specify the presentation and the order of the limits.

1. Pass from the original common word to separate words by [11a](separating-opposite-readings-of-the-same-word.md) and [11l](separation-on-one-word-before-raising.md). The same word ultrafilter is used. Use any fixed sufficient raise. Translations in an affine frame only rename partition cells.
2. On each end apply [11j](reversing-coset-flags-by-group-multiplication.md) with $G=(\mathbf F_2^s)^n$, ordering the bit words by their weights. The digits are independent direct summands in each frame. Choose a strict opposite raise so all reversed digits have positive distance from zero, at most $O(n^{-1/2})$. Reverse the ends successively, retaining the already reversed label on the second application, as allowed by 11j §1. The error tends to zero after the hub limit, uniformly in the chosen local sample. The opposite rays are both present in this one array. One can use the full binary words here since every frame already comes from a group basis. The total log group size is $O(n)$.
3. Insert the tags of §2 on this product presentation. Their entire error is at most $(2b_0+\delta)\log l$ in price on either side. Use the same tags at the primes and in $H$. This last error is taken to zero before exhausting the primes.

For the sample assertion, retain finite lists of shifts and presentations jointly. The separations in step 1 hold on these limiting samples. Here are details concerning that use of the cited results. At fixed raise take the hub limits on finite words by [11b](the-hub-and-word-limits-commute.md). Along the word ultrafilter the limiting values at individual samples can be obtained by taking arbitrary sequences of supported local prices, one per length. Indeed on a finite list every point of the limiting support is approximable in this way, by testing open balls of radii tending to zero. The same applies after adjoining more tests by taking a joint limit and projecting. For these sequences all the integral matrix rules and geometric domination still hold. The proof of separation in 11l uses exact relabeling, subadditivity on the geometric side, switch upper bounds by the geometric ones and the prime column estimate. The error in 11l (5) is independent of the selected prices. In the repeated-word step of 11a §6 keep the original sequence indexed by $n$ on the repeated arrays of length $\lfloor n/k\rfloor$ too. There is no need to identify prices at distinct lengths having the same quotient. The signed common shifts and erasures in 11a §3 and [11k](arbitrary-recodings-by-permutations-of-positions.md) likewise use convexity, the pivot and dominance at the limiting samples. Thus one may work with the same samples in all three steps. For rank one there is also a direct way to pass equalities proven by averaging a nonnegative difference. A nonnegative continuous difference on the limiting joint support with zero integral vanishes on that support.

## 4. Every multiplicity and every prime

For a row of ones use the polynomial tensor of the last presentation, with $U_i$ on column $i$, leaving all centering scores aside. At power $N$ each coefficient is a count projection as in §2. With counts $N_i$ of total $N$ put $c_i=N_i/N$. Its exact squared Frobenius norm is
$$
                  \|T\|_F^2=\exp\{N(I+2\sum L_k)\}.
$$
Indeed in each register the anchor and output can be chosen arbitrarily and determine the digits given the column. All terms have coefficient one, and the column sequence is recorded. Apply 8g (2) to this **unscored integral** tensor and use (8). At every finite prime set $S$, with prices at scale $1/\log p$,
$$
 2\sum_{p\in S}\log p\,{\bf E}
                  \frac{H(T)-P_{p,1/\log p}(T)}N
                      \le I+\rho\le H_{\rm Sh}(c)+\rho.              \tag{9}
$$
This uses the first-order domination for different scales, as in [22c (2)](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#1-the-ground-comparison).

At fixed finite format and hub height apply [22c (7)](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#3-fixed-multiplicities) to any mean multiplicity $b$. With variables on the column tags, changing valuations changes the column shifts with minus sign, so that $\psi$ there is minus the shift conjugate. Restoring the common centering scores adds the same linear function of $b$ on both sides. The hub normalization also cancels. Use a single geometric maximizing mixture of counts at mean $b$. Each local maximum is at least the value on that mixture. By concavity of $H_{\rm Sh}$, (9) gives (3) for the finite presentation and $S$ with error $\rho$ plus an error tending to zero as $N\to\infty$ at fixed format. The latter is bounded by the two Gauss errors in 22c (3) times $2\sum_{p\in S}\log p$. The uniformity over all powers in (8) was used here.

To justify the subsequent limits, for a row of ones the normalized volumes of the original labels lie between $\max_i\beta_i$ and $\max_i\beta_i+C$ at infinite hub height. The lower bound is the one-column rule and the upper bound follows from monotonicity and the value at zero. The same applies with vanishing one-column errors at finite height and with fixed tag costs on modified arrays. In fact (9) can first be passed back to the unmodified finite-word volumes in the conjugate comparison just obtained, at cost at most $4(2b_0+\delta)\log l\sum_{p\in S}\log p$. Uniform additive errors in values give the same errors in conjugates.

For $b$ in the relative interior of the simplex the conjugate optimizations are on a bounded set after fixing $\max\beta_i=0$. A trial with one coordinate tending to $-\infty$ has objective tending to $-\infty$. The bounds needed here are uniform in the indicated order of limits. At fixed word length the one-column errors tend to zero and the values at zero are bounded for large hub height. After that limit the reversed one-column values have zero excess, and the values at zero are bounded along the word limit by §3 and geometric domination. Uniform Lipschitz continuity therefore allows finite nets in the shift coordinates and passage to the joint laws as in 13b §2. Take $h\to\infty$ at fixed word length, the word limit, and then $\xi,b_0\downarrow0$ with $\delta<b_0/4$. We obtain (3) on finite prime sets in the interior. Each limiting conjugate is finite and continuous on the closed simplex by the boundedness and convexity argument of 13b §2, with a bound uniform in the samples at each fixed prime. Approximation from the interior gives every $b$. Nonnegativity follows from integral domination. Monotone convergence over finite prime sets, using nonnegative normalized conjugate losses, and the elementary inequality for the conjugate of a mean prove (3) as stated. In particular the auxiliary-tag error is removed for each fixed finite set before this exhaustion, not summed over all primes while its height is fixed.

Finally restore any nonzero coefficients by the column rule. Their conjugate differences increase by the indicated content. Zero columns can be deleted. At a supporting vector of the geometric volume the conjugate difference bounds the actual price loss from above. Summing contents uses $\sum_p\log p\,v_p(d_i)=\log|d_i|$. This gives (1)–(2) by the scalar log-sum formula. When $l=m+1$ use the complementary row with signed minors, opposite hub and shifts $-\beta$ as in [22a §4](sharp-dyadic-comparison-for-opposite-gaussian-directions.md#4-complementary-rows-and-scope). The proof above works in coordinates with either hub direction called up, and the complementary multiplicities are $1-a_i$. This proves the claimed result. It also applies blockwise to direct sums of these tests with their actual common supports.

**Boundary.** The proof is on paper. In (7) the output in a one-row test is entirely grouped with its conditional register data. For several rows there is an additional row tag. Keeping it at one point still permits a conditional vector there, but (6) alone would then leave a term involving the row entropy. Giving the row tag several different displacement positions would require supplying a correlated sum on them. We have not made that substitution. Also, arbitrary nonaffine frames on larger alphabets need not admit the split group presentation used here.
