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

For a uniform active **spectral** cap, set \(a=a_d,\ u=u(a),\ m_a=F(d)\), and let \(Z_a\) be the copywise section \(y(u)\). There is an exact refinement of the j3 tangent-square certificate:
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


## When part of the old correlation may be released

The main result above keeps the original block exactly. Here instead use **j3's explicitly allowed changes** to \(L_0\), retaining both marginal laws, the literal graph and supporting lattice, and both matching means. A spectral variance-loss cap can be combined sharply with that change budget. This is not a relaxation of the finite graph tests.

For fixed \(L_0\), write its positive singular values in ascending order \(\ell_1,\ldots,\ell_q\), and \(\beta_i=\varepsilon-\ell_i^2\) in descending order. Let \(D_\ell=\operatorname{diag}(\ell_i)\), \(\mathcal B_*=\operatorname{diag}(\beta_i)\), and let \(E_1,E_0\) be the active and inactive left spaces in the [j3 reduction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L786-L858). Here \(\mathcal B_*\) is the pencil's diagonal matrix, not the normalized full correlation map below. Use \(Q=H_b-KK^*\) and \(Z=Q^{-1}E_1(E_1^*Q^{-1}E_1)^{-1}\). Exactly as before the mean condition gives \(K^*Z=S^*Z\). This time
\[
  (E_1^*Q^{-1}E_1)^{-1}=A_*+\mathcal B_*,
  \qquad A_*=Z^*(\mathsf D+\varepsilon E_0E_0^*)Z .
\]
The right singular rotation is only a way to express the real conditional covariance; no finite labels have been rotated. The posterior on those active unit contrasts is \((I+D_\ell(A_*+\mathcal B_*)^{-1}D_\ell)^{-1}\), with identity on inactive contrasts. Equivalently the loss on the active block is exactly \(D_\ell(A_*+\varepsilon I)^{-1}D_\ell\) by Woodbury. For \(0<d\le1\) the operator loss bound \(\le d\) is therefore exactly
\[
       A_*\succeq \operatorname{diag}(\ell_i^2/d-\varepsilon).
\]
If \(q>0\), feasibility is strict: \(d>\max_i\ell_i^2/(1+\varepsilon)\), since \(A_*<I\). Nonzero active modes exclude zero loss. If \(q=0\) the zero-loss solution is the one already supplied by j3.

For each active singular value let \(a_{\beta_i}\) be the original one-copy determinant maximizer at parameter \(\beta_i\), and set \(a_i=\max(a_{\beta_i},\ell_i^2/d-\varepsilon)\). The new sharp determinant factor for fixed \(L_0\) is
\[
 (1+\varepsilon)^{N-q}
       \prod_{i=1}^{q}
           \frac{(a_i+\beta_i)(1-a_i)}{p(u(a_i))}.
\]
It enters exactly the previous degree formula with the actual graph index. For proof, the ascending eigenvalues \(x_i\) of \(A_*\) dominate the ascending required lower bounds. The j3 opposite-pairing inequality gives \(\det(A_*+\mathcal B_*)\le\prod_i(x_i+\beta_i)\) **without** assuming commutation. Its same-section pencil estimate bounds the corresponding denominator eigenvalue by \(u_i x_i+w(u_i)\). If the cap is inactive for the scalar branch, use the author's tangent-square bound at \(a_{\beta_i}\). Otherwise take \(u_i=u(a_i)\): the ratio \((x+\beta_i)(1-x)/(u_i x+w(u_i))\) is strictly decreasing for \(x\ge a_i\). Its derivative numerator is decreasing there and is negative at \(a_i\), by the strict right-branch sign of \((1-\beta_i-2a)p-u(a+\beta_i)(1-a)\). This yields the stated upper bound.

For equality, the \(a_{\beta_i}\) themselves increase as \(\ell_i\) increases: increasing \(\beta\) decreases the derivative in \(a\) of \(\log((a+\beta)(1-a)/p)\) on the shared scalar branch, hence moves its unique maximum to the left. The two lower bounds combined in \(a_i\) thus have consistent increasing order. Place the actual one-copy sections \(y(u(a_i))\) in that order. The resulting section and its determinant-attaining covariance from j3 have the stated posterior, achieve the loss cap, and realize the product. This is an operator-loss result for general \(L_0\), not an asserted trace-average formula in the mixed noncommuting case.

Finally impose the old [partial-correlation budget](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L1102-L1177):
\[
 \operatorname{rank}(I-\mathcal B)\le j,\quad
 \|I-\mathcal B\|\le\eta,\quad
 \mathcal B=L_0/\sqrt\varepsilon,\quad 0\le\eta\le1 .
\]
The exact optimum takes \(N-j\) original singular values \(\sqrt\varepsilon\), and \(j\) reduced values \((1-\eta)\sqrt\varepsilon\). Substitute these in the product just proved; all zero values receive the **inactive** factor \(1+\varepsilon\), not the active limit. Indeed at least \(N-j\) singular values of \(\mathcal B\) are \(\ge1\) by its isometric fixed space; all singular values are \(\ge1-\eta\). For positive \(\ell\), reducing \(\ell\) increases \(\beta\) and weakens the scalar lower bound on \(a\), so the feasible maximum increases strictly. At zero the old strict jump remains for every fixed positive tolerance in the feasible regime. The allowed choice \(I-\eta P_j\) attains all bounds simultaneously. Thus if \(j<N\) the best possible loss still has the original positive floor; if \(j=N\) and \(\eta<1\) the new strict floor is \(\varepsilon(1-\eta)^2/(1+\varepsilon)\); full removal \(j=N,\eta=1\) attains loss zero. At a positive floor equality is still infeasible. For positive tolerances with a feasible left-hand regime and j>0 there is a strict degree-price jump at full removal; for d=0 with all modes removed, only the removal endpoint is feasible, not a finite left limit. These statements keep the complete j3 finite test list when L0 is singular; the invertible-case difference test alone does not establish those caps. The support remains the marked 75N-dimensional j3 space, not the smaller old ambient-projection support. The physical first-kernel loss is still obtained by the factor 14356/57451, unchanged by the right singular-space change.

For fixed nonzero \(L_0\), if the largest squared singular value \(v>0\) has multiplicity \(k_{\rm top}\), write \(d_{\rm floor}=v/(1+\varepsilon)\). Each top-mode factor is asymptotic to
\[
  \frac{(1+\varepsilon-v)(1+\varepsilon)^2}{v\,p(u_1)}
             (d-d_{\rm floor}),
\]
and all smaller or inactive factors have positive limits. Thus the blow-up coefficient in degree is \(k_{\rm top}/2\), not necessarily \(N/2\). For the partial-release optimum with \(0<\eta\le1,\ j<N\) it is \((N-j)/2\); the all-zero block has no such pole.

There is also an exact **trace-budget** allocation for fixed \(L_0\), distinct from applying the operator cap to each copy. Order \(\ell_i\) ascending as above and let \(D_{\mathrm{tr}}\) be the total active loss budget. The trace rearrangement applied to \(D_\ell^2\) and \((A_*+\varepsilon I)^{-1}\) gives \(\operatorname{tr}L\ge\sum_i \ell_i^2/(x_i+\varepsilon)\), where the \(x_i\) are the ascending eigenvalues of \(A_*\). This is the same opposite eigenvalue pairing (with the \(\beta_i\)'s) as in the determinant upper bound. Replacing any \(x_i<a_{\beta_i}\) by \(a_{\beta_i}\) weakens the trace requirement and preserves the determinant upper bound and the order. The exact degree therefore uses the product maximization
\[
  (1+\varepsilon)^{N-q}
  \max_{\substack{a_i\ge a_{\beta_i},\ a_i<1\\
                   \sum_i\ell_i^2/(a_i+\varepsilon)\le D_{\mathrm{tr}}}}
       \prod_i \frac{(a_i+\beta_i)(1-a_i)}{p(u(a_i))}.
\]
To see this maximum can be ordered and attained, use one multiplier \(\mu\ge0\) and maximize the logarithm of each factor minus \(\mu\ell_i^2/(a+\varepsilon)\). The logarithm is strictly concave in \(a\): \(p''\ge0\) and \(p>u(a+\beta_i)\), with the latter following from the j3 positive pencil on a zero-copy block (\(w(u)>u\varepsilon\)). The extra negative reciprocal is concave as well. The derivative
\[
 \frac1{a+\beta_i}-\frac1{1-a}-\frac{u}{p}
           +\frac{\mu\ell_i^2}{(a+\varepsilon)^2}
\]
increases with \(\ell_i\) at each common feasible \(a\), so its scalar maximizers are in ascending order. For an active feasible trace cap, increasing \(\mu\) takes the trace continuously and strictly down from the unconstrained value to the unattained floor \(\sum_i\ell_i^2/(1+\varepsilon)\). Independent sections attain both the determinant and trace inequalities. Under the same rank/operator change budget, the same extremal singular values remain optimal by decreasing \(\ell_i\): this raises each numerator at a fixed feasible section and relaxes its trace cost. The trace allocation on those two groups is generally **not** the product of the per-slot operator-bound factors.

In information language, for the fixed original block the Gaussian conditional mutual information of \(t\) and \(Y'\) given \(a\) is \(-\frac12\log\det(I-L)\). Thus a per-copy **average Gaussian information** cap \(s\) obeys the same homogeneous frontier after setting \(d=1-e^{-2s}\): the latter is increasing and concave in \(s\), and the previous concave product bound and Jensen apply to the loss eigenvalues. The direct-copy optimizer attains it and its unattained floor is \(\frac12\log(1+\varepsilon)\). This is information of the supplied Gaussian model, not the Shannon entropy of one finite integral sample and not Alpöge's information point for a source residue label.
