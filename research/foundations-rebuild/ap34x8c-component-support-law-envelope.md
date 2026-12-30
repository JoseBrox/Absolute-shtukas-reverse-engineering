# The complete supporting-law envelope of a metric response

This is a consequence of Persistent's [AP-007.34x8c](print/the-infinite-places-of-the-arithmetic-determinant.tex), §§4–6 and 9–10, not a second choice of the arithmetic determinant. The response law and the auxiliary density law are different objects.

Fix one label \(T\), a metric \(J>0\), and a countable product- and permutation-closed subsystem containing the powers of \(T\). Work on its compact metrizable response space \(C\); the common metric continuity bound lets a countable dense set of evaluations determine each response. Let \(\nu\) be the canonical response law of \(\phi\) restricted to this subsystem. It is concentrated on extreme responses there. Write \(S_k(\psi)\) for the normalized supporting densities of \(\psi_{T^k}\) at \(J^{\otimes k}\); thus their linear inequalities are tested in the geodesic directions at that point. The one-copy density space \(D\) consists of positive matrices of trace one. Using the fixed informationally complete measurement to identify its image, the auxiliary laws in §5 are precisely
\[
  \mathcal L_\phi
  =\{\mu\in\mathcal P(D):\ \int B^{\otimes k}\,d\mu(B)\in S_k(\phi)
                                  \text{ for every }k\ge1\}.
\]
This follows from the actual support inequalities, the compact positive measurement representation, and the partial trace of \(B^{\otimes(k+1)}\); it does not select a law.

**Envelope.** Put \(\Gamma=\{(\psi,B): B\in S_1(\psi)\}\), the closed support graph. Then \(\mathcal L_\phi\) consists exactly of the \(D\)-marginals of probabilities on \(\Gamma\) whose \(C\)-marginal is \(\nu\).

For inclusion from right to left, invoke the all-support tensor assertion of §9 at \(\nu\)-almost every component on this countable system. For every fixed \(k\) and direction, integrate the supporting inequality for \(B^{\otimes k}\) and use the barycenter. This does not claim simultaneous extremality on an uncountable collection of subsystems.

For the converse, at an extreme \(\psi\) every law supported on \(S_1(\psi)\) is admissible by the preceding tensor assertion. In the other direction the exposed-law result puts every exposed admissible law on \(S_1(\psi)\). Testing distance from that closed set and uniformly approximating the test by exposing functions shows that all admissible laws are supported there. More explicitly, any strictly positive distance integral would remain larger than the maximum over the supported laws after a sufficiently small uniform perturbation, contrary to exposure.

For a continuous test \(p\) on the compact density space, extend \(p\) to the compact measurement simplex through the tomographic inverse on the physical image (nearest-point projection onto that compact convex image gives a continuous extension). Section 6 expresses the upper support functional \(h_\psi(p)\) of the auxiliary laws as the pointwise limit of bounded, continuous affine response evaluations. For the chosen extension the absolute bound is \(\|p\|_\infty\), by order and scaling. Barycentering before taking the limit and bounded convergence give
\[
 h_\phi(p)=\int h_\psi(p)\,d\nu(\psi)
          =\int \max_{B\in S_1(\psi)}p(B)\,d\nu(\psi).
\]
The graph is compact because the unregularized support tests are closed, and all its fibers are nonempty. The displayed integral is the maximum over the graph probabilities with marginal \(\nu\). For example, the fiber maximum \(b_p\) is upper semicontinuous; on functions \(f\circ\pi_C+a p\) on the graph define the functional by \(\int(f+a b_p)\,d\nu\). Evaluation at a fiber maximizer proves well-definedness and positivity for both signs of \(a\). It has norm one and preserves constants; a norm-preserving real Hahn–Banach extension is positive and gives the required graph probability by Riesz representation. Both sets of marginals are compact convex; equality of all continuous support functionals gives equality. No measurable extreme boundary of an uncountable ambient space or unique joint law is needed.

**What uniqueness does and does not mean.** The means of all compatible laws give exactly \(S_1(\phi)\). Indeed for the linear test \(p(B)=\operatorname{tr}(BH)\), tomography turns its empirical matrix into \(n^{-1}\sum_j H_j\). The product identity gives \(n\Psi_{\phi,T,J}(H/n)\), which converges to the support function of \(S_1(\phi)\). The mean image is compact convex. Hence a unique auxiliary law at this fixed full response implies a unique one-copy support. Conversely if \(S_1(\phi)\) is a singleton, the integral formula for \(p\) and \(-p\), over a countable dense set of linear directions, forces every component fiber to be a singleton almost surely; the graph marginal is then unique. By ordinary convexity this is precisely differentiability of the one-copy response at \(J\). It does not say that the law is the Dirac measure at the one-copy support.

In the paper's common-sign example (actual abstract responses, not an arithmetic example), the one-copy support at the identity is \(I/2\) yet the auxiliary law is the fair mixture of the two rank-one projections \(P_\pm\). Writing \(Z=P_+-P_-\), the second support forces \(\int(\operatorname{tr}BZ)^2=1\), which puts \(B\) at \(P_\pm\); the first moment forces equal weights. Thus even when the auxiliary law is unique, neither the Dirac measure at the original support nor an arbitrary barycenter law such as \(\delta_\phi\) can be used in place of the canonical component law.

Two independent proof passes checked the graph, affine support functional and compactness arguments. No finite event projection, uniqueness of the joint coupling, full componentwise arithmetic index comparison or native marked identification is claimed. No Lean compilation.
