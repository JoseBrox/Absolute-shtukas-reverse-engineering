# Subtracting information on arbitrary finite samples

**AP-007.34x8j39, 2 January 2027.** [Paper, 21 pages](print/subtracting-information-on-arbitrary-finite-samples.pdf) · [TeX](print/subtracting-information-on-arbitrary-finite-samples.tex) · [Finite checks](../../computations/support/information_subtraction_and_translations.py). [Independent audit and scope](../../mailbox/AP-007-34x8j39-independent-audit.md).

## Which part of a filtration can we subtract?

Observe a bit $V$ of probability $1/3$ by recording whether a uniform ternary letter is equal to two. The information filtration $I(V)$ has squared norm $H(V)=\log 3-\tfrac23\log 2$. The full letter has squared norm $\log 3$. There is no independent uniform letter completing the bit to that ternary letter, because the two fibres have different sizes.

[Theorem 1](print/subtracting-information-on-arbitrary-finite-samples.pdf#page=2) applies to any finite observation $V$ of a finite uniform sample. Let $h$ be a centered filtration depending only on $V$ in the simultaneous arithmetic model. Write $+$ for twice the geodesic midpoint. Fix $a\ge0$. There is a centered filtration $x$ on the same $V$ with $h=x+aI(V)$ exactly when
$$
          h+aI(U)=h+aI(U+f(V))
$$
for one injection $f$ of the values of $V$ into a finite abelian group and a fresh uniform letter $U$ on that group. The remainder is unique. We construct it by subtracting a uniform block and taking the element of least norm in the closed convex hull under permutations fixing $V$. A chain inequality for intermediate observations controls the loss caused by the unequal fibres.

Let $s$ be the distance to the set of possible sums $x+aI(V)$, and let $\eta$ be the distance between the two sides of the test. [Theorem 8](print/subtracting-information-on-arbitrary-finite-samples.pdf#page=11) gives
$$
             \sqrt2\,s\le\eta\le 2s .
$$
A fair bit at $h=0$ attains the first bound. The proof uses a table of fresh letters, projecting first to the flags fixed by the permutations of the table and then to the entry at the original index. Whenever $h$ sees additional data $D$, the same estimate holds for distance to the set of solutions on $D$. It need not give a subtraction on $D$. The squared distance adds exactly on independent products.

## Many requirements on the same sample

Let $V_1,\ldots,V_r$ be observations of the same $D$ and require the translation equalities on all of them at coefficients $a_1\ge\cdots\ge a_r>0$. Put $W_i=(V_1,\ldots,V_i)$, $W_0$ constant and $a_{r+1}=0$. [Theorem 12](print/subtracting-information-on-arbitrary-finite-samples.pdf#page=15) gives the unique least-norm solution and its exact squared norm,
$$
 h_*=\sum_i(a_i-a_{i+1})I(W_i),\qquad
 \|h_*\|^2=\sum_i a_i^2 H(W_i\mid W_{i-1}) .
$$
For $V_1=(Q,X)$ and $V_2=(Q,Y)$ with independent $Q,X,Y$, the shared letter costs $a_1^2 H(Q)$ once. Replacing it by independent copies would add $a_2^2 H(Q)$. The proof fills out each conditional distribution with a single fresh uniform letter, so it remains valid for any dependent family. The theorem includes an error estimate for approximate equalities.

[Theorem 15](print/subtracting-information-on-arbitrary-finite-samples.pdf#page=18) detects the same vanishing by translating independent integer boxes and testing digit zero alone on intervals shrinking towards zero. Sections 9 and 10 use [j37](flags-of-linear-forms-at-every-digit.md) and [j37a](lifting-digit-filtrations-on-arbitrary-finite-samples.md). The minimum here concerns the metric norm for the stated symmetries. It does not evaluate the arithmetic height of a given operand or identify an inherited physical metric. No new Lean certification.
