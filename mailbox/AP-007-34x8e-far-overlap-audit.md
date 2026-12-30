# AP-007.34x8e: a factor-two overlap improvement and the pinned source bound

This is a two-lane check and extension of [Persistent's signed far-fraction handoff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a4470d7c7afcfd41c75077ff2554e0b750e4fa3e/mailbox/replies/AP-007-34x8e-far.md). Its conclusions below are deliberately distinct: a sharper finite overlap bound for the actual same-lattice remainder, and an independent linear-error derivation using the old source inequality before its last coarsening. This does not certify the still-unposted new global determinant derivation.

## Positive overlap term: constant 2 instead of 4

Keep the notation and hypotheses of the handoff. In particular let \(s\ge1\) count the finite marks, \(Q>0\), use primitive \(t/Q\), and assume the original coprimality of \(a\) with each \(t+jQ\) for the *uniform* estimate. Put \(m=\operatorname{mean}y=\sum_i\operatorname{mean}z_i\), and \(\rho=\sum_i R_i\), with the sum including infinity. Define \(M_j=R_j-\operatorname{mean}z_j\), \(e_j=\operatorname{ord}_v(t+jQ)\). For fixed \(\rho=0\) the terms vanish.

Under the handoff's definitions at a place away from \(aQ\), \(A\) and \(B_\infty\) are the unit lattice. The simultaneous evaluation lattice \(B^*\) is contained in every individual Rees evaluation-bound lattice. Monotonicity of the positive-\(y+\rho\) pairing gives that the bracket is at least \(\max D_j\). Hence for upper bounding a positive remainder one can discard any single \(D_j\), in particular the one with maximal \(e_j\). If its index is \(i\), then for every retained \(j\),
\[
 e_j\le\operatorname{ord}_v((j-i)Q)=\operatorname{ord}_v(j-i).
\]
At primes over \(aQ\), coprimality ensures no finite \(e_j>0\), so the remaining signed terms are nonpositive. This is not a claim for arbitrary overlapping \(\,c_v\): the exact formula can keep them, but the uniform discard needs the stated support exclusion.

Let \(L_j\) be the least common multiple of the nonzero distances \(|j-i|\) over possible winning labels (take all finite labels, or choose the winner only among active labels); for an empty list set \(L_j=1\). The arithmetic normalization gives \(\sum_v(\log N(v)/[K:\mathbf Q])\operatorname{ord}_v L_j=\log L_j\). By [the Busemann pairing bound](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/Filtration/BusemannPairing.lean#L55-L76) the total upper cost is at most \(\|y+\rho\|\sum_j\|R_j-z_j\|\log L_j\). The real distributions of \(y+\rho\) and \(R_j-z_j\) are supported in \([0,2\rho]\) and \([0,2R_j]\), respectively. Thus their second moments are at most \(2\rho(\rho+m)\) and \(2R_jM_j\). Set \(L=\operatorname{lcm}(1,\ldots,s-1)\), including \(L=1\) for \(s=1\). Cauchy–Schwarz and \(\sum_{\rm finite} R_j\le\rho,\ \sum_{\rm finite}M_j\le\rho-m\) give
\[
  \text{positive overlap sum}
 \ \le\ 2\rho\sqrt{\rho^2-m^2}\log L\ \le\ 2\rho^2\log L .
\]
This sign convention is an upper bound on the signed sum, and also bounds the sum of the placewise positive parts. All estimates before the final common \(L\) may keep the slot-specific \(\log L_j\). The stronger skew-sensitive bound also holds in the actual source
\[
 \sum_j \min\{2\rho M_j,\ 2R_j(\rho+m)\}\log L_j
 \ \le\ 2\rho(\rho-|m|)\log L .
\]
Indeed [monotone subtraction and exact constant translations](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/Filtration/LatticePairing.lean#L7-L44) give two separate entry bounds: for \(x=e_j(z_j-R_j)\) and \(Y=y+\rho\), use \(0\le Y\le 2\rho\) to compare \(B(Y,0)-B(Y,x)\) to its value at constant \(2\rho\), which is \(2\rho e_j M_j\). With \(Y\ge0\), monotone subtraction also makes \(B(Y,x)\) increasing in \(x\), so use \(-2R_je_j\le x\) to obtain the alternative \(2R_j e_j(\rho+m)\). Place weights are kept outside the normalized local pairing. The same two bounds have an independent integral proof by the actual restricted-quotient injection, but the stated source argument needs no ordinary rank approximation.

## Same linear rate from the source before coarsening

In the [pinned PencilLaw capacity step](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Adelic/Pencil/PencilLaw.lean#L78-L126), with \\(h=s\) and \(N=(2s)^{2\rho}\), the actual error before coarsening is \(4\rho(5+\log(1+2\rho N))\). For integer \(\rho\ge1\), \(1+2\rho\le3^\rho\), so this is at most
\[
  \rho^2[4(5+\log3)+8\log(2s)] .
\]
Use the [original source reduction](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/WittVanishing/DigitHeight/LargeDenominatorHeight.lean#L99-L170): it uses the same Taylor memberships and permits any selection, then takes one of maximal valuation. Keep (h=s) (the maximum finite mark has size (s)), replace only the downstream factorial estimate by the retained-distance bound, and directly bound the omitted charges. This route does not use the joint marked index or the least common evaluation lattice.

For the exact common translation use [LocalTerms](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Adelic/Pencil/LocalTerms.lean#L69-L105). Write \(X_i=R_i m+\rho(R_i-\operatorname{mean}z_i)\), including infinity. Conservation gives \(\sum_iX_i=\rho^2\), so the \(\log Q\) shifts leave exactly the old term \(-\log Q\|y\|^2\), and the \(a\)-translation cancels at infinity. The finite residual is \(-\sum_j\Delta_j X_j\), with \(\Delta_j\) the mean archimedean log of \(|j+\sigma(t)/Q|\). The source house assumption bounds \(|\Delta_j|\) by \(\max(\log2,\log(s+1/2))\). Also \(\sum_i|X_i|\le(5/4)\rho^2\): discard zero \(R_i\), set \(u_i=\operatorname{mean}z_i/R_i\), \(U=m/\rho\), and use weights \(R_i/\rho\). If \(U\ge0\), \(\mathbf E|1+U-u_i|=1\). If \(U\le0\), bound the convex absolute value by its secant between \(-1\) and \(1\), giving \(1-U-U^2\le5/4\).

Consequently, under the unchanged source hypotheses the original-form comparison has an explicit error bounded by
\[
 \rho^2\left[4(5+\log3)+8\log(2s)+2\log L+
 \tfrac54\max\{\log2,\log(s+1/2)\}\right].
\]
One can slightly tighten the combined overlap and shift error. Only \(j=1\) can have negative \(\Delta_j\). When \(m\ge0\), all the \(X_i\) are nonnegative, so the upper shift error is at most \(\rho^2\log 2\). When \(m=-a_0\le0\), each negative part satisfies \((a_0R_i-\rho M_i)_+\le a_0(R_i-M_i/2)\). Hence \(\sum_i X_i^-\le a_0(\rho-a_0)/2\) and \(X_1^+\le \rho^2+\sum_i X_i^-\). The upper shift error is at most \(\rho^2\log2+a_0(\rho-a_0)\log(2s+1)/2\). Combining with \(2\rho(\rho-|m|)\log L\) absorbs the last term when \(s\ge3\), since \(2s+1\le L^4\). Thus the displayed error can replace its last term by \(\log2\) for \(s\ge3\), or by \(\log2+\log(2s+1)/8\) for \(s=1,2\).

The usual dyadic binomial estimate gives \(\log L=O(s)\): every prime power in \((\lceil n/2\rceil,n]\) contributes to \(\binom n{\lfloor n/2\rfloor}\), and iterating bounds the sum of the dyadic contributions by \(O(n)\). This independently establishes the source's linear rate with no Lean formalization claimed. It does **not** show that the richer marked quantity can be discarded in the new same-witness derivation, or that its signed structure has passed global audit.

## Separate check on the least common evaluation lattice

The monic-remainder proof of the [optimal evaluation note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a4470d7c7afcfd41c75077ff2554e0b750e4fa3e/mailbox/replies/AP-007-34x8e-optimal.md) gives realization in **literal polynomial degree** 2ρ, and earlier if all effective jet orders are lower. In the source convention this is sections(2ρ+1), not sections(2ρ), whose maximal degree is 2ρ−1. The distinction is necessary: if each active mark has the constant flag −R_i, all 2R_i jets vanish there, so no nonzero polynomial section exists below total degree 2ρ. Their full product first appears at degree 2ρ and evaluates nontrivially at the allowed centre. Use this least common lattice as an envelope, not in place of the actual image at each lower degree. The all-jet centre formulation is an alternative accounting to the common evaluation bound; do not add centre charges while counting the same image loss.
