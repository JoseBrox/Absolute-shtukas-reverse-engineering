# An entropy deduction for three one-step flags

**A strengthening of a known restricted bound.** The [quadratic comparison with secondary planes](../intrinsic-comparison/hexagonal-secondary-prices.md) already gives the basic bound when one tensor factor uses three flags with one proper subspace each. Here the other factor still has unrestricted flags, but the ordered price satisfies the stronger bound
$$
L_B(d)\le C_2(B,w)-\frac{\log3}{4\log2}\sum_j h(s_j),
\qquad h(t)=-t\log t.
$$
The inequality uses one supported transport $w$ with unit row sums and the original column totals $s$, for all primes and ordered rewards. It holds on the native rational grids and by the ordered approximation of CP121-T. Three flags with arbitrarily many steps are not covered. The new conclusions are the stated entropy deduction and a direct proof with a fixed first-factor comparison; the underlying quadratic coefficient is not new.

## A fixed comparison realizing the required ranks

Three subspaces have a direct-sum normal form of coordinate lines, labeled by which of the three subspaces contains them, and planes with the three full named lines $e_1,e_2,e_1+e_2$. To see this, split the common intersection by a projection preserving the subspaces. Split the remaining pairwise intersections by projections vanishing on the third subspace. The remaining intersections are pairwise zero, so the part of the third inside the sum of the first two is the graph of an isomorphism between its two projected images. Take matching bases for that graph and split the remaining complements. This is the one-step case of the [flag and two subspaces decomposition](../intrinsic-comparison/arithmetic-of-one-flag-and-two-subspaces.md).

The multiplicities are determined by the three dimensions, their pair and triple intersections and the dimension of their sum. For prescribed dimensions their generic values are the transverse ones. Holding the second factor fixed, each of the finitely many requested prefix ranks is maximized on a nonempty open condition on first-factor frame matrices: some corresponding minor is nonzero. These conditions have a common point with the generic triple type, as a finite intersection of nonempty Zariski open sets in the space of frame matrices. The same integral line and plane model represents that type for every fixed second factor; in a finite field one may first argue over its algebraic closure, then descend the rank of the actual integral model. At exact rational grid proportions its multiplicities scale with dimension, so it suffices to use one finite first-factor comparison. This argument concerns geometric rank, not equality of all prime-power prices in arbitrary integral frames.

In each line or plane summand of that model, restrict the second-factor path. The original geometric rank path is the dimension-weighted sum of the restricted paths, because the [product-limit theorem](../intrinsic-comparison/product-universality.md) allows simultaneous approximations of all their prefix maxima. For each fixed prime and ordered reward, it likewise supplies a single second-factor comparison approximating all finitely many restricted prices at once. The native price is therefore bounded above by the weighted sum of the charges of the restricted paths; no distinct second-factor frame is chosen per summand.

## The plane estimate on the actual selected columns

Put on each plane the determinant-one positive form
$$
Q=\frac{2}{\sqrt3}\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix}.
$$
Each named primitive generator has log length $\ell=\tfrac14\log(4/3)$ and any two form a unimodular basis. In a plane use the named step of each column and another generator as its adapted basis; use any such pair for an inactive column. This expands the chosen path to a one-factor path on actual integral columns, with the original second-factor colors and a compatible refinement of ties. All complete prefixes have the original marked spans.

Apply the [one-factor volume inequality](../intrinsic-comparison/shift-prices.md#4-paying-at-all-primes-together) with scalar metric $M$ tensored with $Q$. In each selected atom, group the vectors by original scalar column $v_j$. If both plane directions occur, their grouped area is $\|v_j\|_M^2$, since their plane determinant is a unit. If just one occurs, the length is $\|v_j\|_M e^\ell$. The complete wedge volume is at most the product of the grouped volumes. The normalized mass of singleton groups for column $j$ is at most $\min(s_j,1-s_j)$, since each singleton consumes one selected direction and one unselected direction. This gives
$$
L_B(d)\le \sum_j s_j\log\|v_j\|_M-\tfrac12\log\det M+
\ell\sum_j\min(s_j,1-s_j).
$$
The analogous estimate on a line has no last term. This is a fixed-prime comparison followed by the all-prime inequality, not an untruncated determinant limit.

Use the leverage metric and determinant-to-transport bound of [CP121-T §6](../intrinsic-comparison/product-prices.md#6-the-complementary-determinant-and-the-transport) on the original scalar matrix. Its deduction is $\tfrac12\sum_j h(s_j)$. Since $h(t)\ge(\log2)\min(t,1-t)$, the remaining deduction is at least $(\tfrac12-\ell/\log2)\sum_jh(s_j)$, as asserted. Averaging the transports over summands preserves the original row and column totals. The inequality survives averaging because the entropy term can be written as one half of the sum of column conditional entropies, plus $(1/2-\log3/(4\log2))\sum_j h(s_j)$, both concave. The same concavity applies to the CP121-T mixture for feasible allocations. Thus this is a single transport for the unrestricted choice of primes and rewards.

## Verification and boundary

An exact native example with all three lines in both factors has scalar columns $(1,0),(0,1),(2,3)$. In each column take the three high cells of its two-by-two product order and process these sets in the order $1,3,2$. The selected integral basis determinant is $-18$, the totals are $(3/4,1/2,3/4)$, and the same prime-2 and prime-3 binary reward tests as in [G-007](B-005-G-007-quadratic-two-packet-price.md) give the matching charge $(\log2+2\log3)/4$. Here both factors really have three lines; their integral triangle models maximize fixed-factor ranks by the argument above. A second example with four scalar columns gives the same exact charge with different marginals. Neither example proves optimality of the entropy deduction.

Noether’s returning Astra pair supplied the [construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f32792ca0a1586a2ca3fba5eed82d5e7acb55236/mailbox/replies/G-008-astra-construction.md) and independently pinned [prior-art review and stronger plane argument](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2fbf4a72dd47899b58c98d6740241f4c2830d4e8/mailbox/replies/G-008-astra-hostile.md). The [construction replay](check_B006_G008_three_subspaces.js) and [independent replay](check_B006_G008_hostile.js) check the normal forms, true mixed ranks and exact prime fixtures. These calculations are not a Lean verification. This result is an ordered estimate on a specified class of flags; it neither solves the unrestricted two-factor price nor settles the common sixteen-letter comparison.
