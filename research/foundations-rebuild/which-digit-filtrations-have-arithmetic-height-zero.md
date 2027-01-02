# Which digit filtrations have arithmetic height zero?

**AP-007.34x8j35, 2 January 2027.** [Paper, 25 pages](print/which-digit-filtrations-have-arithmetic-height-zero.pdf) · [TeX](print/which-digit-filtrations-have-arithmetic-height-zero.tex) · [Exact finite checks](../../computations/support/digit_height_and_conditional_entropy.py). Submitted for review.

## The criterion

Take any finite vector $V$ of algebraic integer valued observations of the sites in the simultaneous arithmetic model. The entries may be dependent. On each letter $i$, weight its digits $j=0,1,\ldots$ by nonnegative functions $a_{ij}(\mu)$ decreasing in $j$, bounded, with compact support away from zero and only finitely many digits. Assume the joint restriction to $V$ has full norm. Its horizontal lift is $X=\zeta_a(V)$.

At a threshold $s>0$ retain every position with weight greater than $s$. Let $T_s$ be the set of letters with a positive measure of retained positions. [Theorem 1](print/which-digit-filtrations-have-arithmetic-height-zero.pdf#page=2) gives

$$
 \Phi(X)=0
 \quad\Longleftrightarrow\quad
 \sum_{i,j}\int_{\{a_{ij}>s\}}\frac{d\mu}{\mu}
             =\operatorname{Ent}(V_{T_s})\quad\text{for almost every }s>0.
$$

The left side of the equality in the test counts all digits with multiplicity. On the right each letter is retained once and the entropy is joint. It is measured with natural logarithms. Under equality the flag is the sum of the information flags of the active subvectors weighted by the lengths of their threshold intervals. For a single letter this means one positive weight on a support of logarithmic measure exactly the entropy of the letter.

For example, $E+2F$ on independent fair bits gives a flag of positive height on digit zero on $(1,2]$. On the first two digits there, with weight one on both, the height is zero. In both tests the letter and sample are unchanged.

## Why this detects an arithmetic cost

* [Theorem 2](print/which-digit-filtrations-have-arithmetic-height-zero.pdf#page=3) bounds the finite-penalty height from below by testing a different measurable set on each letter. The coefficients are the successive conditional entropies. The proof uses a single ordinary height bound for the entire list of prime contributions. It keeps the order of the two arguments of the local degree.
* [Theorem 3](print/which-digit-filtrations-have-arithmetic-height-zero.pdf#page=4) assigns the original observations an explicit sequence of nested subvectors by maximizing the ratio of profile mass to conditional entropy. At sufficiently large explicit finite penalty, the height controls both the squared distance to the resulting flag and the difference of squared norms. The latter is computed just from the profile and the entropies.
* [The transfer through moving primes](print/which-digit-filtrations-have-arithmetic-height-zero.pdf#page=13) uses the [price on digit zero](the-arithmetic-height-of-a-first-digit-over-a-number-field.md) at a shrinking scale. An auxiliary uniform box supplies the full depth-two law for the move. Conditional addition then removes the box. [Linear forms on copies of the whole sample](print/which-digit-filtrations-have-arithmetic-height-zero.pdf#page=17) recover the information of all prefixes at once.

For the original CP397 cut the result gives a lower bound of order $2^{16n}S^2 n z$ at the comparison penalty, matching the order of the upper bound for **digit zero**. This does not price all higher digits at that order. The criterion requires full norm, and the proof uses the simultaneous model, its specified metric, the earlier arithmetic comparisons and the prime ideal theorem. No new Lean certification.
