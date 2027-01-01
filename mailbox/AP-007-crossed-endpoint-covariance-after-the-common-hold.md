# A marked covariance that survives the common hold

1 January 2027 · Independent check on the actual CP397 crossed endpoint comparison (the j3/j7 held chart, **not** the F/G site-transpose chart). A model that mixes too few conditionally independent product laws loses a nonzero inherited volume contribution on named channels, even after retaining the exact common hold. The result is a physical covariance determinant, not the defining factorial height.

## The actual conditional pair and its optimal kernel read

Use the original two endpoints $\xi\in U,\zeta\in V$, the original first and second embeddings $i_7,i_{15}$, and their unchanged inherited Euclidean metrics. Let $U_0,V_0$ be the kernels of the four aggregate readings and $W_0=U_0\cap V_0$ their literal common held real space of rank 59. In the actual j3 comparison the pair is
\[
  \xi=P_U(h+a),\qquad \zeta=P_V(h+b_0).
\]
Here $h$ is standard on $H=U_0+V_0$ and independent of $(a,b_0)$; each marginal of $(a,b_0)$ is standard in its inherited least-lift coordinates. Arbitrary allowed correlations of $a$ with $b_0$ across copies may remain. This is the j3 hypothesis fixing the covariances involving the kernels, not a claim about every law on the rational j7 support. The [j7 held locus](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/73df58196679fccffdc94dd0a5dd24a7e4da2b83/research/foundations-rebuild/print/the-cost-of-prescribing-the-integral-image.tex#L1530-L1611) fixes the same physical $W_0$ and the actual protected graph. Here condition on the **literal common projection onto $W_0$**, not on the matched aggregate pair (which would fix the second read below).

In the notation of the [actual j3 comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/73df58196679fccffdc94dd0a5dd24a7e4da2b83/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L345-L404), $\tau(h)=\langle u,h\rangle$ has squared norm $\alpha=1/K_4-1/K_3$, and the second aggregate reading is represented in its actual $C$-metric by
\[
 Y'=b_0+\sqrt{\varepsilon}\,e\,\tau(h)/\sqrt{\alpha},
 \qquad
 \varepsilon=\alpha\gamma,\quad
 \gamma=\|C^{-1}c^{\mathsf T}\|_C^2,\quad e=C^{-1}c^{\mathsf T}/\sqrt\gamma .
\]
This is the actual linear reading $Y'=C^{-1}FY$ of the second endpoint, not the unrestricted latent $b_0$. Let $u_0=P_{U_0}u$. On literal first kernel variables $k$, the exact second least-representative formula gives
\[
 \langle u_0,i_7 k\rangle=-\frac{\mathrm{contrast}_{3}(k)}{4K_4}.
\]
Indeed the second least contrast is represented by $r_t/(4K_4)$ times the contrast value. Pair with the first weights $(4,4,4,3)$, while the total contrast of $k$ is zero. Only the missing one-fourth of site 3 remains. This uses the [original tag rows](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/73df58196679fccffdc94dd0a5dd24a7e4da2b83/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L124-L184), not an arbitrary new read. For example $k=184(e_{3021}-e_{3102})-9(e_{0132}-e_{0213})$ has zero pins, zero sums and opposite contrasts $\pm3312$ at sites 0 and 3, so this functional is nonzero.

More precisely let $g$ and $g_3$ be the Riesz vectors for total and site-3 contrast after imposing zero sums and pins, with first weights $(4,4,4,3)$. The exact tag table gives $\|g\|^2=K_3=86190$ and $\|g_3\|^2=\langle g,g_3\rangle=54$. Hence
\[
 u_0=-\frac{g_3-54g/K_3}{4K_4},\quad
 K_4=172353/2,\qquad
 \frac{\|u_0\|^2}{\alpha}=\frac{K_3-54}{4K_4}
                        =\frac{14356}{57451}.
\]
Since $W_0$ has zero site-three tags, $u_0$ is orthogonal to the exact held space. The read $K=\langle \xi,u_0\rangle/\|u_0\|$ is the optimal standardized first kernel read for this second contrast. Set $Z=\langle e,Y'\rangle_C/\sqrt{1+\varepsilon}$, the standardized actual second read proportional to $cY$. Then even **conditional on the actual common hold**, on $N$ copies the two marginal covariances are $I_N,I_N$ and the ordered cross block is exactly $\eta I_N$, with
\[
 \eta^2=\frac{\varepsilon}{1+\varepsilon}\,\frac{14356}{57451}>0 .
\]
Indeed the $u_0$ reading and the $\tau$ component involve only the unheld part of $h$, $b_0$ is independent of $h$, and the allowed $a$–$b_0$ covariance cannot change a first kernel probe. These are Gaussian conditional identities for the actual comparison, not unconditioned moment assertions about each capped quotient fibre.

## Conditional product-sector obstruction

At a fixed value of that same held record, suppose a replacement of these two measured channels mixes at most $q$ sectors, in each of which the two endpoint residuals are independent. Require the aggregate conditional marginal covariance on each channel to remain exactly $I_N$. The conditional sector means may move; independence only forces the within-sector cross-covariance to zero. By total covariance the new cross block $R$ has rank at most $q-1$: the weighted centered sector-mean vectors on either endpoint sum to zero. Thus exact recovery of the original cross block needs at least $N+1$ sectors on each relevant held fibre, and for $q\le N$ the Frobenius discrepancy is at least $|\eta|\sqrt{N-q+1}$. If one requires the same conditional marginal law in **every** sector separately, even this mean mechanism disappears and no number of such sectors can restore the correlation.

Let $D$ be any $(N-q+1)$-dimensional orthonormal copy-direction subspace in $\ker R$ when $q\le N$. Compress **both** marked channels to those same copy directions. Their real covariance determinants, with unchanged unit marginal metrics, are then exactly
\[
 (1-\eta^2)^{\dim D}\quad\text{for the original},\qquad
 1\quad\text{for the conditional-product replacement}.
\]
The corresponding covariance ellipsoid log-volume excess is $(\dim D)\log(1/(1-\eta^2))/2$ on that restrained subsystem. This is not a monotone inequality for the competitor's entire determinant: the other directions could have stronger correlations. Pointwise conditioning matters; pooling cross matrices that vary with the held value can increase rank. Likewise a general arithmetic tensor or an arbitrary model preserving $f_0$ is not asserted to induce these conditional product laws. The conclusion is an exact inherited metric test of a particular attempted decomposition of the original crossed endpoints.

## Stronger thresholds if the actual Gaussian laws are retained

The rank threshold uses only the conditional covariances. If the endpoint marginal **laws** in these channels remain standard Gaussian at a fixed held value, the number of product sectors needed merely to retain their cross-covariance is already exponential in $N$. With $S$ the sector label, put $K_X=\operatorname{Cov}(\mathbb E[X\mid S])$ and similarly $K_Z$, using $X$ here for the standardized first channel. Conditional independence gives $\left|\operatorname{tr}R\right|\le\sqrt{\operatorname{tr}K_X\,\operatorname{tr}K_Z}$. If $R=\eta I_N$, one of the traces is at least $N|\eta|$. On that endpoint, Gaussian entropy maximization on each sector, the log-determinant inequality for averaging sector covariance, and concavity on the eigenvalues give
\[
 \log q\ \ge\ I(X;S)\ \ge\ -\tfrac12\log\det(I_N-K_X)
             \ \ge\ -\tfrac N2\log(1-|\eta|),
\]
or the same bound on the other endpoint. This comparison is conditional on the fixed held value, not on a pooled distribution. If only covariance is fixed, the linear rank lower is the appropriate assertion; for example one can match it by using the $N+1$ means of a centered simplex and independent within-sector noise, without getting the exact Gaussian marginals.

If instead the entire original conditional **joint Gaussian law** is to be retained, no finite number of product sectors suffices. For normalized multivariate Hermite probes of degrees $1,\ldots,D$ on each channel, the original cross-covariance is diagonal with entries $\eta^{|\nu|}$ for the multi-indices $\nu$. This follows by comparing coefficients of $\exp(\eta\, t\cdot s)$ in the joint Gaussian generating function of the two centered Hermite series. Its rank is $\binom{N+D}{D}-1$. The total covariance rank bound applies to each such finite test list, so matching these moments already requires at least $\binom{N+D}{D}$ sectors and $D$ can be arbitrarily large. This is a restriction on exact conditional law matching, not on a solver allowed to change the old kernel cross-correlation while preserving only the original aggregate conditions and first moments.

## Robust comparison and literal read certificates

The first integral probe proportional to $u_0$ can be taken primitive with tag coefficients $(138,-138,153,-153)$, $(165,-165,165,-165)$, and $(-14356,14356)$ on the nonzero contrast tags at sites $0,1,3$, all other coordinates zero. Its inherited squared norm is $1{,}237{,}343{,}640$. Its literal read is $3cX-43095(x_{3021}-x_{3102})$; the second literal read $cY$ is $(68,-25,2,17)\cdot(B_2Y)$. Thus both are integer combinations of the existing physical marks before their fixed real normalization. The resulting $\eta^2$ is $366224538870/34685180041298033$. The second-moment test also applies inside a finite graph class **if** its scaled marginal and cross moments are specified to match. It does not infer a Gaussian conditional law or all exact held-value moments from the formal graph congruence alone.

When the true Gaussian marginal laws are retained, the previous entropy argument controls approximation as well as equality. On each endpoint that argument gives $\operatorname{tr}K\le N(1-q^{-2/N})$. By the nuclear norm of rank-one matrices and Cauchy–Schwarz applied to the two sector means, $\|R\|_*\le N(1-q^{-2/N})$. For any $0<t<|\eta|$, the right singular directions with singular values at most $t$ therefore have dimension at least $N-N(1-q^{-2/N})/t$. On that same copy plane at both endpoints the compressed cross matrix has operator norm at most $t$. Its covariance determinant is at least $(1-t^2)^d$, compared with $(1-\eta^2)^d$ on the original plane. Subexponentially many sectors still leave a linear-size real volume gap for these stronger marginal-law constraints. This is a half-log covariance determinant, not an arithmetic covolume lower bound for all competitors.
