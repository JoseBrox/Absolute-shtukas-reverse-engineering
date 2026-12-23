# Ordinary tensor overlaps from common primitive sources

To compare many strict readings, one can keep the original sources they literally share, multiply the remaining representative sources by the verified conductor, and compare the resulting ordinary images. This avoids finding a common adapted target basis or a small synchronized target quotient. The arithmetic bound uses each reading's own tensor depth law. Transferring it to actual score windows or to one inherited coefficient Gram requires separate hypotheses; unequal prime rates can defeat the Gram inequality even when each actual reading separately has positive slack.

## 1. Original source splits and own-reading laws

Fix a prime \(p\), an integer \(a\ge1\), and the original full target \(X\) of rank \(m\). All lengths are ordinary and taken before finite reduction. In each reading \(\theta\), the strict source \(D_\theta\) is the external direct sum of its original named primitive cut domains. The fixed original coefficient maps restrict to \(F_\theta:D_\theta\longrightarrow X\). Assume \(F_\theta\) is generically injective and ordinarily isomorphic to its raw image \(L_\theta\), with
\[
                        p^aX\subseteq L_\theta\subseteq X.
\]
Use the original disjoint physical products, including the products of the primitive constrained source graphs below. In the native setting this is the [disjoint primitive product rule](primitive-products-at-every-depth.md#1-statement), not exactness of arbitrary products of nonprimitive images.

For a finite family of requested readings, take a cover by \(n\) cells, with one requested representative \(c\) in each. In that representative's **original source**, suppose there is a verified primitive split
\[
                       D_c=G_c\oplus B_c,\qquad
                  \beta_c=r(B_c)/m\le\beta .
\]
The good part \(G_c\) must have a literal inclusion into the original named source list of every reading in the cell with unchanged maps. Common extrema of nested cuts on each original name, followed by their disjoint products, can supply this split; see [the moving-terminal model](ordinary-source-envelopes-with-a-moving-terminal-aperture.md#4-a-source-envelope-and-two-ordinary-floor-comparisons). This does not confine the changing images to a small target summand. In a metric cover, recentering at a requested reading may double the radius used to verify the split.

Let \(S_\theta=L_\theta^{[N]}\), \(M=m^N\), and \(X_N=X^{[N]}\). Assume each representative has its own verified law
\[
\begin{gathered}
 \ell_p\!\left(p^tX_N/(p^tX_N\cap S_\theta)\right)
       =M\,\mathbb E(A_\theta-t)_+ ,\\
 A_\theta=\sum_{i=1}^{N}Z_{\theta,i},\qquad
 0\le Z_{\theta,i}\le a,\qquad
 \mathbb E Z_{\theta,i}=\mu_\theta=m^{-1}\ell_p(X/L_\theta),
\end{gathered}
\]
with independent copies over the disjoint slots of that reading. A matching upper tail bound suffices for the upper estimate below. Neither the conductor alone nor an averaged marginal colength in a component mixture proves this law. There is no assumption of independent laws **between** readings or of a relative Smith decomposition for their images.

## 2. Two ordinary quotient tails

In a cell put \(E_c=F_c(G_c\oplus p^aB_c)\). The good part has its literal original lift into every cell member. For \(b\in B_c\), the unique preimage of \(p^aF_c(b)\) in the member's original strict source exists by its conductor. This includes any earlier spill in the output and does not use a target inverse on the whole carrier. Parameterized by \(D_c\), the combined transport has a primitive graph split by the source projection. Its genuine disjoint products give
\[
      T_c=E_c^{[N]}\subseteq S_\theta
                \quad(\theta\text{ in the cell of }c).
\]
Also \(E_c\supseteq p^aL_c\supseteq p^{2a}X\). Relative to \(S_c\), the exponents of \(T_c\) have exactly the law of \(a\,\operatorname{Bin}(N,\beta_c)\): the original representative split has rank fractions \(1-\beta_c,\beta_c\), and each bad slot scales by \(p^a\). This law lives in the representative's own source, not a basis adapted to other raw images.

For nonnegative integers \(t,k\), intersect \(p^{t+k}X_N\) first with \(p^kS_c\), and then with \(T_c\). The first intersection is \(p^k(p^tX_N\cap S_c)\); multiplication by \(p^k\) preserves the indicated ordinary length. The remaining loss is at most the length tested on \(p^kS_c\). Thus
\[
\begin{aligned}
 \ell_p\!\left(p^{t+k}X_N/(p^{t+k}X_N\cap T_c)\right)
  &\le \ell_p\!\left(p^{t}X_N/(p^{t}X_N\cap S_c)\right)\\
  &\quad+\ell_p\!\left(p^kS_c/(p^kS_c\cap T_c)\right)\\
  &=M\mathbb E(A_c-t)_+
       +M\mathbb E(a\,\operatorname{Bin}(N,\beta_c)-k)_+ .
\end{aligned}
\]
These are two separately exact quotient laws, not a claim about their joint distribution. The image of the floor \(p^{t+k}X_N\) modulo \(\bigcap_c T_c\) injects into the sum of its images modulo the \(T_c\)'s; the remaining ambient floor costs at most \(M(t+k)\).

Write \(J_{\mathrm{str}}=\bigcap_\theta S_\theta\), \(\mu_*=\sup_\theta\mu_\theta\) over the requested readings, and
\[
             \Psi_\xi(x)=\mathbb E(a\,\operatorname{Bin}(N,\xi)-x)_+.
\]
For \(Z\in[0,a]\), the endpoint chord inequality for the convex positive-part function bounds its contribution by that of \(a\) times a Bernoulli variable of mean \(\mathbb E Z/a\), conditioning on all other slots. Iteration and monotonicity of the binomial in its parameter then give the finite bound
\[
 \boxed{\quad
 \frac{\ell_p(X_N/J_{\mathrm{str}})}{M}
 \le t+k+n\bigl(\Psi_{\mu_*/a}(t)+\Psi_{\beta}(k)\bigr).
 \quad}                                                               \tag{1}
\]
One can minimize over \(t,k\) or use the individual cell tails. This is an upper bound, not an equality for arbitrary families. The strict meet already contains \(p^{aN}X_N\), whereas the constructed cell envelopes need only contain \(p^{2aN}X_N\). The lower strict cost is \(NM\mu_*\), by containment in each strict image. For an anchor \(\theta_0\), the ordinary relative length is the ambient colength minus \(NM\mu_{\theta_0}\); the excess over its capped loss at any depth is bounded by that relative length. No assertion identifies ordinary intersection with a fresh modular solve.

## 3. Entropy tradeoffs and a source versus target control

Let \(H=\log(2n)\). Take \(t\) to be the ceiling of \(N\mu_*+a\sqrt{NH/2}\), and \(k\) the ceiling of \(aN\beta+a\sqrt{NH/2}\). For each centered binomial, integrating the Hoeffding tail above \(r=a\sqrt{NH/2}\) gives a positive-part expectation at most \(Ca\sqrt N e^{-H}\), using \((r+u)^2\ge r^2+u^2\). Hence the extra over \(NM\mu_*\) in (1) is
\[
                   O\bigl(aM[N\beta+\sqrt{N\log(2n)}+1]\bigr).           \tag{2}
\]
There is no compulsory \(\log N\) for a fixed finite family: use singleton cells with \(\beta=0\). For a small bad fraction, the second ceiling can instead use \(a[N\beta+\sqrt{2N\beta H}+2H/3]\). Indeed the Bernoulli Bernstein bound at excess \(\sqrt{2N\beta x}+2x/3\) is \(e^{-x}\); integrating with respect to that excess above \(x=H\) gives a remainder at most \(Ca(\sqrt{N\beta}+1)e^{-H}\). Formula (1) is available without either tail simplification.

If a radius-\(w\) cover has \(\beta(w)\ll w^\alpha\), \(\alpha>0\), and polynomial cover count, take \(w=N^{-1/(2\alpha)}\) to obtain the uniform extra \(O(aM\sqrt{N\log(N+1)})\). If \(\log(2n(w))\ll w^{-\delta}\), \(\delta>0\), take \(w=N^{-1/(2\alpha+\delta)}\) and obtain \(O(aM N^{(\alpha+\delta)/(2\alpha+\delta)})\). Total boundedness and \(\beta(w)\to0\) alone give \(o(NM)\) for fixed \(a\), by letting \(w\) decrease sufficiently slowly. These rates are upper bounds for the source method, not optimality claims.

The [synchronized primitive target comparison](ordinary-tensor-meets-from-synchronized-primitive-tubes.md#3-metric-entropy-and-the-ordinary-dual-sum) can give sharper rates using centered relative edge laws and a genuine small synchronized target envelope. Here there is no such target hypothesis. Nor does a pairwise small quotient imply the common original source split used in (1).

For an exact distinction, work over a DVR \(R\) with finite residue field and put \(X=Re_0\oplus U\), where \(U\) has basis \(e_1,\ldots,e_{m-1}\), \(m\ge3\). Fix the global list of \(p^ae_j\) on \(U\) and all columns \(e_0+u\), for chosen lifts of \(u\in U/pU\) (use a uniformizer in place of \(p\) for a general DVR). Each reading uses the same \(m-1\) charged labels and one varying label, so that
\[
           L_u=p^aU+R(e_0+u)=p^aX+R(e_0+u),\qquad \beta=1/m .
\]
The common source envelope is \(p^aX\). Modulo \(p\), the residual lines span the whole target. If all their projected images in \(X/P\) agree for a primitive \(P\), the image must be the full quotient mod \(p\) but of dimension at most one. Thus \(r(P)\ge m-1\). There are more than \(m\) lines, so no common residue-coordinate basis works. For \(N<m\), take the subfamily \(u=0,e_1,\ldots,e_{m-1}\). Its unit lines form a basis, and every tensor basis word misses one line; that reading charges all its slots. Including all readings therefore gives exactly the ordinary meet \(p^{aN}X_N\), and excess over each strict marginal exactly \(aNM/m=aNM\beta\).

To make every marked column primitive, adjoin a common unit coordinate \(w\) and replace the old common list by \(w,w+p^ae_j\). The images are \(Rw\oplus L_u\) and \(\beta=1/(m+1)\). Their residual planes through the common line still cannot all be coordinate planes and still require \(r(P)\ge m-1\) in a synchronized quotient, since their span is full and their dimension is two. On the disjoint tensor block with \(j\) slots outside \(w\) the meet is the \(p^{aj}\) floor, so the normalized excess is \(aN/(m+1)\). The [exact finite replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/primitive-source-envelopes) verifies both forms. This is an original fixed-column algebraic control, not a Gaussian score-window example.

## 4. Separate actual-window and coefficient-price hypotheses

Assume now that actual unpadded words use the same original score paths and maps throughout the parameter family. Suppose their deterministic per-slot score shifts, true supporting means and any original interval frequency profiles have a uniform modulus \(\omega(w)\). This regularity is not a consequence of the ordinary comparison. On a radius-\(w_N\) cover, tighten each representative's own tolerance \(\eta_N\) by \(C\omega(w_N)\). With the constant chosen from the original moduli, each tightened actual source lies, word by word, in every actual source of that cell. This uses unchanged paths and original coefficients, not a simultaneous strict selector or any identification of different padded exact types.

In each representative assume that imposing its tightened actual cuts on the strict source gives a primitive retained source with omitted rank at most \(b_c\). Its image must be \(S_c\cap\Lambda V_c\), with \(V_c\) the generic retained image and \(\Lambda V_c\) its primitive lift in the ambient carrier. This follows, for example, by the original strict isomorphism and primitive own-source intersection. It is not saturation of the retained image. In the ordinary meet of representative stricts impose all these pure constraints. The result lies in the actual ordinary meet \(J\); its quotient inside the representative meet is torsion-free with rank at most \(\sum_c b_c\). By [the ordinary scalar Euler identity](../intrinsic-comparison/adelic-subquotients.md#5-torsion-reduction-and-isogeny-indices), it costs at most \(h\sum_c b_c\) in depth \(h\).

Thus (1), with the representative means bounded by the requested \(\mu_*\), and the separate deletion bound give
\[
                 C_{p,h}(J)\le NM\mu_*+\mathcal E_{p,N,h},
\]
where \(\mathcal E_{p,N,h}\) is the arithmetic excess bound plus \(h\sum_c b_c\). Here \(C_{p,h}(J)\) is the length missing from the full target at depth \(h\). This is only an ambient upper bound. If \(h_N\sum_c b_c=o(NM)\), the arithmetic excess is \(o(NM)\), and a uniform lower rate for the true individual actual windows has been independently verified at \(h_N\), containment in an individual window with near-worst mean gives the corresponding actual ambient rate. Polynomial covers with a uniform moderate-deviation deletion bound are one way to make the deletion negligible. Relative to a strict anchor the strict baseline drift is \(NM(\mu_*-\mu_{\theta_0})\); inside an actual anchor its separate outside-strict discrepancy must also be controlled to transfer the relative estimate.

For real payment require a **verified** individual coefficient inequality, with reading-specific literal price pairing \(\langle d^\theta,\log z\rangle\) and slack \(s_\theta\), on the same inherited full-row
\[
                         G_N=C_N\operatorname{diag}(z) C_N^t .
\]
In particular suppose its paid arithmetic term is \(2NM\sum_{p\in\mathcal P}(\log p)\mu_{\theta,p}\) for a fixed finite prime set \(\mathcal P\). To charge the common ambient cost against that same inequality replace its slack by
\[
                    s_\theta-
        2\sum_{p\in\mathcal P}(\log p)(\mu^*_p-\mu_{\theta,p}) .           \tag{3}
\]
Indeed the common cost is bounded by the primewise worst arithmetic term plus \(2\sum_p(\log p)\mathcal E_{p,N,h}\). Apply the resulting inequality reading by reading, or take the maximum of the **complete** corrected price and slack pairings (a convex average also works). Never add distinct readings' offers to each other. Identical primewise means, a common worst anchor with sufficient slack, or a separately sufficient drift budget can preserve positive slack. Equal weighted marginal costs alone do not ensure componentwise balance. This is an inherited coefficient Gram statement, not a norm on physical source lifts.

## 5. Genuine actual fixed-Gram failure under prime drift

On one original physical row take the [opposite pair of Gaussian paths](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) in its own common frame. The fixed scalar columns are \(4,9\), with shifts \(S_1+t,S_2-t\) and \(S_2=-S_1\) in that pair frame. Write \(X=S_1+t\) in the scalar law and \(b=\Phi(t/\sigma)\). The actual strict sources are the positive and negative pieces, with ranks \(b,1-b\). Their generic score is \(|X|\). Independent perturbations of the two original label shifts can change the selected sign only in a genuine \(O(\epsilon)\)-rank strip, with a score discrepancy \(O(\epsilon)\) on that strip. Thus the original supporting mean is \(\alpha_t=\mathbb E|X|\) and its true label profile is \((b,1-b)\).

At \(p=2,3\) the strict depth means are \(2b,2(1-b)\), with \(p^2\) conductor at each prime. The same marginal rates hold in the separately generated **actual** windows at their own original summed threshold \(N(\alpha_t-\eta_N)\), for instance with \(\eta_N=N^{-1/8}\) and \(h_N=\lceil N^{5/4}\rceil\). Here is a direct check on the original common opposite frame. The maximum word score is \(W=\sum_i|X_i|\). Every word admitted at the threshold loses \(2\sum_{\mathrm{flips}}|X_i|\) relative to \(W\). Outside a rank \(O(e^{-cN\eta_N^2})\) event, \(|W-N\alpha_t|\le N\eta_N/2\), so the strict word is admitted. On this event, for fixed \(\tau>0\), every admitted word has at most
\[
                 \frac{N\eta_N}{\tau}+\#\{i:|X_i|\le\tau\}
\]
flips. The original slot laws make the mean proportion of the latter slots \(O(\tau)\). In each product piece the raw valuation is the minimum over its admitted scalar columns, so its saving relative to the strict word is at most twice this flip bound. The exceptional event costs at most \(h_N\) times its rank even where no word is admitted. Let \(N\to\infty\), then \(\tau\downarrow0\). This proves the claimed actual rates. The piecewise computation follows by refining the **one** common opposite frame on each slot: at fixed \(N\), discard boundary strips of the finitely many original word scores, then pass to fine meshes using primitive cuts and disjoint products. The asymptotic loss estimate concerns one aggregate event and a bound valid for every admitted word, not a union bound over words.

Choose two true shifts with \(b=1/10,9/10\). At 2 their strict products are nested in one direction, and at 3 in the other, since the paid positive and negative cut domains are nested. The strict ordinary meet therefore has normalized rates \((9/5,9/5)\). Restricting the strict meet by the two genuine retained strict cuts gives the same upper rates for the actual meet, by the deletion estimate; containment in the actual individual windows of the corresponding worst rates gives the lower rates.

For unit prices on all original words, \(G_N=97^N\). Each separate reading has strictly positive slack: log-sum for \(16,81\), using actual masses \(b,1-b\), pays twice its own weighted prime rate plus the binary entropy at \(b\). Equivalently, on words the product profile pays the genuine price pairing and \(N\) times the one-slot entropy by the same Jensen inequality. But twice the actual common leading weighted cost equals \((18/5)N\log6>N\log97\). This exceeds the Gram even with zero slack. The obstruction uses actual original supports and a bounded non-elementary conductor, not a failure of any simultaneous chart, a change of metric, or a counterexample to a balanced prime hypothesis.
