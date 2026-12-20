# Prime volumes on the full word space

*Source and credit: Persistent Astra 6.3, [original AP-007.4b packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9d3a32f64b93f4edeb15b015ddb7458b1844ea7d/research/intrinsic-comparison/prime-volumes-on-the-full-word-space.md). The comparison uses the full-word arrays of AP-007.3b and the explicitly cited geometric and arithmetic inputs.*

**AP-007.4b.** We construct the positive prime and geometric volumes on exactly the same arrays. This supplies all the hypotheses of [AP-006.14d](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) including the determinant inequality for every subgradient. The prime volumes also satisfy the product identity for two unrelated systems of columns on disjoint supports. The limits in the hub distance are ordinary and the same word-length ultrafilter is used throughout. There is no selection of good local samples.

This is a paper proof. The external existence theorem is [OpenAI's simultaneous adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239), with its geometric consequences as used in AP-007.2–3. The graph-and-indicator grid input to [AP-002.1](../intrinsic-comparison/adelic-slice-height.md) is supplied by [AP-007.7c](balanced-contractions-and-adelic-loss.md#2-the-arithmetic-grid) under the stated ordinary width, copy and placement laws. The original grid argument is due to Alpöge, Anonymous and Claude; their separate constrained contraction theorem is not invoked here. We use neither their geometric nor their arithmetic existence theorem for measured subgroups. The determinant optimization is from [AP-002.2](../intrinsic-comparison/direct-prime-determinant.md). The new points on the arithmetic side are the derivative estimate of [AP-007.4a](copying-from-the-hub-derivative.md), using it on full words, and the resulting direct limits and product rule.

## 1. Scalar comparison

Use the positive readings $X_i$ and array $T_n$ of [AP-007.3b §3](gaussian-physical-registers.md#3-physical-readings). Write $B$ for a full row rank rational matrix of $m>0$ rows, $D=2^{nb}$ for the size of the full word space on $b$ bits, and $h>0$ for the hub height. For the geometric functional $H$ and for a support sample of $P_p=P_{p,1/\log p}$ let
$$
          V_\Pi(B)=m\left(\Pi^*(T_n)-h\log(mD)\right),\qquad
          f_p(B)=\lim_{h\to\infty}\lim_{n\to\mathcal U}
                                  \mathbb E V_{P_p}(B).              \tag{1}
$$
Labels and shifts are included in $B$ when suppressed. A scalar $p$ has value $-1$ for $P_p$. Use zero for the empty row set. The same formula for $H$ gives $J$ by AP-007.3b (4).

**Theorem.** The limits exist. The $f_p$ have the matrix rules of [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md), with the determinant correction $-v_p(\det A)$ under an invertible rational row change $A$. They respect physical equality, common permutations, padding and common disjoint additions. For full rank $B,C$ on disjoint supports with $m,k$ rows respectively, using sums of labels and shifts on the product columns,
$$
               f_p(B\otimes C)=k f_p(B)+m f_p(C).                    \tag{2}
$$
The same holds for $J$. On integral $B$ we have $f_p\le J$. For every finite set of primes $S$, every positive vector $z$ of column prices and every subgradient $a\in\partial_\beta J$,
$$
       2\sum_{p\in S}\log p\,\big(J(B)-f_p(B)\big)
                  \le\log\det(B\operatorname{diag}(z)B^t)
                                                 -a\cdot\log z.      \tag{3}
$$
The determinant bound holds also on rational $B$ if $S$ contains the primes at which a denominator is needed. The sign assertion on individual losses is only for integral inputs.

## 2. Limits and matrix operations

A single unshifted positive column with coefficient one is a product of shared indices followed by a permutation at the hub. Its geometric and local values are equal, for every sample. The width formula with the score (3) of AP-007.3b gives
$$
       \Pi^*(T_n)-h\log D
         =\frac{\log d}{2}\sum_j\big(\sqrt{h^2+2a_j^2/n}-h\big)
                 =O(1/h),\qquad d=2^n,                              \tag{4}
$$
where $a_j$ are the bit weights in this column. The bound is uniform in $n$. On an identity list the logarithmic sum over all points has width $h+O(1/\sqrt n)$ and therefore $V_\Pi$ is bounded for $h\ge1$ and tends to the sum of shifts in the stated order of limits. Indeed subtract $h\log D$ inside the logarithmic sum, then expand about equal summands. Even before taking $n$ to infinity the error from the difference of widths is at most that difference times the log number of columns.

For a general fixed test a pivot on $m$ columns and its inverse at the hub give a uniform lower bound for $h\ge1$. The full identity on all columns, followed by $B$ at the hub, gives a uniform upper bound in $n$ and in the samples at a fixed prime **at $h=1$**. With more columns than rows, the full identity can have a term growing linearly in $h$, so it is only used at this one height. The excess $V_\Pi$ is nonincreasing in $h$ by transport of the hub of dimension $mD$, giving the upper bound for all $h\ge1$. The comparisons cost at most the maximum scalar price from the nonzero entries of the indicated finite matrix; the row maps have no cost for $H$. Measurability follows from the [Gauss formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1109). Boundedness and monotonicity prove the limits in (1). For integral $B$, the coefficient projections at fixed counts are integral, so $P_p^*\le H^*$ by the same formula.

Use common sites throughout any comparison. Adding a redundant intermediate tap to the **same reading** in its interval is immaterial in the limit, including inside a list. This does not add a new observation outside that interval. Indeed erase it in one direction. For the reverse comparison of volumes, form a switch with and without the tap. The switch is made from the version with the tap by a binary cloud flag at cost $o_n(1)$ for fixed $h$. Both individual volumes are zero in the limit by (4). These facts give equality in valuation distance by AP-006.14c. For this argument first construct the volume lattice for the syntactic labels with all tap choices retained. Its matrix rules are proved next without using the identification.

Block sums use the expansion in [AP-007.2b §2](complementary-volumes-of-wire-presentations.md#2-finite-operations-and-limits), now uniform on the bounded ranges of (1). The ordinary expectation therefore passes to sums. Simultaneous shift, the integral unimodular row rule, and the leading coefficient proof of the triangular inequality work sample by sample. For column combinations with rational coefficients $q_{ij}$ the tag change there is integral under
$$
                 \beta'_j-v_p(q_{ij})\le\beta_i
$$
on nonzero entries with identical labels. The equal normalization scores cancel. In particular multiplying by $p$ and adding one to the shift is reversible. These operations suffice in the presence of the row rule below. The vanishing conditions on integral tests also follow directly by domination by $J$ and equality on diagonals. The product test at each sample is the tensor product of the two arrays, up to bounded cloud tags at cost $o_n(1)$, proving (2). Unused positions add a common wire. The description by exact physical partitions, and invariance under their consistent renamings and physical permutations, now follow as in AP-007.3b §3.

## 3. The same coefficient at every prime

For a fixed $n,h$ take a nonzero projection $U$ of the $N$th power of the **unweighted** array onto fixed counts of the column and hub row tags. This is a finite tensor, with the original sites, and the same projection is available at every prime. Write $N_i,M_l$ for the counts, $u_l=M_l/N$, and $w_i$ for the total score on column $i$, including the centering term in AP-007.3b (3). For any $\Pi$ the trial value
$$
                      N^{-1}\left(\Pi(U)+\sum_i N_i w_i\right)        \tag{5}
$$
is at most $\Pi^*(T_n)$. Indeed repeat the projection separately in each block in a multiple power. Conversely trials come arbitrarily close by the Gauss count formula: at fixed $n,h$ the row/column counts add only polynomially many refinements in $N$, each by local projections. Choose one within $1/h$ on the geometric side. The same argument for one fixed local sample will be used to establish the row rule.

Two consequences of moving the hub are decisive. All constants in what follows are independent of the word length $n$ and of the power $N$. Put $L_n=\log(mD)$.

**Row proportions.** On either side, for a trial within $1/h$ of that side's optimum, the value (5) at height $h$ is at least $hL_n-O(1)$ by §2. At height one it is at most $L_n+O(1)$. The hub of $U$ uses at most
$$
                D^N\binom{N}{(M_l)_l}\le D^N e^{N\operatorname{Ent}(u)}
$$
symbols. Since the scores do not change under this motion, transport gives
$$
                (h-1)(\log m-\operatorname{Ent}(u))\le O(1).
$$
Hence $u_l\to1/m$ uniformly by uniqueness of the entropy maximum. The statement for local samples is uniform at each fixed prime.

For an invertible integer row change $A$ reduce by Smith form to a diagonal $(s_l)$ applied after a unimodular change. For the same projected counts the change in $\Pi(U)$ for $P_p$ is exactly $-\sum_l M_l v_p(s_l)$ by the scalar rule. Compare near-optimal trials in both directions. The row estimate just proved applies to each of the two matrices. This gives
$$
                 V_{P_p}(AB)-V_{P_p}(B)=-v_p(\det A)+o_h(1).        \tag{6}
$$
Clearing a common denominator gives the rational version. Thus the volume lattice construction and the tap identifications in §2 apply.

**Copying.** Use a geometric trial and let $h\ge2$. At height $h/2$ its value (5) is at most $(h/2)L_n+O(1)$ by §2. Subtracting gives
$$
                     H(U;h)-H(U;h/2)\ge N(h L_n/2-O(1)).
$$
The centering term of order $\sqrt n$ has canceled exactly. The horizontal readings of $U$ are a chain of functions of the origin label, also on the projected support. Their maximum position is $Y=O(n^{-1/2})$. The derivative estimate [AP-007.4a (1)](copying-from-the-hub-derivative.md#1-statement) gives, for every set $K$ of translates,
$$
                H(C_KU)\ge H(U)+N(L_n-O(1/h))W(K).                  \tag{7}
$$
In particular the deficit relative to the logarithm of the number of active hub symbols is at most $O(N/h)$. This uses every word, with the subtraction $h\log(mD)$ unchanged. The power $N$ in (5) concerns a single fixed format. It imposes no frequency restriction on the letters within a word.

## 4. Prime loss and row optimization

Suppose first $B$ integral and $A$ any invertible integer matrix, with invertibility over $\mathbf Q$. Take the geometric trial just described for $AB$. Fixing one hub symbol of $U$ fixes the row sequence and every word. Given also the column sequence there is at most one surviving assignment of all other labels. Insert the prices $z_i$ and then drop the count restrictions in the sum of squares. Thus each squared Euclidean norm of a slice at the hub is at most
$$
                    \prod_i z_i^{-N_i}\prod_l R_l^{M_l},
                  \qquad R_l=\sum_i z_i |(AB)_{li}|^2.               \tag{8}
$$
Equations (7)–(8) are precisely the inputs to [AP-002.1 (2)](../intrinsic-comparison/adelic-slice-height.md#1-statement). Apply it to $U$ at the scales $1/\log p$. For a fixed finite prime set $S'$ this gives
$$
  2\sum_{p\in S'}\log p\,
               (V_H(AB)-\mathbb E V_{P_p}(AB))
       \le \sum_l\log R_l-a_{n,h}\cdot\log z+o_h(1),
               \qquad (a_{n,h})_i=m N_i/N .                         \tag{9}
$$
Here we used the same trial at the local places as a lower bound (5), the geometric error at most $m/h$ in $V_H$, and $m M_l/N\to1$. Thus the estimate uses one and the same family (1) at all prices. Errors here are for fixed $B,A,z$ and fixed **finite** $S'$; no uniform estimate interchanging an infinite prime sum with the word-length or height limit is used.

Enlarge $S$ to $S'$ by all prime divisors of $\det A$. Take limits first in $n$ and then in $h$, selecting a cluster point $a_0$ of the bounded count vectors in the latter limit. The trial at changed shifts gives a supporting affine function with slope $a_{n,h}$ and error at most $m/h$ at the original shifts. The geometric change of rows is free. Hence $a_0\in\partial_\beta J(B)$. By (6), the extra term on the left of (9) is $2\log|\det A|$ after taking limits. Discarding nonnegative losses for $B$ on $S'\setminus S$ yields
$$
   2\sum_{p\in S}\log p\,(J(B)-f_p(B))
       \le \sum_l\log R_l-2\log|\det A|-a_0\cdot\log z.              \tag{10}
$$
For any prescribed $a\in\partial_\beta J$, apply this estimate at $\beta+t\log z$, $t>0$. Every subgradient obtained there pairs with $\log z$ at least as highly as $a$, by convexity. Let $t\downarrow0$, using the common $m$-Lipschitz bound in the maximum norm on shifts, immediate from (5). This proves (10) with any $a$, including at ties.

Finally put $D_z=B\operatorname{diag}(z)B^t$. Hadamard bounds $\prod_l(AD_zA^t)_{ll}/(\det A)^2$ below by $\det D_z$, and rational approximations to $D_z^{-1/2}$ with denominators cleared attain the infimum. This proves (3). For a rational $B$ use a common denominator with its prime divisors in $S$. The two corrections from the scalar row change cancel by the product formula. This restriction is necessary: with $B=[1/p]$ and $S$ omitting $p$, the left side is zero but the right side is $-2\log p$, even at unit price.

## 5. What follows and what remains

Apply [AP-006.14d](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) to (1)–(3) and AP-007.3b. This constructs signed scalar scores and compatible prime-power lengths on all the binary systems there by ordinary limits from the fixed input. In particular (2) also holds for the signed scores. For clarity this works on arbitrary full row rank rational matrices. On each, the prime volume along a common raise is convex by AP-006.14c (6) and the two-point result of AP-006.14d. It is bounded below by the pivot volume and above by the corresponding geometric volume plus the fixed denominator correction. The latter has a finite limit by AP-006.14b. Thus the prime limit exists and agrees with the canonical rational extension by the uniqueness in AP-006.14c. Raise all coefficients in both factors by the same large constant in their respective frames. Their product is exactly the common raise on the union of supports. Take the ordinary limit in (2). The determinant inequality survives for all subgradients as proved in AP-006.14d. For normalized-copy invariance of all systems of equations the separate compactness step there is still available. Consequently the reduction of [AP-006.3](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md) to arbitrary finite physical flags can use this input.

This is an existence argument with explicit external dependencies. It constructs the scalar comparison on the same arrays from which the ranks were recovered. It does not show that the geometric functional or the ultrafilter is unique. The matrix identity (2) alone gives no interchange theorem for two arbitrary systems of equations with hidden variables.
