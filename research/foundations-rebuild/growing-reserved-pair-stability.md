# Growing reserved sets in the marked word powers

**Euler team.** This strengthens the rank and fixed-depth stability in [AP-007.21c, §3](a-reading-on-the-original-word-powers.md#3-fixed-physical-operations-and-changes-of-presentation). It is about counted words and supported maps, not a growing-diagram real or Smith-height bound. It does not change the original 469 rows or install a new mixed comparison.

Use the actual marked receiver \(A\) of 64 coordinates in the 469-letter alphabet, with its balanced bit \(\beta\). Its sign on a consecutive pair is \(2\,1_{\beta(w)=\beta(w')}-1\) if both letters belong to \(A\), zero otherwise. The score is the sum of the first \(n\) nonzero signs (all if fewer exist), scaled by \(\sqrt{\log 2/n}\). Take the length from AP-007.21c, so after the pointed first pair the mean number of eligible pairs is at least \(4n\). Let \(P\) be the diagonal projector for any score threshold. Word-space rank and finite length here use the original counted population, not the conditional probability of an arbitrarily prescribed rare reserved pattern.

## Sharp rank scale

For \(r\le n\), reserve any fixed \(r\) pairs. Let \(P_0\) be the same rule ignoring them. With respect to counted words,
\[
 \operatorname{frac}(P\ne P_0)
 \le \sqrt{\frac{r}{2(n-r+1)}}+e^{-2n/3}.
 \tag{1}
\]
For \(r=0\) the fraction is exactly zero. In particular every \(r=o(n)\) has vanishing rank error uniformly in the threshold.

On the full reserved tensor factors, let \(g\) be any integral linear map, tensored with identity on the unreserved factors. The comparison projector \(P_0\) commutes exactly with \(g\). Hence normalized rank of \([P,g]\) is at most twice (1). At depth \(h\) modulo \(p^h\), the same estimate bounds normalized length of its image after multiplication by \(2h\). For rectangular maps use the common unreserved projector and the sum of the two error ranks in their corresponding populations. The statement also works when the first physical letter is prescribed for counting: the other letter of that pair still gives a fair sign when eligible. When an arrow mixes the first physical coordinates, put the entire first pair into the reserved part. The bounds are for the original counted space; they do not let one condition on all reserved signs being \(+1\) and then renormalize that fiber.

To see (1), condition on all receiver locations, not on their bits. If the remaining words have \(n\) eligible pairs, deleting the reserved pairs changes at most \(k\le r\) of the \(n\) selected positions. The two unscaled scores are \(C+U\) and \(C+V\), where \(C\) is the common fair walk of length \(n-k\) and \(U,V\) are independent fair walks of length \(k\), on disjoint positions also disjoint from \(C\). In the difference event the common walk lies in a half-open interval of length \(|U-V|\). Since \(U,V\) have the same parity, that interval contains at most \(|U-V|/2\) possible lattice points of \(C\). The maximal atom of a fair walk of length \(j\) is at most \(1/\sqrt{j+1}\) (use the consecutive central binomial ratios, separately for even and odd \(j\)). Also \(\mathbb E|U-V|\le\sqrt{2k}\), giving the first term. After removal the eligible-pair count among the later pairs still has mean at least \(4n-r\ge3n\); its probability of falling below \(n\) is at most \(e^{-2n/3}\) by the binomial lower-tail inequality. This estimate includes the prescribed initial-letter case because that first pair can be omitted from this tail count.

The error \(P-P_0\) is diagonal with entries \(0,\pm1\), exactly supported on disagreements. Over a field each of \((P-P_0)g\) and \(g(P-P_0)\) has rank at most that support size. Modulo \(p^h\), each image has length at most \(h\) times the support size, by factoring through a free module on that support. Adding the two terms proves the commutator assertions. No norm or height estimate for \(g\) is implicit.

## A literal bit flip realizes the scale

In each of the earliest \(r\) reserved pair positions *after* the first pair, act on the second letter by the actual receiver permutation that flips \(\beta\) within that receiver, fixing the other letters. The resulting signed-coordinate test uses an integral basis permutation \(g_r\); it does not change receiver membership. Write \(\delta=(64/469)^2\), and use the central threshold \(0\) with ties included. A disagreement means precisely that the two walks \(C+U\) and \(C-U\) have different threshold decisions. Conditional on the locations, \(U\) sums the \(K\) flipped selected signs, and \(C\) sums the remaining \(n-K\). The corresponding normalized rank is exactly the disagreement probability. Each nonzero commutator column is a signed unit in a distinct output row, so the normalized finite length is exactly \(h\) times this probability at every prime.

Up to the exponentially small failure to obtain \(n\) total hits, \(K\) is the number of eligible pairs in the earliest \(r\) later positions, capped at \(n\) or \(n-1\) according as the first pair is ineligible or eligible. The uncapped number is \(\operatorname{Bin}(r,\delta)\).

* If \(r\to\infty\) and \(r=o(n)\), there is no cap for large \(n\). Given \(U\), the disagreement interval is \([-|U|,|U|)\) for \(C\); it contains exactly \(|U|\) points of the unrestricted parity lattice. On \(|U|\le M\sqrt K\), those central atoms are \(\sqrt{2/(\pi n)}(1+o(1))\), uniformly for fixed \(M\), since \(K\le r=o(n)\). The tail costs \(O(\sqrt{K/n}/M)\) by the second moment and the maximal-atom bound. Letting \(M\) grow after taking the limit, the fair-walk limit and uniform integrability give \(\mathbb E|U|/\sqrt K\to\sqrt{2/\pi}\). Finally \(\mathbb E\sqrt K\sim\sqrt{\delta r}\) by the binomial concentration. Thus the normalized rank is asymptotic to
\[
                     \frac2\pi\sqrt{\frac{\delta r}{n}} .
\]
* If \(r/n\to c>0\) within the available pair positions, \(K/n\to\lambda=\min(c\delta,1)\). Conditional independence of signs gives the joint normal limit for \(C/\sqrt n,U/\sqrt n\) with variances \(1-\lambda,\lambda\), including the degenerate endpoint. The two walks \(C\pm U\), normalized, therefore have standard normal marginals and correlation \(1-2\lambda\). Their limiting sign-disagreement probability is \(\arccos(1-2\lambda)/\pi\) (use the angular measure of the opposite-sign sectors in a rotationally invariant Gaussian plane, with the endpoint by continuity). Thus stability for arbitrary supported integral maps cannot be extended to a linear fraction of reserved pairs.

[The exact replay](check-growing-reserved-pair-stability.js) checks the finite bit-flip interval formula by exhaustive sign words and elementary binomial counting. These checks are independent of the limiting argument.

## What this does not prove

The smaller error here is an average over reserved words, not the fraction of unreserved suffix blocks on which **every** reserved word agrees. It cannot simply be multiplied by a bound for an entire varying block. Rank alone does not bound a log covolume or a Smith charge carried by the changed directions. For unbounded depth one must also retain the explicit \(h\) factor, or separately normalize length by depth. The fixed-diagram real estimates in AP-007.21c and the full mixed determinant problem are not extended by this result.
