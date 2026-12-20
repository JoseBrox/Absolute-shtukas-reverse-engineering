# Growing-depth arithmetic tests under finite alphabet coding

**Scope.** Quantitative refinement of the [published AP-006.3 coding and pair laws](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/021f35d/research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md#4-arbitrary-finite-uniform-alphabets). Fix the finite physical alphabets, their finite list of signed paths, and an upper bound on the number of named membership occurrences in the tests. Zero scores are represented literally. This is a quantitative comparison of the actual coded pp weights, not a further graph realization, independent degree, or uncapped price theorem.

## 1. Linear bound for jointly Gaussian cut mismatch

Let \(X,Y\) be centered jointly Gaussian, with standard deviations \(\sigma_X,\sigma_Y\ge\sigma_*>0\), correlation \(\rho\), and \(\varepsilon=\|X-Y\|_2\). Their two-flag rank distance at the same upper cut \(t\) is the probability that the two threshold indicators differ. Standardize to the two correlated unit Gaussians and put \(\alpha=t/\sigma_X,\beta=t/\sigma_Y\). At the common cutoff \(\alpha\), the disagreement is
\[
  2\int_{\rho}^{1}\phi_{2,r}(\alpha,\alpha)\,dr
     \le \frac{\arccos\rho}{\pi}
     \le \sqrt{\frac{1-\rho}{2}}
     \le \frac{\varepsilon}{2\sigma_*}.
\]
The first formula follows from differentiating the bivariate Gaussian quadrant in its correlation and taking the perfectly correlated endpoint. On the diagonal, \(\phi_{2,r}(\alpha,\alpha)\le(2\pi\sqrt{1-r^2})^{-1}\). The trigonometric inequality uses concavity of \(\sin u\) on \([0,\pi/2]\), and the last bound uses
\(\varepsilon^2=(\sigma_X-\sigma_Y)^2+2\sigma_X\sigma_Y(1-\rho)\).
Singular pair laws follow by continuity or their exact scalar description. Moving the threshold for the second standardized Gaussian from \(\alpha\) to \(\beta\) costs at most
\[
  \sup_z |z|\phi(z)\,|\log \sigma_X-\log \sigma_Y|
   \le \frac1{\sqrt{2\pi e}}\frac{\varepsilon}{\sigma_*}.
\]
Indeed the derivative of \(\Phi(t/\sigma)\) in \(\log\sigma\) is \(-(t/\sigma)\phi(t/\sigma)\). Therefore uniformly in the cut level
\[
 d_{\mathrm{rk}}(X_{\ge t},Y_{\ge t})
 \le \left(\frac12+\frac1{\sqrt{2\pi e}}\right)\frac{\varepsilon}{\sigma_*}
 \le\frac{3\varepsilon}{4\sigma_*}.
\]
Combining the angular and scale bounds before applying Cauchy–Schwarz improves the first constant to $\sqrt{1/4+1/(2\pi e)}$: use the two squared budgets $2\sigma_X\sigma_Y(1-\rho)$ and $(\sigma_X-\sigma_Y)^2$, whose sum is $\varepsilon^2$. The non-strict inequalities also cover identical flags. If two approximating threshold values differ, their additional contribution is at most \(|t-t'|/(\sqrt{2\pi}\sigma_*)\) by the one-variable density. At equal variances and \(t=0\) the disagreement equals \(\arccos(\rho)/\pi\ge\varepsilon/(\pi\sigma_X)\), so improvement to smaller order does not follow from Gaussian pair distance alone. This is a statement about the rate of that estimate, not about optimality of the underlying coding.

## 2. Simultaneous growing-depth test

The common-permutation proof of §4, comparing block sizes \(n,m\) at \(L=nm\), gives score distance
\[
 \varepsilon_{n,m}\le C\bigl(\eta_n+\eta_m\bigr),
 \qquad \eta_n=\sqrt{\log(n+1)/n}.
\]
Specifically, the mean letter error is \(O((n+1)^{-2}+(m+1)^{-2})\) and its conditional entropy cost per letter is \(O(H_{\rm bin}(e)+e\log D)\) for fixed finite \(D\). The raw input replacement and zero-weight padding contribute \(O(\log(n+1)/n+\log(m+1)/m)\) in normalized entropy. Equation (5), followed by the finite telescoping signed-chain construction, takes square roots. The original adjusted scaled variance converges to the physical entropy-weighted variance; for the fixed list of nonzero profiles \(\sigma_*>0\) is therefore uniform after finitely many stages. Their pair Gaussianity applies on the common recoded bit space. The preceding lemma, not Chebyshev followed by a boundary strip, gives cut error \(O(\eta_n+\eta_m)\) uniformly in threshold.

After common recoding in the finite comparison sort, primitive cut distance at a prime and depth \(h\) is bounded by \(h\) times generic rank distance by (2). The pp formula contraction gives the extra multiplicity of each named membership occurrence. This estimate is independent of the prime, integer coefficient sizes, and the particular threshold values. Fix stage \(n\), its selected finite list of primes, and its finite queried depths, and only then send \(m\to\infty\); one gets the bound
\[
 |w^{(n)}_{p,h}(\varphi)-w_{p,h}(\varphi)|
   \le C_\varphi h\,\eta_n
\]
against the actual limiting named test. It is not necessary to identify the two ambient sets of elements: the finite paired comparison precedes the limit. The literal ambient depth is the depth at which the formula is tested; if a lower-depth read uses a higher-level witness, count the higher depth unless there is a separate estimate for that read.

For a fixed finite prime slate the sufficient growth condition is \(h_{\max,n}=o(\sqrt{n/\log(n+1)})\). For any finite slate \(P_n\) at each stage, possibly growing with \(n\), the actual weighted error over a bounded list is at most
\[
 C\,\eta_n\sum_{p\in P_n} h_{p,n}\log p .
\]
Thus convergence follows when this expression tends to zero; weighted occurrence multiplicities can be inserted if these differ per test. If testing only depth-normalized weights \(w_{p,h}/h\), the corresponding condition replaces the weighted depth budget by \(\sum_{p\in P_n}\log p\). These are sufficient conditions furnished by this coding proof, not a necessary restriction on all possible finite realizations.

For a fixed ordered generated list, the same direct labeled comparison also bounds the capped successive-price sums \(Q_{P_n,h}=\sum_p\log p\sum_j q_{p,j,h_{p,n}}\). Indeed generic prefix images/sums are contractions up to the occurrence count on the common finite comparison, their primitive lifts satisfy (2), and the capped \(q\) is a difference of two actual local weights. If instead one evaluates a primitive lift exclusively by the pp prescription of [AP-006.2 formula (12)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a4c4d663dd26a5633f03a3209005fc23be03b7b6/research/intrinsic-comparison/geometry-from-prime-power-tests.md#6-a-uniform-approximation-to-the-primitive-lift), the inner formula costs precision \(2N_n\), and its separate uniform weighted truncation error is \(O(t_n/N_n)\) for fixed matrices. For a common \(t_n\), choose \(N_n\gg t_n\) with \(N_n\eta_n\sum_{p\in P_n}\log p\to0\), possible under the same small weighted-depth budget. Do not silently use the constants for a varying integer matrix list.

## 3. What the argument cannot give

The uncapped total price \(Q\) is the increasing supremum of finite-prime, finite-depth caps. Therefore the estimates imply lower semicontinuity,
\[
 Q(\text{limit})\le\liminf_n Q(\text{stage }n),
\]
when each stage and the target carry the actual generated price. They provide no reverse inequality without uniform all-prime/depth tails or another independent upper argument. The determinant allowance is a uniform boundedness statement, not a tail estimate. There is one clear sufficient exception: if the target attains the full fixed determinant allowance, the latter is upper semicontinuous in the finite rank variables (infimum of affine rational tests, including the entropy terms), so (10) supplies the opposite limsup bound and price convergence by squeeze. Away from saturation, the allowance merely bounds the possible upward gap by the target’s slack.

An ordinary primitive-lattice illustration, not an assertion of a full admissible AP-006.3 table: use fixed sum matrix on the lines \(e_1,e_2,e_1+e_2+p_j e_3\) and compare with \(e_1,e_2,e_3\), in ambient rank \(r_j=\lceil\log p_j\rceil\) with \(p_j\to\infty\). All pair sums are primitive; the triple sum has unique local index \(p_j\). After dividing by \(r_j\), every fixed-depth pp error is \(O(h/r_j)\) by the cut difference, while the normalized uncapped index tends to one and escapes every fixed finite prime set. Replacing \(p_j\) by growing powers of one prime illustrates depth escape separately. This explains the structure of the missing estimate without claiming a counterexample for the constructed marked system or to its determinant theorem.