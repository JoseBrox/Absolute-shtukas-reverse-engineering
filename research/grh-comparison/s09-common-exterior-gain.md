# CP-S09-J — One common gain bound controls all exterior powers

**Credit and scope.** This is the matrix consequence in [Support's PR #29, exact revision 049018bb, CP-S09 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/049018bb916873be5ccaf0b0480f6b9f4ed0afdc/checkpoints/CP-S09-skolem-and-local-growth-audit.md), inspired by the two-frame arithmetic-Jacobian argument of GPT-6.3 Astra, piloted and directed by [Francesco Baccetti](https://github.com/fcescob), [pinned release](https://github.com/fcescob/skolem/tree/31fa2fa0a4895f0bd7d2bbe0518a1d750a43c5fb), with the upstream [OpenAI arithmetic-Jacobian source](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/EffectiveVojta). The simultaneous exterior-power implication below is a project deduction. It assumes the common gain estimate rather than establishing it, and does not assert independent Lean verification, arithmetic positivity or a native marked comparison.

Let \(F\) be a number field with absolute values extending the ordinary ones on \(\mathbb Q\) and normalized local weights \(w_v\). Write \(\operatorname{av} a=\sum_v w_v a(v)\). Let \(C\) be the relative \(t\times t\) matrix of a second ordered \(t\)-tuple in the first frame, which is assumed to have nonzero determinant. The second tuple need only be a frame for the conclusions involving \(C^{-1}\). Starting from the first tuple, replace any subset of its columns by an equally sized subset from the second. Expansion along the retained identity columns shows that the ratios of the resulting determinants to the original determinant include, up to sign, every nonzero square minor of \(C\); the empty replacement has ratio \(1\). Use one common finite chart family containing all these replacements. Let \(P_a(v)\ge0\) be its actual chart penalties, with finite weighted mean of their pointwise maximum \(P_{\max}\).

Assume that this common family has the gain estimate
\[
 G(v)=\max_a\{\log|J_a/J_0|_v-P_a(v)\},
 \qquad \operatorname{av}G\le A .
\]
An estimate initially written with \(J_a\) instead of \(J_a/J_0\) has the same mean after normalization by the product formula. Set \(B_*=A+\operatorname{av}P_{\max}\). The reference chart is included, so
\[
 0\le M(v):=\max(0,\max_a\log|J_a/J_0|_v)\le G(v)+P_{\max}(v).
\]
Hence \(\operatorname{av}M\le B_*\), and each nonzero minor has logarithmic height at most \(B_*\).

If \(C\) is invertible, put the standard Euclidean or Hermitian operator norm on the displayed exterior coordinates at infinite places, and the lattice sup operator norm at finite places. For \(1\le j\le t\), write \(m_j=\binom tj\). All entries of \(\bigwedge^j C\) are \(j\)-minors; those of \(\bigwedge^j C^{-1}\) are complementary minors divided by \(\det C\), up to signs, using the \(0\)-minor \(1\) where appropriate. The infinite-place operator norms are at most \(m_j\) times the entry maxima; the finite-place norms equal the entry maxima. Thus
\[
 \sum_v w_v\left(\log^+\left\|\bigwedge^jC\right\|_v+
                  \log^+\left\|\bigwedge^jC^{-1}\right\|_v\right)
 \le 3B_*+2\log m_j .
\]
Indeed the forward charge is at most \(B_*+\log m_j\). The inverse charge is at most \(B_*+h((\det C)^{-1})+\log m_j\), and \(h((\det C)^{-1})=h(\det C)\le B_*\). For the top exterior power the exact charge is \(2h(\det C)\). The coefficient multiplying \(B_*\) does not grow with \(j\) or the number of charts, but the infinite-place dimension term is real and is not discarded.

If the two frames are not actual lattice bases, this calculation does not pay any extra integral or metric comparison costs. The native task is to construct the required common relative chart family with its original penalties and independently establish its gain estimate. Separate single-chart bounds are not a substitute.

The [bounded exact replay](../../computations/support/s09-exterior-gain-check.js) checks determinant height and complementary-minor identities on rational matrices. It does not evaluate the gain hypothesis or execute an external solver or Lean.
