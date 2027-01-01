# The local lattice pairing and a prime sum inequality

**AP-007.34x8j23, 1 January 2027.** [Paper, 30 pages](print/the-local-lattice-pairing-and-a-prime-sum-inequality.pdf) · [TeX](print/the-local-lattice-pairing-and-a-prime-sum-inequality.tex) · [Finite checks](../../computations/support/local_lattice_pairing.py). Author's deductions from the inputs specified in the paper. [Independent edition audit](../../mailbox/AP-007-34x8j23-exact-edition-audit.md). The new proofs are not formalized.

For an integer uniform modulo $p^2$, read its units digit on each of the intervals $(1,p]$, $(p,p^2]$ and $(p^2,p^3]$. A single change of lattice at $p$ gives all three pair contributions. It suffices to give the first two digits at $p^3\mu$ the weights $(p+1)\mu,\mu$, where $1<\mu\le p$. After deducting the cost of the change, the sum is at least $(p+2)(p-1)$. Two residue digits suffice although three readings enter.

## How much of a residue intersection survives?

A [marked arithmetic filtration](arithmetic-degree-and-the-witt-action-on-marked-filtrations.md) changes the reference lattice by specified powers of a uniformizer. One can restrict that new lattice to the successive subspaces of another filtration. The resulting signed sum of changes of length is the local pairing. Two lines spanned by $(1,0)$ and $(1,\pi^k)$ illustrate why mere reduction can lose information. They coincide modulo $\pi$ for every $k\ge 1$. A change of lattice by $h$ steps on the second line gives only $\min(k,h)$ steps on the first.

Consider readings of the same tuple uniform modulo $p^n$, with distinct residue maps as in [the reduction theorem](reduction-of-digit-filtrations-at-a-fixed-prime.md). Follow a sheet and scale under $(j,\mu)\mapsto(\varphi j,\mu/p)$, with $\varphi$ the Frobenius permutation. On this orbit let $N(s,u)$ count the entries in the first reading of weight at least $s$ and scale at least $u$. Allow at most $n$ positive entries. Put the second reading at one high scale with decreasing weights $b_1,\ldots,b_n$ and successive differences $\gamma_l=b_l-b_{l+1}$, using $b_{n+1}=0$.

[Theorem 1](print/the-local-lattice-pairing-and-a-prime-sum-inequality.pdf#page=4) bounds the pairing from below by the integral over the orbits of

$$
 \sum_{l=1}^n \int_0^{\gamma_l}\int_0^\infty \min(l,N(s,u))\,ds\,du .
$$

This reaches the residue upper bound if every difference is at most the smallest occupied scale of the first reading on its orbit. The proof moves one weight at a time through nested sets of positions. [Proposition 7](print/the-local-lattice-pairing-and-a-prime-sum-inequality.pdf#page=12) computes how the resulting bound loses pairs at finite precision. For $D$ positions counted above a given scale the loss in this lower-bound certificate is $\binom{(D-n)_+}{2}$; this does not assert optimality for the actual pairing.

## One arithmetic comparison

[Sections 9–12](print/the-local-lattice-pairing-and-a-prime-sum-inequality.pdf#page=15) evaluate these changes of lattice on the same integral equations used in the real determinant. The tuple is $V=U+M W$. Centered sums of independent uniforms give $U$ its prescribed residues, while $W$ provides information at a split prime. For this global tuple, separate uniformity at each selected modulus suffices; the local shear still requires its stated conditional uniformity. The least possible diameter of a coordinate of $U$ is the sum of the moduli minus the number of moduli.

For $N$ intervals of ratio $q$ up to $T$, let $H$ be the maximum number covering one point of one sheet. Under the separation and size hypotheses of [Theorem 13](print/the-local-lattice-pairing-and-a-prime-sum-inequality.pdf#page=19), precision $Q^r\ge T^{\min(N,2H)}$ at the auxiliary prime $Q$ suffices for the prime sum above $Q$. At fixed logarithmic size $z$ the coefficient of the distance error is $8\sqrt{[K:\mathbf Q]}\,Tz^2$.

## What follows with the height theorem

The further input is the [upper bound for heights of one family of intervals](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Main.lean#L117-L139). [Theorem 15](print/the-local-lattice-pairing-and-a-prime-sum-inequality.pdf#page=23) then gives a prime sum bound for arbitrary positive measures on the sheets. Random selection of separated intervals preserves the expectation of the distant pairs. Small primes, including ramified ones, enter through a separate estimate.

[Theorem 17](print/the-local-lattice-pairing-and-a-prime-sum-inequality.pdf#page=26) gives the analytic deduction of Artin holomorphy and the Riemann hypothesis for Artin functions, hence also the extended Riemann hypothesis for Dedekind zeta functions, subject to the stated arithmetic and classical analytic inputs. The proof tests one representation and one frequency by positive measures. Mixing exponential densities over many decay rates makes the error tend to zero. The surviving term is a positive multiple of the negative order of the function at the point being tested. The argument allows the extra logarithmic factor in (13.5).

The arithmetic model, curve estimates, small residue lemma and height theorem remain inputs. A [finite harmonic witness test](../../mailbox/AP-007-finite-harmonic-height-witness-and-carry-gate.md) recovers the coefficient-one cost for a stated four-mark block and isolates a carry obstruction; it does not replace the upper height theorem. The [mixed shear result](../../mailbox/AP-007-different-maps-mixed-shear-contact.md) treats a scoped different-map pairing, not arbitrary marked maps. The prime sum estimate does not identify the local filtrations at primes where the residue maps coincide.
