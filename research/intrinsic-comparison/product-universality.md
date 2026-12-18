# CP121-U. Simultaneous product limits and arithmetic at every fixed precision

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-121-interacting-packets-and-completion.md) · [Uniform estimate](uniform-shifts.md) · [Summed prices](product-prices.md)

## 1. Products and arbitrary finite tests

Take any fixed number of independent [shift packets](shift-flags.md). Each can use arbitrarily many colors, fixed in a finite calculation. No relation between growth rates is imposed. Write $b$ for the product dimension. In a column of an integral scalar matrix $B$ of full row rank, take one color per packet, allowing inactivity. Its frame is the tensor of the indicated adapted bases. Use increasing mass coordinates (highest scores first) and initially finite rational grids. A column step can be **any down-set of cells** in its product grid. Each column can use its own down-set and its own tuple of colors. In particular this covers a threshold on the sum of the actual scores with nonnegative amplitudes and separate increasing regradings, by approximation. All other columns can change simultaneously. Use integral tensor frames on the actual labels.

For a real reward table $z$ decreasing in each mass coordinate of each column take $J(z),\Delta_p(z)$ as in [CP120-V](shift-prices.md), with the determinant order subtracted inside the maximum for $\Delta_p$. Divide by $b$ throughout. A change of adapted frames does not affect the maxima by triangular substitution on the product order. For rank tests omit columns outside their down-sets. Partial image lengths modulo $p^h$ are included by adding emergency identity columns and using rewards $h$ on the tested inputs, zero elsewhere, just as in [CP120-U (1)](shift-universality.md).

**Theorem.** Each rational or field rank, $J$, each fixed $\Delta_p$ and each fixed-modulus image length has a limit. It equals the **supremum over all finite product flags** with the exact grid proportions, using arbitrary bases over the field for rank, unimodular integral bases for prices. One can optimize all finitely many readings simultaneously to any prescribed tolerance. Nested packet limits in any order give these same answers. For the variational formula one may eliminate any single packet by (2) below and take the supremum over finite flags on the others. This is a dimension-free prescription by finite optimization and supremum. It does not assert a finite bound on the sizes needed to attain a supremum.

## 2. Uniformity of the local minimum

Hold the other packets fixed, with product dimension $d$. In the packet being removed, of dimension $b_1$, group by color and interval $g$, of length $\mu_g$. In the scalar target of dimension $r d$ ($r$ original rows), form the module $M_g$ over $\mathbf Z_p$ from the other packet vectors tensored with their scalar columns and scaled by $p^{-z}$ at this interval. For now rewards are integers. Include one extra constant module as specified below. The modules are nested in a color, and inactive columns use a constant color. Write $L_0=\mathbf Z_p^{rd}$ and $v=-\operatorname{ord}_p\det$. Then
$$
 \Delta_p(z)=\frac1d\min_\Lambda
 \left\{v(\Lambda)+\sum_g\mu_g\,\ell((M_g+\Lambda)/\Lambda)\right\}+o(1),    \tag{2}
$$
where $\ell$ is length and the error tends uniformly to zero as the removed packet grows. For field ranks the analogue is [CP121-H (1)](uniform-shifts.md) on the other packets' column spans at each interval. For $J$ add the ranks of nested superlevel sets with successive reward gaps, including the lowest constant term.

Here are the additional details required for (2). For $c$ depending only on the scalar matrix, prime and reward range, the full scaled sum contains $p^c$ times the standard target by a scalar basis and the unimodular frames, and lies in $p^{-c}$ times it. Adjoin a constant module $p^c L_0$ without changing the actual sum. A minimizer can be taken between $p^c L_0$ and $p^{-c}L_0$. Enlarge by the bottom lattice, paying the increase in $v$ by disappearance of the constant term, then intersect with the top, decreasing $v$ without increasing any of the lengths. The finite interval gives attainment. Keep this redundant constant module in (2) throughout. The finite upper bound by any unaugmented objective and the limiting equality for the augmented one would also give equality of the two minima for fixed other factors by sending the removed packet to infinity.

For a minimizing lattice use $D_g=\overline{pM_g\cap\Lambda}$ and $A_g=\overline{M_g\cap\Lambda}$ in $\Lambda/p\Lambda$. The shrink and enlarge tests of CP120-V §2 apply to **all** subspaces since the clipped minimum is global. They give
$$
  \sum_g\mu_g\dim(D_g\cap W)\le\dim W,\qquad
  \sum_g\mu_g\dim((A_g+W)/W)\ge\operatorname{codim} W.
$$
Now CP121-H makes the first layer map from the $D_g$ injective up to $o(db_1)$ dimensions and the second from the $A_g$ surjective up to that error, uniformly in $d$. The lists give genuine nested scalar flags, with interval multiplicities, even when some steps coincide. As in CP120-V the kernel of the sum modulo $\Lambda\otimes E$ has that few generators by its subgroup killed by $p$. The missing part inside $\Lambda\otimes E$ has that few generators by reduction. Their exponents divide $p^{2c}$, so both length errors are negligible. Deviations of actual interval proportions cost $O(cr)$ times their total error after normalization. This proves (2). The bound by the minimum from above holds for **all** finite flags of the removed packet with exact proportions, by subadditivity modulo $\Lambda\otimes E$. Real rewards follow by common floor rounding as in CP120-V, applied to each fixed finite test.

## 3. Exchanging the sizes

At any stage pad a factor by identical copies to make its size a multiple of all grid denominators. Adjust each flag on a common adapted basis to the exact grid sizes. This changes a vanishing fraction of entries and costs a vanishing normalized error by basis comparison, for each fixed test. For a finite flag of a matching dimension the preceding upper bounds apply even if it is unrelated to the shifts. Thus replacing any one finite factor by a large shift increases every specified reading up to an error uniform in all the others. Replace one at a time. This proves the supremum assertion, including simultaneous maximization, and independence of order. The proof also gives the same lower bounds when some factors are arbitrary fixed finite flags.

For one fixed finite choice, bounds for combinations of input cuts are obtained by using more scalar columns. Arbitrary coordinatewise monotone sets and bounded tables are approximated from within and without by rational grids. For a down-set, the difference between lower and upper grid approximations is bounded by the mass of boundary cells, at most the sum of mesh widths up to endpoint strips, by telescoping one coordinate at a time. For unbounded integrable rewards take the $L^1$ extension. The basis maxima are Lipschitz with constant one in the sum of column $L^1$ distances. Real stage scores require uniform integrability when directly identifying a limit with this extension, as for affine Gaussian rewards. Arbitrary scores **with cells incomparable in the product order** can be interleaved freely subject to the stated order. Every greedy path is therefore covered.

## 4. Infinite depth and primitive operations

For a fixed integer presentation $C$ on down-sets, let $R$ be its limiting rational image rank, $J_{p,h}$ its limiting image length divided by $hb$. Then
$$
    0\le R-J_{p,h}\longrightarrow0
                    \quad\text{as }p^h\longrightarrow\infty .             \tag{3}
$$
Indeed choose one finite rational witness of rank at least $R-\epsilon$ in normalized units. Its flags can all be given integral unimodular frames by saturation of the rational chains. For all but finitely many primes its normalized image length at every depth equals that rank. For each of the others it approaches that rank by Smith form. Apply the supremum theorem and then let $\epsilon$ decrease. For arbitrary down-sets use the same grid approximation uniformly, since the lengths are divided by depth. Uniformity holds over all such down-sets for fixed scalar data by finite nets. Equivalently, if $d_{p,h}$ is the normalized limiting number of nonzero Smith entries divisible by $p^h$, then $d_{p,h}\le R-J_{p,h}$. Thus the entire array tends to zero outside finite sets, including the large-prime direction. This answers both distance tests of [CP121-C](completion-boundary.md) on this language.

Take primitive expressions formed by finite sums, intersections, scalar rational (pre)images and external sums. Present each as $P\ker(A:D\to L^a)$ on elementary inputs as in [CP120-U §3](shift-universality.md). All rational ranks follow by stacking. For a scalar output $g$ the true defect is a subquotient of the raw torsion for $(A,gP)$, also for successive indices by adjoining a full variable. Thus each layer count satisfies the same upper bound by the elementary divisor criterion there.

Here one must **not** assume finite stabilization. At fixed $p,h$ use the group defined by
$$
 Ay=0\bmod p^{2k+h},\qquad Py=p^kx\bmod p^{k+h},
                    \qquad x\bmod p^h .
$$
The two errors of CP120-U §3 are bounded in length divided by $b$ by $h$ times the sum of the normalized layer counts at $k+1$ for $A,(A,P)$, at that finite stage. The first is the loss from dividing the exact kernel image by at most $p^k$ inside its saturation. The second comes from the extra approximate kernel coordinates modulo $p^{k+h}$. Compute sizes of these groups and their scalar images by differences of two stacked log kernel sizes at the higher precision. Take the packet limit at fixed $k$ first. By (3) the error tends to zero as $k\to\infty$. This proves convergence and intrinsic values on actual primitive expressions and their fixed-modulus images. It also proves (3) for their maps by subquotients and Cesàro averages. On rank completion the same vanishing follows by the uniform distance bound of CP121-C. Finite support and summability are different assertions.

All this uses actual tensor bases. Disjoint tensoring and simultaneous permutations of factors or their flag names preserve the resulting calculations. The amplitude matching of CP120-S §4 preserves whole-packet refinements. Applying the same matching to a finite grid in each factor gives the result for all the down-sets above. It does not turn a mixed permutation of the underlying physical alphabet into a permutation of the packet names.

**Fixed rational grids.** [CP-125](finite-grid-witness.md) proves that the rational rank maximum is attained by one finite integral witness for a finite list on such a grid. This implies finite prime support and a bound on the full limiting all-prime sum of layers. [CP-126](finite-grid-depth.md) additionally proves finite limiting depth at each exceptional prime for that fixed grid. Neither bound is uniform over grid refinements.

[CP-128](finite-grid-joint-witness.md) attains the fixed-grid profile with one finite integral witness at all primes and depths for the specified finite lists, including their primitive-map readings via control stacks. Its algebraic-unit specialization supplies no real height bound.
