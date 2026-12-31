# The exact cost of ordered rewards

**AP-007.34x8j10, 31 December 2026.** [Paper, 23 pages](print/the-exact-cost-of-ordered-rewards.pdf) · [TeX](print/the-exact-cost-of-ordered-rewards.tex) · [Exact calculation](../../computations/support/ordered_reward_duality.py). Author proof, pending independent review.

Fix several lists of vectors in one vector space. Give each list a positive mass. We call such a weighted list an *atom*. For the interval model of [CP120-V](../intrinsic-comparison/shift-prices.md), each atom is a color on one interval of its grid, with mass the length of the interval. Entries of the same column at different intervals have the same vector, and earlier intervals must receive at least as much reward. The paper allows any partial order on the entries.

At each prime we want the largest loss over **all** rewards respecting that order. The optimal choice of columns can depend on the prime. The paper identifies a case in which every admissible choice gives the same answer at every place. Outside that case, using a single choice can overestimate the loss by an arbitrarily large amount, already at 2 and 7.

## The exact formula at a prime

Here is the rational case. For integer rewards $z_a$, let $M_g$ be generated over $\mathbf Z_p$ by the scaled columns $p^{-z_a}v_a$ of atom $g$. If $\Lambda$ is a full lattice in $\mathbf Q_p^d$, write $b(\Lambda)$ for minus the valuation of its basis determinant. The ordered comparison uses

$$
 \Delta_p(z)=\min_\Lambda
 \left[b(\Lambda)+\sum_g\mu_g\,\operatorname{length}
          ((M_g+\Lambda)/\Lambda)\right].
$$

For real rewards add the same uniform number in $[0,1)$ to each entry, take floors and average. The paper proves that this gives the convex optimization over lattices with real exponents.

Let $w_a\ge0$ be prescribed frequencies of total $d$. In each atom of mass $\mu_g$, distribute the mass over independent subsets $I$ of its entries. Write $\pi_{gI}$ for these masses and $U_I$ for the span of the selected columns. Require that the resulting frequencies dominate $w$ on every initial set of the order, have the same total, and satisfy

$$
                  \sum_{g,I}\pi_{gI}\dim(U_I\cap S)\le\dim S
                         \qquad(S\subseteq\mathbf Q^d).
$$

Call such a subdivision admissible. Let $c_I(\Lambda)$ be the minimum valuation of the maximal minors of the selected columns in a basis of $\Lambda$. [Theorem 1](print/the-exact-cost-of-ordered-rewards.pdf#page=4) gives

$$
 \sup_{z\ \mathrm{ordered}}\{w\cdot z-\Delta_p(z)\}
     =\min_{\pi\ \mathrm{admissible}}\ \sup_\Lambda
                  \left(\sum_{g,I}\pi_{gI}c_I(\Lambda)-b(\Lambda)\right).
$$

The value is infinite precisely when no admissible subdivision exists. [Sections 13–15](print/the-exact-cost-of-ordered-rewards.pdf#page=14) give a certificate using the actual intersection lattices before reduction. With the vectors fixed, a finite list of optimal pairs of rewards and lattices suffices for all feasible real masses and frequencies at the given prime.

## Successive rank gains

Order the entries in any way respecting their partial order. At a prefix $P$, let $V_g(P)$ be the span of its entries in atom $g$ and put

$$
 R(P)=\min_S \left(\dim S+
                \sum_g\mu_g\dim((V_g(P)+S)/S)\right).
$$

Assume the final rank is $d$. If $w$ records the successive increases of this rank, every admissible subdivision is optimal at every prime. The largest minimizing subspaces form a flag. At each step, the graded columns and the determinant of their basis change depend only on whether the one new entry is selected. Their weights are fixed by the single frequency of that entry. This explains why different dependencies between selections give the same cost.

[Theorems 2 and 3](print/the-exact-cost-of-ordered-rewards.pdf#page=5) compare the sum $\mathsf P(w)$ of the optimal losses weighted by $\log p$ with a real determinant $\mathsf A(w)$ defined in (4.3). For successive rank gains,

$$
 \mathsf A(w)-\mathsf P(w)=\mathsf h(\pi)
    +\frac12\sum_g\mu_g\sum_{a\in A_g}
              H_{\rm bin}(w_a/\mu_g).
$$

Here $\mathsf h$ is the [common arithmetic determinant](a-common-determinant-at-every-place.md) of the selected column injections with one identity output. The binary entropy is $H_{\rm bin}(t)=-t\log t-(1-t)\log(1-t)$, with $0\log0=0$. [Proposition 11](print/the-exact-cost-of-ordered-rewards.pdf#page=18) removes the entire entropy term by one finite refinement, preserving every prime loss and the global arithmetic cost.

## Two six-column tests

* [Sections 20–21](print/the-exact-cost-of-ordered-rewards.pdf#page=20) prove the lattice formula directly on a basis of directions and their sum. For the [original three half cuts](a-mixed-prime-invisible-to-every-scalar-minor.md) the two optimal losses add with weights to $\tfrac12\log14$, although every ordinary maximal minor is a unit at seven.
* [Section 22](print/the-exact-cost-of-ordered-rewards.pdf#page=22) gives two intervals and six columns with separately optimal loss zero at every prime. Every common subdivision costs at least $h\log2$, with equality attainable, for any prescribed positive integer $h$. Different pairs of columns become proportional modulo $2^h$ and $7^h$. These frequencies satisfy the initial-set constraints but do not arise as successive rank gains.

The ordered lattice formula is a hypothesis when using these conclusions on another flag system. The finite directions above and the interval systems of CP120-V have that formula. No general identification with the original signed operations is assumed.
