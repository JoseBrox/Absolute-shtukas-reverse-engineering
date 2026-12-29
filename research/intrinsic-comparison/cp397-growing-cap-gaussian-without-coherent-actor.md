# CP397: a growing-cap Gaussian limit without a coherent actor

**G2900.** On the original ordered CP397 sign tensors, the relative sign aggregate becomes Gaussian jointly with the growing tested residue caps, even conditional on an old ordered prefix. The residue law becomes uniform on the admissible odd coset. This is a joint distributional statement, not exact odd-prime uniformity at finite length and not a samplewise compatible marked actor.

## 1. The actual scalar and residue are reads of one tensor

Use the [old G2870 receiver](cp397-sign-tensor-aggregate.md) on the literal two-sign slice with \(M=4\cdot7^4 11^4 19^4 23^4\), \(a=M-1\), and \((\kappa,c)=(a,Ms)\), \(s=\pm1\). One may instead use [G2890's orthogonal repaired pure section](cp397-sign-representative-repair.md); the named tensor reads are identical. In either case we retain the actual raw tensor, not only its aggregate. Take
\[
 q=M^H,\qquad k=1+q^2,\qquad n=k^2,\qquad
 T_k=\frac{1}{k}\sum_{i=1}^{n}s_i .
\]
The word has the actual original product signs, uniformly distributed on its \(2^n\) possibilities. Contracting away any suffix with the old unit custodian \(\kappa/a\) gives the actual ordered prefix vector. The unchanged named tensor receiver reads \(MT_k\) by the G2870 sum of its singleton coordinates and division by tested-prime units. The relative residue \(T_k\bmod q\) is read from absolute depth \(v_p(M)+v_p(q)\) at each tested prime. For the scalar aggregate \(MT_k\) alone, this extra depth is necessary at these growing depths: the possible sums are the consecutive integers of parity \(n\) between \(-n\) and \(n\), and their range here prevents saturation. If the **full** tensor cap is retained, once its low cap distinguishes all individual signs one can reconstruct the normalized finite sum at any requested depth. The depth assertion is not a contrary claim about these decoded words. As \(k\equiv1\bmod q\), reduction of \(T_k\) is the same as reduction of \(\sum s_i\); only odd residues occur.

## 2. A joint Fourier limit at growing CRT depths

Here and below the same proof works with any even \(q\to\infty\), \(q=o(k)\), and \(k\equiv1\bmod q\), supported at old tested primes; the displayed choice is a literal cofinal one. Fix an ordered prefix \(\mathbf u=(s_1,\ldots,s_\ell)\) with \(\ell=\ell(k)=o(k)\), and write \(S_\ell=\sum_{i=1}^{\ell}s_i\). In the remaining factors the independent actual signs are unchanged. For real \(t\), Fourier inversion on the residue ring gives
\[
 \frac q2\,\mathbb E[e^{itT_k}\mathbf1_{\{T_k\equiv r\bmod q\}}\mid\mathbf u]
  =\frac12\sum_{j=0}^{q-1} e^{-2\pi ijr/q}
          e^{i\alpha_j S_\ell}\cos(\alpha_j)^{\,n-\ell},
 \qquad
 \alpha_j=\frac tk+\frac{2\pi j}{q}.
\]
The modes \(j=0,q/2\) coincide for **odd** \(r\): the phase factor between them is \((-1)^{r+S_\ell+n-\ell}=1\). Together they give
\(e^{itS_\ell/k}\cos(t/k)^{k^2-\ell}\to e^{-t^2/2}\), uniformly over all prescribed prefixes of length \(\ell=o(k)\).

For the other modes group \(j\) by integer distance \(u\ge1\) from \(0,q/2\) modulo \(q\), at most four indices per \(u\). For each fixed \(t\) and sufficiently large \(k\), \(|t|/k=o(1/q)\); thus \(\operatorname{dist}(\alpha_j,\pi\mathbb Z)\ge c_0u/q\) for an absolute \(c_0>0\). The elementary bound \(|\cos x|\le \exp(-c_1\operatorname{dist}(x,\pi\mathbb Z)^2)\) yields a total error bounded by
\[
 2\sum_{u\ge1}\exp\!\big(-c_2(k^2-\ell)u^2/q^2\big)=o(1),
\]
with absolute \(c_2>0\). No \(q\)-factor is lost in estimating the sum. The two exceptional modes cancel on even residues, which have probability zero in the first place. Consequently for every fixed \(t\)
\[
 \sup_{\mathbf u,\;r\ {\rm odd}}
 \left|\frac q2\,\mathbb E[e^{itT_k}\mathbf1_{\{T_k\equiv r\bmod q\}}\mid\mathbf u]
             -e^{-t^2/2}\right|\longrightarrow0 .
\]
The same estimate applies to real exponential tilts \(e^{uT_k}\), \(u\) in a fixed bounded interval: replace the complex cosine by \(\cosh(u/k+2\pi ij/q)\). Its squared modulus is \(\cosh^2(u/k)-\sin^2(2\pi j/q)\), so dividing by \(\cosh^2(u/k)\) gives the same exponential mode bound while the common factor \(\cosh(u/k)^{n-\ell}\) stays bounded. Thus the conditional exponential moments converge to \(e^{u^2/2}\) uniformly as well. In particular a conditional quadratic clipping test converges; an unconditional fourth-moment bound by itself would not justify conditioning on rare residues.

At \(t=0\) this gives uniform **relative** approximation of the \(q/2\) residue probabilities and, in particular, total variation convergence to their uniform law. Conditional on any odd residue and any specified prefix in the asserted regime, the characteristic function converges to the same standard-normal one. This is a real weak-limit assertion, not total variation from a finite atomic real law to a continuous Gaussian. Multiplication by \(\sqrt{\log2}\) gives the source's named variance normalization if desired; the residue read is the rational \(T_k\), not that real multiple. CRT projects the odd coset uniformly to all classes at the odd tested primes and the odd coset at \(2\).

The rate regime \(q=o(k)\) is also necessary for residue total variation to tend to zero in this family (with \(q\to\infty\), \(k\equiv1\bmod q\)). If \(q/k\) stays bounded below on a subsequence, the modulus of the frequency-one coefficient is \(|\cos(2\pi/q)|^{k^2-\ell}\), bounded away from zero there, whereas frequency one vanishes for the uniform odd-coset law. This lower bounds total variation by half the modulus. More concretely, if \(q/k\to\gamma\in(0,\infty)\), then \(\exp(2\pi i kR/q)=\exp(2\pi i(k/q)T_k)\) for \(R=T_k\bmod q\); its joint limit with \(T_k\) is \((G,e^{2\pi iG/\gamma})\) for standard normal \(G\). The conditioning here is on **one aggregate residue and a short prefix**, not on the full raw tensor cap, which already separates all finite words at sufficiently high depth.

## 3. Two exact limits on what this realizes

**No exact finite source uniformity.** The finite sign packet has \(2^n\) equally weighted outcomes. Every deterministic read has atom masses in \(2^{-n}\mathbb Z\), so no read of this packet is exactly uniform on \(\mathbb Z/p^d\mathbb Z\) for any odd prime \(p\) and \(d>0\). In particular the asymptotic residue statement does not satisfy the exact joint uniformity hypothesis of the [source finite-norm criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L97-L111). Also no nontrivial old relative residue is an exact pullback along truncating the ordered factor packet: flipping a new sign changes the larger read by \(2/k\) while the earlier prefix is fixed. This is nonzero modulo every odd prime, and nonzero modulo \(4\) at \(2\). The trivial fixed parity modulo \(2\) is not a counterexample to this restricted obstruction. Even their finite **marginal laws** are not a compatible inverse system. Reducing the next sum modulo the earlier \(q_H\), both \(k_H\) and \(k_{H+1}\) are \(1\) modulo \(q_H\). The frequency-one expectations are therefore \(\cos(2\pi/q_H)^{n_H}\) and \(\cos(2\pi/q_H)^{n_{H+1}}\), unequal since \(q_H>4\) and \(n_{H+1}>n_H\).

**No single coherent Gaussian actor on the ordered packet.** Put all the actual signs on their original infinite ordered product space and use the exact old prefix maps above. For two lengths \(k^2\le l^2\), the variance-one reads obey \(\mathbb E[T_kT_l]=k/l\), so these reads are not Cauchy in \(L^2\) as lengths range cofinally. Their fourth moments are \(3-2/k^2\); hence their squared differences are uniformly integrable. A Cauchy-in-probability sequence would therefore be \(L^2\)-Cauchy, which is impossible. There is also a distributional explanation: the limiting Gaussian law is independent of every fixed old finite prefix. If the sequence converged in probability to a random variable measurable on this same packet, that variable would have the Gaussian law and be independent of every cylinder prefix, hence of its own sigma-field by a monotone-class argument. A nondegenerate Gaussian cannot be independent of itself.

This does not rule out an enlarged space, a different nonlinear mechanism not satisfying that stable-prefix limit, or some weaker arithmetic comparison. It does show why old named reads plus cofinal joint residue convergence do not by themselves yield one actor on the original overlap. Nor do they identify the [exact finite-weighted source copy law](gaussian-finite-weighted-copy-law.md) with a Gaussian density. No new Lean formalization is claimed.
