# The quadratic ordered bound for two tensor factors

**Proved and independently checked when at least one factor uses no more than two flags.** The other factor may use any number of flags, and every column may depend genuinely on both factors. The exact coefficient of row entropy is $1/2$. This gives the quadratic bound for a mixed class not covered by the former one-active-factor restriction. The unrestricted two-factor question remains open. See the [entropy deduction for three one-step flags](B-006-G-008-three-flag-entropy-deduction.md) for a separate, still restricted strengthening and its prior-art distinction.

## Statement

Use the [CP121-T ordered comparison](../intrinsic-comparison/product-prices.md) and [CP121-U product limits](../intrinsic-comparison/product-universality.md). Let $B$ be the full-row-rank integral scalar matrix. Each column has its own pair of flags, ordered rewards on a rational product grid and down-sets in the product order; inactivity means no cut in that factor. Suppose one factor uses at most two distinct active flags across all columns. For every feasible ordered allocation $d$ with column totals $s$, there is a single matrix $w$ supported on the nonzero entries of $B$, of unit row sums and column sums $s$, such that the normalized charge satisfies
$$
L_B(d)=\sum_p\log p\;\sup_z\{d(z)-\Delta_p(z)\}
 \ \le C_2(B,w)
 =\sum_{ij}w_{ij}\log|B_{ij}|+\tfrac12\sum_{ij}(-w_{ij}\log w_{ij}).
$$
A zero weight contributes zero. The same ordered approximation as in CP121-T gives its extension beyond finite rational grids. No claim concerns the raw untruncated indices of a chosen sequence of shift frames.

## Put the two flags in opposite coordinate orders

Hold the other factor fixed. Two complete flags over a field split on a common basis with some relative permutation. One way to see this is to assign to each successive one-dimensional quotient of the first flag the least step of the second that has nonzero image in that quotient. The intersection dimensions telescope, so every step of the second is assigned once, and the chosen representatives adapt to both flags. Refine the original partial flags just for this argument; the tested down-sets do not change.

In these coordinates, a tested prefix of the columns becomes a direct sum over first-factor coordinate labels. Its summand is the sum of two subspaces in the scalar row space tensored with the fixed second factor. Each subspace is nested along its own flag order because each column test is a down-set. Any inactive contribution is fixed and can be divided out. If $U\subseteq U'$ and $V\subseteq V'$, then
$$
\dim(U'+V')+\dim(U+V)\le
\dim(U'+V)+\dim(U+V').
$$
The spaces on the right sum to $U'+V'$ and their intersection contains $U+V$. Successive exchanges therefore maximize the sum of the coordinate dimensions by pairing the two orders oppositely. The same opposite pairing works for every prefix, over every field and for any fixed second factor. It is an actual unimodular comparison, not a simultaneous integral splitting of the original flags.

The intersections of the grid intervals with their reflected intervals have exact rational proportions $\mu_a$. In each such first-factor coordinate group the original problem restricts to a one-factor problem on the second factor. CP121-U gives simultaneous rank maximization of all finitely many restricted prefixes there, so the actual limiting greedy path is the weighted sum of the restricted paths $d^a$, and its column totals are $\sum_a\mu_a s^a$. For each **fixed** $p,z$, CP121-U likewise supplies one second-factor comparison attaining all restricted prices to any requested tolerance, with the opposite first-factor comparison kept fixed. Taking direct sums then gives
$$
\Delta_p(z)\ge\sum_a\mu_a\Delta_p^a(z^a).
$$
A collection of incompatible second-factor frames, one for each group, would not justify this inequality.

Apply the [one-factor bound](../intrinsic-comparison/shift-prices.md#1-statement) to each restricted path. Its transport $w^a$ works across primes and ordered rewards. The separate suprema at each prime, first summed over a finite prime set, give
$$
L_B(d)\le\sum_a\mu_a L_B(d^a)
 \le\sum_a\mu_a C_2(B,w^a)
 \le C_2\left(B,\sum_a\mu_a w^a\right).
$$
The final step is concavity of the entropy on each row. The average matrix has the required column totals. For feasible allocations, use the CP121-T greedy-path domination by a convex mixture with the same mean column totals; apply the same concavity to its transports. Neither step chooses a transport separately for each prime.

## A single determinant when both factors have two flags

If both factors satisfy the two-flag condition, oppose first one then the other. The resulting comparison uses common integral coordinate bases in both factors and realizes every rational prefix rank at once. Greedy selection now chooses a basis of scalar columns separately in each product coordinate $\eta$. The determinant of the selected basis is one nonzero integer $M=\pm\prod_\eta\det B_{I_\eta}$. At any fixed prime and ordered reward, the same finite comparison proves $\Delta_p(z)\ge d(z)-b^{-1}\operatorname{ord}_p M$. Thus the all-prime charge of the greedy path is bounded by $b^{-1}\log|M|$. It is supported only at primes dividing nonzero maximal scalar minors. This finite support bound is for the ordered charge, and not a uniform assertion about other presentations or the phase count.

For example, take columns $(1,0),(0,1),(2,3)$, opposite half orders in each factor, and flag pairs $(+,+),(+,-),(-,+)$. Each starting set consists of the three high product cells (it omits the cell low in both factors). Process the first, third, and second starting sets in that order. On the four product coordinates the selected pairs are $(1,3)$ twice, $(1,2)$ once, and $(2,3)$ once, giving $|M|=18$. The charge is exactly $\log(18)/4$: reward the starting sets of columns 1 and 3 at prime 3, and those of 2 and 3 at prime 2. In each case the two rewarded scalar columns collapse onto a single line, so the rewarded part has normalized residue rank at most one on **every** finite comparison and the opposite comparison attains one. The unit columns span the integral ambient when unscaled, so for these binary rewards the arithmetic price is exactly that residue rank. The two gaps are $2/4$ at prime 3 and $1/4$ at prime 2.

## Boundary and verification

Three half-dimensional subspaces can be pairwise transverse on one integral lattice (two axes and the diagonal). Three coordinate half-subsets of a single basis cannot reproduce all three pair ranks: the sum of their pairwise intersection sizes is at least half the dimension, so some pair loses at least one sixth in normalized rank. This is a limit of the coordinate comparison, not a counterexample to the arithmetic inequality. The general estimate [below $0.56105$](../intrinsic-comparison/dyadic-two-packet-price.md) still applies without the restriction.

Noether’s returning Astra pair supplied the [two-limited-factor construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/afc20e4ff9fd0ca265c156a8a055634a3dabe554/mailbox/replies/G-007-astra-construction.md) and the independently pinned [one-limited-factor proof and hostile controls](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/84a364cb94d9ae512290742a9415b16a978821bc/mailbox/replies/G-007-astra-hostile.md). The [finite determinant replay](check_B005_G007_two_colors_each.js) recovers the exact mixed example, and the [independent rank and transport replay](check_B005_G007_hostile.js) checks the wider comparison with a non-coordinate second factor held fixed. These checks complement the limiting proof and do not constitute Lean verification.
