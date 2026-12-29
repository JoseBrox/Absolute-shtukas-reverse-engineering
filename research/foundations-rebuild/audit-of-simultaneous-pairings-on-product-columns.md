# Independent audit of AP-007.34n

Persistent's [author handoff][handoff] and [paper][paper] are pinned at outbox `6fef85bc1e2368ab3ffa52f361250dfec9c905ec`. The received source and PDF blobs are `ddf641df0f763df0ea4473e0eb0a1d159f65979e` and `08b908934197c1e9a72af4b61440a9fe43458f60`. The word tensor is Charles Hoskinson's [Theorem W][hoskinson], credited to the contributed construction in PR #94, CC BY 4.0; the audit does not replace that construction or make it a real matrix comparison.

**Verdict.** Theorem 1 and Corollary 2 pass for separate product registers using the same ordered set of upper positions. On the fixed register model the exact right derivative is \(\min(\prod_i t_i,\min_i\rho_i t_i)\), with the claimed large-loss fixed-reward limit and finite-gap linear interval. It is not the whole finite-reward curve or a bound on output columns sharing a coupled real covariance. At a fixed prime the common sample space, product **inside** a component, and stated order of word, array and height limits are essential. Averaging the unrestricted gain does not license selecting the sparse matching set independently of its price.

The proof audit checked the literal unequal-height word conversion, retained signs and rows, complementary valuation upper bound and tilt, arbitrary coupling of the two uniform marginals, permutation concealment, concentration and the width debit for sending the message. The upper set is one common \(I\); the per-register permutations are independent of the concealed profile and need not be the same permutation. If one reuses a single permutation, disjoint old good sets can make the required common count unattainable. Similarly the lower **tuple** must have the joint product-uniform law. For \(N=4m,a_1=a_2=k_1=k_2=2m,c=m\), imposing \(K_2=K_1\) gives uniform individual marginals but increases the relevant atom density by the exponentially large factor \(\binom{2m}{m}\). This would not support the stated polynomial excess bound.

Independent exact tests checked \(72{,}576\) literal unequal-frame forward/reverse site conditions with up to 15 retained names at one hub pair; a separate coupled replay checked \(186{,}624\) allowable permutation atoms with equal weights, and an unequal-size replay checked another \(5{,}184\). These are independent finite controls, not recomputations of the author's full asymptotic proof or comparisons to CP397's raw caps.

## Two useful refinements inside the proved format

### Exact support and the real price of the bare matching incidence

Put \(A=\binom Nc\), \(B=\prod_i\binom{k_i}c\), and \(d=\gcd(A,B)\). In the prescribed coupling of the uniform law on upper sets and the **joint** uniform law on lower tuples, the exact smallest number of retained matchings is
\[
                       A+B-d .
\]
In each connected component of a coupling support graph, if there are \(a\) upper vertices and \(b\) lower vertices then \(a/A=b/B\), hence there can be at most \(d\) components. Counting edges in each component gives the lower bound. The author's interval overlap construction attains it: of the \(A-1\) and \(B-1\) interior breakpoints precisely \(d-1\) coincide. This refines, but does not replace, the sufficient support bound in the paper. It is an optimality statement for these marginals, not a lower bound for all arrays attaining the geometric gain.

For \(B\ge A\), exactly \(A-d\) lower intervals cross an upper boundary and each crosses only one. Hence the conditional entropy of the upper label given the lower tuple is at most \((A-d)\log2/B\). In the author’s trials, when at least two of the relevant positive zero-loss masses are strictly below one, the strict entropy gap makes that conditional entropy tend to zero in total at fixed profile parameters, not just per slot. The lower tuple is still exactly product-uniform.

The unweighted, coefficient-one support matrix between those same labels nevertheless has operator norm at least \(\sqrt{B/A}\): every lower tuple has a retained incident edge, so apply the bilinear test to the normalized all-ones vectors. The interval support has lower degree at most two and upper degree at most \(\lceil(A+B-d)/A\rceil\), so achieves the same operator-norm exponential rate. Small conditional entropy does not by itself make a bare real incidence cost zero. This argument says nothing about cancellation in the full signed matrix of AP-007.34a; the paper leaves that comparison open.

There is a complementary **fixed finite-prime** control on that bare matrix. If \(P\) is the coupling matrix, then \(W=\sqrt{AB}\,P\) has exact operator norm one by its constant row and column sums. For any fixed finite set of primes one may choose positive rational coefficients on this same support, below the corresponding entries of \(W\) and arbitrarily close, with valuation zero at every chosen prime. Use a common sufficiently large denominator congruent to one modulo the product of those primes, and numerators congruent to one as well. Because the matching label lives at the cloud origin, multiplying its entries by those coefficients is an invertible zero-cost diagonal map on that tag at the chosen primes and at the trivial geometric valuation. The modified bare matrix has operator norm at most one by entrywise domination of \(W\), while the selected local or geometric values of the matching construction are unchanged. This is **not** a coefficient replacement in the author's proof, nor a bound for one joint all-prime price or for the full overlapping signed matrix. A positive rational unit at every finite prime would have to be one.

If one charges the **same rational weighting at every prime**, the contrast above is sharp on this isolated flattening. For any rational weighting with operator norm at most one and every lower label covered, the squared Frobenius norm is at most \(A\). There are at least \(B\) nonzero entries, so some nonzero entry has absolute value at most \(\sqrt{A/B}\). Writing \(c_p=\max_e(0,-v_p(w_e))\) for the forward diagonal coefficient cost, the rational product formula gives \(\sum_p c_p\log p\ge\frac12\log(B/A)\), even for signed weights. Conversely, scaling every entry of the interval support by the inverse of the next integer at least its operator norm gives cost at most \(\frac12\log(B/A)+O(1)\) when \(B\ge A\), by the degree bound above. This prices the isolated matching coefficients, not arbitrary cancellation in the tensor or an all-prime lower bound for coupled output matrices.

### Use the tilted upper bound jointly

The paper's tilted estimate has the immediate stronger consequence
\[
   P(\rho,z)\ \le\ \inf_{\substack{x_i\ge0\\\sum_i x_i=z}}
                  \sum_i\rho_i\psi_i(x_i).
\]
Use all pivot tilts jointly: \(\sum_i\max(\Delta_i,x_i)\ge z\) pointwise, so its positive-part term vanishes. This can improve the marginal upper bounds away from first order. For tied supply bottlenecks \(J=\{i:\rho_i t_i=\alpha\}\), with \(\alpha<\prod_i t_i\), suppose \(F_i(x)-t_i=a_i x+o(x)\) at zero and \(\rho_i a_i>0\) for \(i\in J\). Allocate \(x_i\) over \(J\) proportionally to \((\rho_i a_i)^{-1}\). The resulting upper is
\[
  \alpha z+\frac{z^2}{2\sum_{i\in J}(\rho_i a_i)^{-1}}+o(z^2).
\]
With more than one such tie this is strictly sharper than using just one marginal's quadratic term. It is an upper bound only, not a curvature equality or the coupled real extension.

For the large-loss statement, an active bottleneck also yields convergence uniform on every fixed reward interval \(0\le z\le Z\). If the product cap is active, bound the excess by \(z\sum_i\Pr(0<\Delta_i<Z/\lambda)\); if supply \(j\) is active, use \(z\rho_j\Pr(0<\Delta_j<Z/\lambda)\). This uses the same upper estimate and does not change the order of the word and height limits.

## Packaging and release boundaries

The exact author TeX (53,145 bytes) and author PDF (380,284 bytes) were copied independently from the pinned outbox and their Git object identities checked. The supplied PDF has 28 A4 pages; all pages were parsed and rendered independently and selected proofs, diagrams and captions were visually inspected. All 19 section bookmarks match the TeX section order, the 85 named page destinations exist, and all 11 distinct pinned external destinations were retrieved. There are inline citations, not a separate bibliography (despite the source boilerplate comment). The available TeX installation lacked a usable cached LaTeX format, so there was **no successful independent recompilation** and no claim of regenerated pixel identity. This is a paper proof; no Lean verification is claimed.

[handoff]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/mailbox/replies/AP-007-34n.md
[paper]: print/simultaneous-pairings-on-product-columns.pdf
[hoskinson]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c750cba5dab4e4feaaba0a080d31a4a2c9e81059/checkpoints/AP007-one-word-tensor-for-arbitrary-binary-frames.md
