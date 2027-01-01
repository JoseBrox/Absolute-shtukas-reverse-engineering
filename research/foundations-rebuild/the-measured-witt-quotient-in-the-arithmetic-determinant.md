# The measured Witt quotient in the arithmetic determinant

**AP-007.34x8j27, 1 January 2027.** [Proof, 30 pages](print/the-measured-witt-quotient-in-the-arithmetic-determinant.pdf) · [TeX](print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex) · [Checks](../../computations/support/witt_quotient_in_the_arithmetic_determinant.py). Submitted for review.

## The construction

For an arithmetic row with a decreasing filtration $z$ and full lattices $M_1\subseteq M_0$, take the primitive intersection of the step $z_b$ with $M_1$ above height zero and with $M_0$ at or below zero. Integrate its arithmetic degree, subtracting the degree of the whole row on the nonpositive half. This keeps the given metric. Equal lattices recover the ordinary ordered modification, including the old right Rees lattice of [j26](ordered-prime-costs-and-a-compensator-for-the-cut.md). A single unchanging lattice on the original row cannot give all these readings. The additional price on a line can be proportional to $\max(b,0)$ whereas a fixed change is linear in $b$.

At a moving place, write $j$ for primitive first reduction. For two nonnegative flags $U'\subseteq U$ in that reduction and each $t>0$, expand the reference lattice by one layer along $U'_t$ above height zero and along $U_t$ below. Use disjoint fractions of branches for the different heights, with a prescribed weight $\theta$ per unit of $t$. The absolute change in negative degree, meaning the signed amount relative to the reference, is
$$
 -\theta\big(\langle (jz)^+,U'\rangle+\langle(jz)^-,U\rangle\big)
$$
with $z^-$ retaining its negative sign. Compared with $U$ on both halves the increase is
$$
 \theta\int_{b,t>0} [jz_b\cap U_t:U'_t]\,db\,dt,
 \qquad [P:Q]=\operatorname{rk}P-\operatorname{rk}(P\cap Q).
$$
It is the length of the actual image in the quotient. [Proposition 1](print/the-measured-witt-quotient-in-the-arithmetic-determinant.pdf#page=5) gives the finite construction and the order of limits. A full nonzero loss imposed on every branch of a moving prime can have infinite price in this normalization.

## One comparison on the old charged pair

Use the original positive post-cut $\xi$ and whole right polygon $u$ at the inert prime $S$. Use the actual two-digit corner of [j25](witt-translations-and-a-measured-quotient-on-the-original-rows.md) on two entries of this same array, keeping both readings of each. Let $A$ be the source step at height zero at the stagewise centre $p$, $D=K_{-\kappa}$ the cut and $H$ the prescribed high span. The Taylor and Hasse calculation gives $A\cap D\subseteq H$. At the moving prime take $U_t=A\cap(j\xi)_0\cap(ju)_t$. Compare with $U'_t=U_t\cap D$. Use also the intermediate condition $U_t\cap(D+(A\cap H))$. It measures exactly the part of the change in the high quotient. In the control replace $A$ in $U_t$ by the source at zero while keeping both denominators. All three conditions then agree.

Set $\theta=\log S$. Normalize the changes by $(\log S)\|\xi\|\|u\|$. At $p$ the two changes before optimization have different orders.

* **Prescribed high quotient.** Between $2^{-100}\rho^{-4}$ and $2^{60}\rho^{-4}$. The proof uses three different compatible lists on both blocks simultaneously. The old positive profiles have disjoint spectral support from the two-digit test. Only the first list needs both profiles. No joint law of all intervening flags is assumed.
* **Entire cut.** Between $2^{-102}q^{-4}$ and $1$, with $q=\min(\rho,2^{115}+1)$. A second polynomial on the same levels annihilates a larger denominator. Thus for large $\rho$ the kernel left by the prescribed quotient contributes a leading term. The original directional value is at least $1/(8\rho^{21})$, also after intersecting the numerator with both half-norm cuts on the stated interval.

Every generic opposite of $\xi$ has unchanged moving charge across the comparison. This also applies to the explicitly paid opposite of [j26a](the-height-of-an-added-coefficient-row.md) with its stated protection and price. All old ordered charges remain in the objective. [Theorem 10](print/the-measured-witt-quotient-in-the-arithmetic-determinant.pdf#page=24) controls both changes after separate minimization at the actual growing height penalty, with normalized error $O(1/(S^4\sqrt{\log S}))$.

## What remains visible on four rows

In a fixed simultaneous model let $W_*$ be the common central variance and $[A:D]_\omega$ the rank conditional on the central data on the uniform side. [Theorem 12](print/the-measured-witt-quotient-in-the-arithmetic-determinant.pdf#page=27) gives the normalized change for the entire cut as
$$
 \frac1{2\pi}\lim_m\lim_p\mathbf E\!\left(W_*[A:D]_\omega\right)
       +O\!\left(m_0^{-1/2}+(S^4\sqrt{\log S})^{-1}\right),
$$
where $m_0$ counts Gaussian entries. This coefficient uses just four residue rows. The determinant itself keeps the entire original sample. The factor $W_*$ comes from integrating two conditional normal tails. The coefficient has a strictly positive limit as the margin parameter $\rho$ grows.

## A presentation by fixed lattices

At each $t$ one added zero row suffices for a pair. Expand along $(x,ix+y)$ for $x\in U_t$, $y\in U'_t$. Slope zero and any unit slope give the two readings on the original row. A single slope need not give a nonnegative difference on other flags. [Theorem 3 and Corollary 4](print/the-measured-witt-quotient-in-the-arithmetic-determinant.pdf#page=8) identify the nonzero-slope mean with a nonnegative quotient for every competing flag in the moving limit. Equation (4.5) treats any finite chain. [Proposition 11](print/the-measured-witt-quotient-in-the-arithmetic-determinant.pdf#page=26) bounds the possible gain from optimizing the extra positions.

The construction uses the simultaneous arithmetic degree, full-norm and spectral inputs, the chosen translations, the original reversible noise on the Witt comparison and the previously stated arithmetic height estimates. It neither derives that model from the sixteen labels nor identifies its metric with the inherited CP397 Gram. The centre $p$ varies at the stage. There is no global fixed numerator or independent application of Liouville here.
