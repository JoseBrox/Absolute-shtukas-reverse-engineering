# Reduction of digit filtrations at a fixed prime

**AP-007.34x8j22, 1 January 2027.** [Paper, 25 pages](print/reduction-of-digit-filtrations-at-a-fixed-prime.pdf) · [TeX](print/reduction-of-digit-filtrations-at-a-fixed-prime.tex) · [Finite checks](../../computations/support/fixed_prime_reduction.py). [Independent edition audit](../../mailbox/AP-007-34x8j22-exact-edition-audit.md). The references into Lean specify the inputs. The new arguments are not formalized.

For $V$ uniform modulo $4$, give its units digit weight $2$ on $(1,2]$ and weight $5$ on $(2,4]$. The filtration is constructed using auxiliary primes going to infinity. Its reduction at the one fixed prime $2$ has weight $5$ on the information of $V\bmod 2$ and weight $2$ on the rest of the information of $V\bmod 4$. Exchanging the two weights changes the horizontal filtration by squared distance $18\log 2$ and leaves its reduction unchanged.

## The formula

Let $R$ be a commutative ring free of rank $r$ over $\mathbf Z$. Use $r$ homomorphisms to the integers of a number field, distinct after reduction at the chosen place $v\mid p$. Write $\varphi$ for the permutation of the homomorphisms induced by Frobenius on their residues. Take a finite-pattern variable $V$ on the source sample, jointly uniform in its original coordinates modulo $p^nR$. Within each residue fibre the integer lift is arbitrary.

The weights depend on the homomorphism, the digit and a real parameter $\mu>0$. They are bounded, nonnegative, measurable and decreasing in the digit, with compact support and finitely many digits. On each orbit of

$$
  (j,\mu)\longmapsto(\varphi j,\mu/p)
$$

collect the positive entries at every digit. Suppose there are at most $n$ almost everywhere. [Theorem 1](print/reduction-of-digit-filtrations-at-a-fixed-prime.pdf#page=4) proves full norm and identifies the reduction on the original residue variable. Sort the entries on each orbit and read them on the successive subgroups of one Witt character module. The column of that module is specified by the actual homomorphism, with the Frobenius power determined by the arithmetic scale. This is equality in the fixed-place residue filtration on the original variable. It computes intersections with other equation systems when the two lists each give a joint surjection modulo $p^n$ on the same original sample. No common covering by $n$ intervals of ratio $p$ is required.

## Why the reduction is forced

1. A linear polynomial gives a curve attaining a parabolic degree bound. [Lemma 4](print/reduction-of-digit-filtrations-at-a-fixed-prime.pdf#page=11) identifies an extra fibre of that same curve for each pair of homomorphisms to be distinguished.
2. [Sections 6 and 7](print/reduction-of-digit-filtrations-at-a-fixed-prime.pdf#page=12) project onto the families on the residues stable under the ring. At depth one the extra fibre contains the graphs of two different scalars. Their difference is a unit. This forces the full direction on the other sheets at every depth.
3. [Sections 8–11](print/reduction-of-digit-filtrations-at-a-fixed-prime.pdf#page=17) compare the distance to a known filtration before and after projection. Equality determines the weights. Tests by the largest $d$ entries of an orbit give the full flag. Orthogonality after reduction then proves the joint norm statement.

## Applications and boundary

[Section 12](print/reduction-of-digit-filtrations-at-a-fixed-prime.pdf#page=23) gives the exact change in an inner product, a criterion for the central weights of the source and an identity for interchanging variables. In particular the two reduced products in the [source interchange theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Swap.lean#L681-L706) are equal under its hypotheses. The proof uses the earlier tangent line bound in that file. [Corollary 16](print/reduction-of-digit-filtrations-at-a-fixed-prime.pdf#page=24) computes the product for two different systems of linear equations by ordinary module lengths.

This determines the residue upper bound on the local term of the [arithmetic degree](arithmetic-degree-and-the-witt-action-on-marked-filtrations.md). A positive gain in the residue product alone does not determine the gain on the full lattice. The theorem permits ramification of the surrounding field but assumes the homomorphisms remain distinct at the chosen place.
