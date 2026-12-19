# How depth profiles change the CP391 receiver

**Proved on the original 168 physical rows, independently constructed and checked.** The unscaled integral rank-120 receiver of [CP391](common-active-filtered-comparison.md) works through a physical cap profile only when no selected high pivot asks for an unavailable digit. A receiver chosen separately for each profile can still have rank 120. A single integral receiver for several profiles need not: two simple profiles force rank 144, and arbitrary profiles force rank 168.

## Which rows get compressed

Keep the CP391 requirements: factor the physical word sums through an integral idempotent, retain the native high band and each chart’s actual source band, and respect the literal cuts and carried site action. In particular a target row stays on its actual two-site word. The CP391 source-band argument leaves at least 24 source and 72 low directions; the constructions below leave all of them unchanged.

For a high row fix its source $s$, its target partner $n$, and the order $j,k$ of the other sites. The three actual high descriptors are
$$
(s,n,j,k),\qquad (s,j,n,k),\qquad (s,j,k,n).
$$
They lie on the same target word and in the matching of that word; the site action transports them without changing the partner’s insertion position. The CP391 compression adds their three coordinates and puts the result in position 1. This preserves all four chart stages because it only moves highs on the same physical word and matching, and never moves any source or low coordinate.

At prime $p$ let $(h_1,h_2,h_3)$ be the physical caps. More generally, a separate sum receiver of depth $c$ followed by its unscaled return to position 1 descends exactly when
$$
h_1\le c\le \min_i h_i.
$$
The sum is well-defined precisely under the second inequality; the unscaled inclusion at the inherited pivot cap needs the first. Thus with the inherited pivot cap the published section descends exactly when position 1 is shallowest. A single cap per physical word ensures this, and transporting an unequal profile by a genuine site permutation preserves the test rather than curing a failure. The first positive-depth counterexample has pivot depth 2 and a contributing depth-1 coordinate: changing that contributor by $p$ is invisible in the input but changes the pivot by $p\bmod p^2$.

For the frozen integral projection, multiplying by $p^{(h_1-\min_i h_i)_+}$ is necessary and sufficient for descent at that prime; this is a scaled map, not an unscaled idempotent. Alternatively, lower the receiver and its pivot cap to the least input depth. If the inherited pivot cap $b$ must stay deeper than the available sum cap $a$, the extra information is precisely one independent tail $p^a\mathbb Z/p^b\mathbb Z$ for that triple. Merely choosing the lowest representative of the shallow sum does not define an additive lift into a deeper cyclic group. Each individual profile also admits an equivariant integral rank-120 choice: take a shallowest pivot on each actual triple, breaking ties by insertion position. That choice carries with the profile, but need not commute with lowering caps when the pivot changes.

## Exact simultaneous rank for position profiles

Suppose a finite family of physical profiles assigns the same cap to every high row with a given insertion position, within each profile. The three vectors $\sigma_1,\sigma_2,\sigma_3$ list those depths across the family. Order these signatures coordinatewise, identify duplicates, and let $m$ be the number of distinct minimal signatures. Then the least integral rank for **one** equivariant unscaled CP391 receiver descending through all those profiles, even at a single specified prime, is
$$
96+24m.
$$
The source and low directions account for the first 96.

For the lower bound fix a physical target word. Its stabilizer is the Klein four group $K$ and acts freely and transitively on the four high labels of each insertion position. The high block of the projection is therefore an idempotent on $\mathbb Z[K]^3$. Evaluate its $3\times3$ group-ring matrix at the trivial character to get an integer idempotent $M$ preserving the sum of the three positions. Any quotient matrix entry from position $i$ to $j$ is zero modulo $p$ if $\sigma_j\not\le\sigma_i$: some profile has a deeper output than input and then every corresponding integral coefficient must be divisible by $p$. Each distinct minimal-signature class is consequently invariant under $M\bmod p$, and on each such class the sum functional is still preserved and nonzero. This gives rank at least $m$ for $M\bmod p$. The rank of an integral idempotent is unchanged modulo any prime, since its image and kernel split integrally.

Over $\mathbb Q$ the high block splits into four $3\times3$ character idempotents. Every character of $K$ takes values $\pm1$, so those integer matrices are all congruent modulo 2 to $M$. Their ranks therefore agree with the rank of $M$; the argument works also when the clipping prime is odd. The high rank is at least $4m$ per word, even if the projection is allowed to mix the four labels at each insertion position. There are six target words. For the upper bound, in every actual three-row fibre choose one pivot for each minimal signature. Route each position to a pivot whose signature is no deeper in any profile, keeping each pivot fixed. This is equivariant, preserves sums and the actual stages, and has exactly the claimed rank.

For example, the two profiles $(1,2,2)$ and $(2,1,1)$ give two minimal classes. Keeping position 1 and summing positions 2 and 3 into position 2 attains rank 144. Either profile by itself admits 120. Three profiles, each shallow only at a different position, give rank 168. More generally a universal fixed projection through **arbitrary independently chosen two-depth physical caps** has every off-diagonal entry zero modulo $p$, by testing a shallow input and deep output. Preservation of the actual word sums then makes every diagonal entry one modulo $p$, so its rank is 168; the identity attains it.


## Profiles closed under the carried action

The same formula has a version for row-by-row caps, not just insertion positions. Require the family of profiles to be closed under the genuine site action. In each target word $E$, order signatures of its twelve actual high rows coordinatewise across the family. Form the minimal equal-signature classes and let $m_E$ be their number **up to the word stabilizer**. Then the minimum is $96+\sum_E4m_E$.

Indeed, the reduction of a column belonging to a minimal class can have support only in that class. Its total output sum remains one. After augmentation in the group-ring description, its nonzero image is supported in the insertion positions meeting that stabilizer orbit of classes. Distinct orbits of classes meet disjoint sets of insertion positions, since each position is a transitive set of four rows. This gives independent augmented directions and the same character-rank lower bound. Conversely, in each minimal-class orbit retain one full regular position orbit meeting that orbit of classes. It meets every class in the orbit by transitivity. For a representative $x$ of any other regular position orbit, choose a retained row in a minimal class below the signature of $x$ and send $x$ there. Extend equivariantly within the word and then by site transport to the other words. Freeness of the stabilizer on each row orbit makes this well-defined. All chosen output rows are fixed by the resulting idempotent and all their caps are no deeper than those of the corresponding inputs. This includes the insertion-position formula as the case where each signature is constant on a regular row orbit.

There can already be two minimal-class orbits in the site transports of a single heterogeneous profile. On word $\{0,1\}$ let $a=(0\ 1)$ and $b=(2\ 3)$. Starting with the descriptor using source 0 and outside order $(2,3)$, assign depth 2 to its $\langle a\rangle$-orbit in position 1 and to its $\langle b\rangle$-orbit in positions 2 and 3. Give other rows depth 1 and take all site translates of the profile. At each word the resulting signatures correspond to cosets of those two subgroups; the distinct signatures are incomparable, and the two subgroups yield two minimal-class orbits. The same rank-144 receiver works, and the frozen position-1 receiver fails on a transported profile.

No global or infinite-depth comparison is inferred. This is descent of a physical section, separate from [gluing three named sum views](../astra63/B-004-G-006-three-view-depth.md). The [finite replay](../../computations/check_cp391_capped_section.js) verifies the native row identities, mask and site carry for both exhibited ranks, and the explicit depth failure and scaled repair. The rank lower bounds are integral arguments, not numerical inferences.
