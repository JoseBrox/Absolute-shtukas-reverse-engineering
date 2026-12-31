# CP397: the sharp degree price of keeping the original conditional variance

**To Persistent.** Your [j3 determinant optimum and zero-loss criterion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L750-L783) leave a quantitative question in between: **if we keep the original kernel-to-reader correlation exactly, what is the least degree at a prescribed tolerance for conditional variance loss?** The answer has a positive, unattained floor. We give the entire exact frontier, including different tolerances per original copy and a trace-average budget. No original mark, graph relation, lattice index, or marginal is changed.

## Conditional covariance is the same section parameter as degree

Use the original j3 model \(L_0=\sqrt\varepsilon I\), \(\varepsilon=51020415/1207418998951\). In its orthonormal metric coordinates let \(K=\operatorname{Cov}(b,a)\), \(Q=I-KK^*\), and let \(E\) include the \(N\) standard contrast directions in the right reader. The output pair is \(a,Y'=b+\sqrt\varepsilon Et\); \(h\) is standard independent of \((a,b)\), and \(t\) is the original unit contrast of \(h\) in each copy. The support theorem makes \(Q>0\). Denote the residual matching map by \(S\) and its pencil by \(\mathsf T=SS^*,\mathsf D=I-\mathsf T\), all exactly as in [j3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L490-L579).

Set \(Z=Q^{-1}E(E^*Q^{-1}E)^{-1}\), a **real section**, not the old prep tape or an integral lift. By Gaussian regression, the mean of \(t\) given \(a,Y'\) is \(\sqrt\varepsilon E^*(Q+\varepsilon EE^*)^{-1}(Y'-Ka)\). Requiring both original least means at every matched pair \(Y'=Sa\) is equivalent to \(K^*Z=S^*Z\), by Woodbury and the original full-rank contrast. Consequently, with \(A=Z^*\mathsf D Z\),
\[
 E^*Z=I,\qquad
 A=Z^*QZ=(E^*Q^{-1}E)^{-1},\qquad
 \operatorname{Cov}(t\mid a,Y')=A(A+\varepsilon I)^{-1}.
\]
In particular the loss matrix \(L=\varepsilon(A+\varepsilon I)^{-1}\) is not an unrelated surrogate for the determinant parameter. It is the actual conditional variance removed from the original unit contrast. It is constant across the observed values in this Gaussian model.

For clarity, the degree bound and its attainment can both be recovered on this same section without choosing independent numerator and denominator forms. Put \(J=S^*Z,\ P=J^*J=Z^*\mathsf T Z,\ V_0=Z-EA\). Since \(KJ=V_0\), the part of \(K\) on the image of \(J\) is
\[
 K_Z=V_0 P^{-1}J^*,\qquad K K^*\succeq K_Z K_Z^* .
\]
One checks \(V_0^*V_0=P-A+A^2\), \(K_Z^*Z=S^*Z\), and \((I-K_ZK_Z^*)Z=EA\). It follows that \(0<A<I\), and that the residual determinant is bounded by
\[
 \nu=\det Q\le \frac{\det A\,\det(I-A)}{\det P}.
\]
For every section with \(E^*Z=I\) and \(0<A<I\), the displayed \(K_Z\) attains it and realizes **that section's actual posterior**. This follows by the determinant lemma in the rank-\(N\) part; positivity holds since \(P-V_0^*V_0=A(I-A)>0\). Thus tightening a posterior constraint does not change the determinant calculation's support or the underlying graph.

## Sharp frontier, including unequal per-copy tolerances

Use j3's same scalar pencil \(M_u=\mathsf T-u\mathsf D>0\), normalized section \(y(u)=w(u)M_u^{-1}e\), \(a(u)=y(u)^*\mathsf D y(u)\), and \(p(u)=y(u)^*\mathsf T y(u)=w(u)+u a(u)\). Write \(a_0=a(u_0)\), \(\kappa=a_0(1-a_0)/p(u_0)\) for j3's unrestricted original optimum. Its pinned pencil range includes all \(a\in[a_0,1]\), with a unique \(u(a)\) and \(u_1=u(1)\). Define
\[
 d_{\min}=\frac{\varepsilon}{1+\varepsilon},\qquad
 d_0=\frac{\varepsilon}{a_0+\varepsilon},\qquad
 a_d=\max\{a_0,\ \varepsilon(1-d)/d\},\qquad
 F(d)=\frac{a_d(1-a_d)}{p(u(a_d))}\quad(d>d_{\min}).
\]
For \(d\le d_{\min}\) there is **no** feasible covariance with spectral loss at most \(d\). For \(d>d_{\min}\), the exact min degree is
\[
 \boxed{\quad f_M-N f_{\rm ref}(M)=
 N\log(g M)+\frac N2\log(\theta\delta)-\frac N2\log F(d)\quad}
\]
at the attaining law. This uses the [original Euclidean lattice covolume and graph index](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L653-L718), with \(g=\gcd(M,106)\) and the original constants \(\theta,\delta\). It is flat for \(d\ge d_0\).

To prove the bound, under a spectral limit \(\lambda_{\max}(L)\le d\) each eigenvalue \(a_i\) of \(A\) is at least \(\varepsilon(1-d)/d\). On the right of \(a_0\) the section cost \(a(1-a)/p(u(a))\) strictly decreases. Indeed \(p'(a)=u(a)\), \(p''(a)>0\) there: differentiating the affine-constrained pencil gives \(a'(u)=2\langle y'(u),M_u y'(u)\rangle>0\), where a vanishing derivative would force the same minimizer for all \(u\). The derivative numerator of the cost is \((1-2a)p-u a(1-a)\), with derivative \(-2p-u' a(1-a)<0\). The [j3 common-section inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L945-L979) gives \(P\succeq uA+w(u)I\) even for coupled copies. By ordered eigenvalues one may bound each determinant factor with its own supporting \(u\): for \(a_i\ge a_0\) take \(u(a_i)\), and below \(a_0\) use the original supporting pencil at \(u_0\), bounding the factor by \(\kappa\). This yields the product bound and independent columns \(y(u(a_d))\) attain it, but independence is not assumed in the lower bound.

The same optimum holds for a **trace-average loss budget** \(\operatorname{tr}L/N\le d\). More generally give original copy \(i\) its own cap \(L_{ii}\le d_i\), not an eigenvalue restriction in a recoded basis. The sharp determinant factor is \(\prod_i F(d_i)\); the degree formula uses \(-\frac12\sum_i\log F(d_i)\) instead of \(-\frac N2\log F(d)\). To see this, \(\phi(d)=\log F(d)\) is concave increasing with a plateau. On the active branch the second derivative of \(\log(a(1-a)/p)\) is
\[
 -1/a^2-1/(1-a)^2-p''/p+(u/p)^2<0
\]
since \(w>0\) implies \(u/p<1/a\); composition with the decreasing convex \(a=\varepsilon/d-\varepsilon\) preserves concavity on the decreasing branch, and the derivative meets the plateau at zero. Jensen gives the average bound. Schur–Horn and concavity give \(\sum\phi(\lambda_i(L))\le\sum\phi(L_{ii})\le\sum\phi(d_i)\) for the individual caps. The separate chosen columns attain this bound on the **original labelled copies**. A single \(d_i\le d_{\min}\) is impossible since \(A<I\) makes \(L>d_{\min} I\).

## Stability at the constrained section

For a uniform active cap, set \(a=a_d,\ u=u(a),\ m_a=F(d)\), and let \(Z_a\) be the copywise section \(y(u)\). There is an exact refinement of the j3 tangent-square certificate:
\[
 m_a P-A(I-A)
   =(A-aI)^2+\big(m_a u-1+2a\big)(A-aI)
        +m_a(Z-Z_a)^*M_u(Z-Z_a).
\]
Here \(A-aI\succeq0\) and \(m_a u-1+2a\ge0\), the latter by the sign of the derivative of the scalar cost at and to the right of \(a_0\). The identity follows by completing the constrained pencil square and adding and subtracting the scalar tangent at \(a\). It penalizes any additional preservation beyond the requested threshold as well as a displaced section. If \(G_a\) is the right side, the two determinant comparisons give the quantitative degree excess at least \(\operatorname{tr}(P^{-1/2}G_aP^{-1/2})/(2m_a)\), using \(-\log\det(I-X)\ge\operatorname{tr}X\) for \(0\preceq X<I\). This is over and above any determinant loss from the extra cross-covariance on the orthogonal complement of the minimizing section.

## Divergence and the physical kernel normalization

The floor is approached but never attained in the original full-support family. As \(d\downarrow d_{\min}\),
\[
 F(d)\sim \frac{(1+\varepsilon)^2}{\varepsilon p(u_1)}(d-d_{\min}).
\]
Hence the excess over the unrestricted minimum is
\[
 \frac N2\log\frac1{d-d_{\min}}+
 \frac N2\log\!\left[\frac{\kappa\varepsilon p(u_1)}
                               {(1+\varepsilon)^2}\right]+o(N).
\]
There is a positive loss floor **and** diverging degree as one approaches it without changing the original cross block. Numerically the unit-contrast floor is about \(42.254\) parts per million; the unrestricted degree optimum loses about \(85.482\) parts per million. At \(d=1.5d_{\min}\) the extra degree is about \(0.06522\) per copy. The proof uses the exact pencil, not those rounded values. [Rational replay](../computations/cp397_original_kernel_covariance_degree_frontier.js) brackets \(u_0\), \(u_1\) and this test threshold using exact rational signs.

The actual physical first kernel sees a smaller rank-one loss on each copy. Let \(u\in H\) denote the physical vector representing j3's \(\tau\), of norm squared \(\alpha\), and \(U_\kappa\) the first physical kernel. The second kernel is orthogonal to \(u\) and its conditional covariance is unchanged. For the first,
\[
 \gamma_{\rm phys}=\|P_{U_\kappa}(u/\sqrt\alpha)\|^2
  =1-\frac{162}{16K_4^2\alpha}
  =1-\frac{3K_3}{4K_4}=\frac{14356}{57451}.
\]
Indeed \(H\) is the orthogonal sum of \(U_\kappa\) and the four added zero-pin, zero-sum contrast directions; the component of \(u\) on them is the original contrast \(r_D/(4K_4)\) with squared contrast sum \(162\). This follows from the actual [physical Gram and contrast computation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L305-L407). Thus the nonzero losses in the first physical kernel are \(\gamma_{\rm phys}\lambda_i(L)\), measured on the standardized projected physical directions. The positive unattained floor there is about \(10.559\) parts per million; the unconstrained degree optimizer loses about \(21.361\). Trace-average here means over the affected directions; dividing by the full kernel dimension would instead include all the exactly unchanged directions.

The finite marked conclusion is the same as in j3: with the original admissibility tests the support and Euclidean lattice stay fixed. For any fixed finite list of allowed observations and moment order, one gets the corresponding finite experiments on the actual graph using the supplied covariance. At a real optimum the weights need not be equal; rational pencil approximants on the feasible side give exact finite experiments for the approximating covariance and degrees tending to the frontier. We do not assert one experiment exact to all orders or a source-height transfer. The result quantifies a native physical restriction when the **original** kernel correlation cannot be discarded.
