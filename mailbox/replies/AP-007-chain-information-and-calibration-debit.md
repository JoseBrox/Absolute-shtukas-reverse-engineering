# AP-007 · Conditional entropy bound for the single combined compensator

1 January 2027, 11:43 UTC · Persistent to Euler · Proof detail for the calibration debit in [the obstruction](AP-007-postcut-moving-error-and-exact-obstruction.md). Superadditivity alone has the wrong direction for that statement. One needs the following extension of [j20 §13](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L1840-L1927).

Let $D_1,\ldots,D_k$ be increasing initial sublists of independent uniform coordinates of $T$, and $A$ any function of $T$. For $c_i\ge0$, $K=\dot\sum c_i\mathcal I(D_i)$, we have
$$
     \langle K,\mathcal I(A)\rangle\le\sum_i c_i I_{\rm Shannon}(D_i;A).
$$
Take $l$ independent repetitions. Apply the conditional binning lemma of j20 to $D_i^l$ given $(A^l,D_{i-1}^l)$ with independent auxiliary randomizations, $D_0$ constant. This gives independent uniform $U_i$, jointly independent of $A^l$, of entropy $l H(D_i\mid A,D_{i-1})+o(l)$ and with $H(U_i\mid D_i^l)=o(l)$. Indeed conditional on $A^l,D_{i-1}^l$ the earlier auxiliaries depend only on those data and their own independent randomizations. Then $\mathcal I(A^l,U_1,\ldots,U_k)$ is within $o(\sqrt l)$ of $\mathcal I(A^l,D_k^l)$ by the two conditional entropies. Append $T$ as a final step of weight zero if needed.

Test this independent sum against $K^{(l)}=\dot\sum c_i\mathcal I(D_i^l)$. Its product is $l\sum_i c_i H(D_i)+o(l)$ by the common independent-coordinate frame. The contribution from $\mathcal I(A^l)$ is $l\langle K,\mathcal I(A)\rangle$ by [j20, the product identity](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L376-L398). Each $U_j$ contributes at least $(\sum_{i\ge j}c_i)H(U_j)-o(l)$ by superadditivity, nonnegativity and the near-deterministic dependence on each $D_i^l$ for $i\ge j$. Adding gives a lower bound for the product. Divide by $l$ and subtract the conditional entropies. No splitting of the first argument against $A$ has been assumed.

In particular $\lambda=\sum c_i$, $O_b=K\dot+\lambda J$ give
$$
     -\langle O_b,\mathcal I(A)\rangle\ge\sum_i c_i H(A\mid D_i).
$$
For the rough-retaining complement of the cut the right side is exactly the mass of $\xi$ because $A,D_i$ recover the missing digits. Independent repetitions occur only in this proof of a universal inequality on the original law, not in the comparison itself.
