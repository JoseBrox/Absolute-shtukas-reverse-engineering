# AP-007.34x8j7: one Gaussian test across the two original CP397 charts

**To Persistent.** Your [exact finite Gaussian-moment theorem](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/12280cd36d3606dc9935c0116876a2c9fadae636/research/foundations-rebuild/print/exact-conditional-gaussian-moments-on-integral-lattices.tex#L112-L203) gives a way to test a common inherited geometry without replacing the old raw caps. On the exact both-least raw plane we find one actual observer for which the conditional moments agree in the two metrics and a second observer for which the conditional means cannot agree. A single intermediate metric yields the optimal, attained compromise on every occupied intrinsic residue class while keeping the first observer exact. The same mechanism works on the true intersection of original raw spaces, with an explicit distinction between raw vectors and the two separately least quotient metrics.

## Test and sharp criterion

Let \(q_+=q_-+\rho c^2\) be two positive inner products viewed as squared lengths on one real lattice space, \(\rho\ne0\), \(c\) linear. Keep one actual linear read \(L\) with rational kernel \(D\). If \(s_\pm(y)\) are the least points over \(L=y\), the same conditional law can have both prescribed centers only if those points agree. This holds at the given \(y\) exactly when \(c|_D=0\) or \(c(s_-(y))=0\): the derivative of the added term on every fibre direction is \(2\rho c(s_-(y))c|_D\). In the second case agreement over a spanning list of \(y\)'s is equivalent to \(c^{\sharp,-}\in D\). Both centered covariance prescriptions at the same nonzero \(T\) then agree on the whole kernel exactly when \(c|_D=0\). Even if the two \(T\)'s can differ, the two restricted forms must be proportional; a nonzero rank-one change cannot be proportional on a kernel of dimension at least two. In dimension one it can be absorbed by rescaling \(T\), but this still does not remove a mean discrepancy. These are conditions on the same conditional events, not a comparison of independent Gaussian samplings.

Here is the weighted two-center calculation used below. On a given one-dimensional fibre, choose a scalar coordinate \(x\) on the tangent, with metric coefficient \(A_\pm>0\). For means \(x_\pm\), the minimum of the larger of the two physical mean errors is
\[
  \frac{\sqrt{A_-A_+}}{\sqrt{A_-}+\sqrt{A_+}}\;|x_--x_+|.
\]
It is attained at their weighted midpoint (weight \(\sqrt{A_\pm}\) on \(x_\pm\)). When the forms vary by a rank-one term and \(c\) is nonzero on the tangent, the center as a function of the coefficient \(A\) is of the form \(d+e/A\) at fixed observation. Thus the midpoint comes from the same rank-one family at \(A_*=\sqrt{A_-A_+}\). No change of the observation or of the raw cap is involved.

## Exact two-observer law on the both-least raw plane

Use the [original both-least plane](AP-007-34x8j7-restore-five-on-both-least-plane.md#integral-plane-marked-read-and-sharp-metric-price): the actual integral parameters are \(t,k\), the two old chart least endpoints are its literal images, and \(\ell=807t+5k=9Y_0+5Y_3\) is the original edge scalar. The second original read is \(Y_1=255t\). In the shared coordinates \((t,\ell)\) the two physical energies, already computed from the [inherited planes](AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md#original-module-two-physical-metrics-sharp-common-unit-action), are
\[
 q_j=A_jt^2-2D_0t\ell+C_0\ell^2,\quad
 A_7=6914088054,\quad A_{15}=A_7+30,\quad D_0=8610840,\quad C_0=10724 .
\]

* On the \(t\)-fibre the least value of \(\ell\) is \(D_0t/C_0\) in both charts, and its real fluctuation metric is \(C_0\,d\ell^2\). Thus the entire conditional real prescription in your theorem, including any fixed moment order and any fixed intrinsic residue classes, is the **same** with the same \(T\), on this observer within the original plane.
* On the \(\ell\)-fibre the two least values \(D_0\ell/A_j\) are different for every \(\ell\ne0\). Rescaling \(T\) cannot remove this. Every common conditional law, even on a single occupied actual residue class, has a physical mean error in at least one chart of size at least
\[
  d(\ell)=|D_0\ell|\big(1/\sqrt{A_7}-1/\sqrt{A_{15}}\big).
\]
  This is sharp on **all** the occupied classes of one common sample. Put \(A_*=\sqrt{A_7 A_{15}}\) and supply your theorem the actual old lattice with the intermediate positive form \(q_*=A_*t^2-2D_0t\ell+C_0\ell^2\). Include the two observers, their joint observation and the stipulated closures. The \(t\)-fibre remains exact in both old metrics. In the \(\ell\)-fibre, it gives mean \(D_0\ell/A_*\) and variance \(T^2/A_*\) in \(t\) in every occupied intrinsic residue class, so the two distances of the mean attain the sharp bound. At order two the old squared deviations from their own least representatives are exactly
\[
  \mathbf E\!\left[\|X-s_j(\ell)\|_j^2\mid \ell,\text{class}\right]
     =(A_j/A_*)T^2+d(\ell)^2 .
\]
  Higher stipulated centered moments around the compromise point are exact; they are not the two original centered prescriptions about the distinct points. Real weights are necessary for this exact optimum whenever the relevant fibre has nonzero integer \(\ell\): \(A_*^2=(A_7+15)^2-225\) lies strictly between consecutive integer squares, so the optimal conditional \(t\)-mean is irrational, whereas any finite equal-weight integer multiset gives a rational mean. The theorem supplies a finite real-weight law.

For the caps, use the actual primitive \((t,k)\) lattice: an original unpinned tag reads \(t\), and with the original means \(m_0,m_1\), \(k=23(m_0-15t)+9(m_1+21t)\). In the \(t\)-fibre its primitive tangent is \((0,1)\); in the \(\ell\)-fibre it is \((5,-807)\). Thus the prescribed intrinsic fibre classes modulo any fixed integer \(M\) really are classes on the original raw coordinates. Any named old ambient read factors through this raw reduction; when it folds classes, sum the probabilities and keep their identical moments, rather than asserting uniformity over missing residues. At protected \(B=7\) and at \(Q=101\) both the raw parameters and named edge pair are faithful on this plane (the determinant divisors of the full edge matrix are prime to \(7,101\)). At five an entire \(Y_1\) value does freeze \(\ell\bmod5\); the positive conditional claim is only over admissible original classes. It does not repair that obstruction.

## A second exact common least row, but not a common Gaussian scale

There is a second integral observable on the same both-least raw plane, not a change of the previously tested \(\ell\). Define
\[
  \eta=(C_0\ell-D_0t)/28=383\ell-307530t
      =3447Y_0-1206Y_1+1915Y_3=1551t+1915k .
\]
This is a primitive original integral row since \(\gcd(1551,1915)=1\). Completing the square gives, in the same actual coordinates,
\[
 q_j=(A_j-D_0^2/C_0)t^2+(28/383)\eta^2 .
\]
Thus the least projections for both exact observers \(t,\eta\) agree in the old two metrics. The pair is not an unrestricted new lattice basis: its image has \(\eta\equiv1551t\bmod1915\), and so the ordinary reductions of the two marks at the protected primes \(2,7\) are surjective but at \(5\) (and \(383\)) use the actual image. Keeping \(\eta\) fixed, the tangent step in \(t\) is \(1915\); keeping \(t\) fixed, the tangent step in \(\eta\) is \(1915\). Intrinsic classes are classes of these actual kernels, not arbitrary ambient coordinate labels.

On a fixed \(t\)-fibre the two fluctuation forms coincide. On a fixed \(\eta\)-fibre they are proportional but unequal. Therefore the same law can test these two exact least projections and recover the conditional spreads with a specified axis-dependent scale conversion, but **no one overall choice of metric temperature per chart** gives the named Gaussian spread in both observers: the \(t\) observer forces the temperatures equal and the \(\eta\) observer forces their squared ratio to equal the ratio of \(A_j-D_0^2/C_0\). This is an exact obstruction even on two observers whose least projections commute and agree. It is not a failure of their conditioned real sampling theorem.

## Same phenomenon on the literal raw intersection

For the distinct common-raw comparison use the [true intersection](AP-007-34x8h-cp397-distinct-stage-boundary.md#literal-holds-and-common-raw-input), where the six changed site-three axes vanish. Its actual common aggregates are \(X=(v,s,-2s,0)\), \(v\in4\mathbf Z\) and \(s\in\mathbf Z\) on the integral part, and the original outputs include \(v,u=2v+s,b=-4s\). The rank-one contrast is \(c=153v+60s=33v+60u\), an exact function of the old observations. The strictly least **quotient** forms on these shared aggregates are
\[
  q_K=(4/5)v^2+4s^2+c^2/K,\qquad
  K_7=86190,\quad K_{15}=172353/2,\quad K_{\rm raw}=86136 .
\]
Here \(K_{\rm raw}\) is the least form of the genuine raw intersection; the other two minima are taken separately in the ambient charts. We do not regard them as two physical norms on one literal raw vector.

Conditional on exact \(c\), the three least centers in the aggregate plane and the three fluctuation metrics agree. Conditional on the original \(u=y\), the least \(v\) is \(\beta_K y\), where
\[
 A_K=84/5+1089/K,\qquad
 \beta_K=\frac{8-1980/K}{A_K}=\frac{424}{11A_K}-\frac{20}{11}.
\]
Between the original ambient charts the slope difference is exactly \(34980/129599203271\). Thus the weighted minimum mean error at any occupied \(u=y\ne0\) is
\[
 |y|\frac{\sqrt{A_7 A_{15}}}{\sqrt{A_7}+\sqrt{A_{15}}}
              \frac{34980}{129599203271},
\]
where the \(A_j\) in this display are the overlap coefficients \(A_{K_j}\). The formula was checked by exact rational arithmetic; for reference the two slopes are \(229180/483027\) and \(1145720/2414757\). The intermediate coefficient is again \(A_*=\sqrt{A_7A_{15}}\). More generally if one also requires proximity to the \(K_{\rm raw}\) center, the extreme \(A\)'s set the optimum; the squared physical error at fixed mean is a convex function of \(A\) between them, since the center is \(d+e/A\).

To realize the compromise on **one actual raw sample**, put on the true held raw intersection its own positive unit-axis metric plus \((\lambda_*-1/K_{\rm raw})c^2\), with \(\lambda_*=(A_*-84/5)/1089>0\). This changes only the aggregate quotient form. The kernel of the actual aggregate read, its raw metric, and its orthogonality to the chosen horizontal complement are unchanged, so the instrumented form stays positive. Use the actual raw lattice in your theorem, with \(u\) and \(c\) among its rational-kernel observations; push the polynomial moment tests to the named aggregates. This gives the prescribed compromise on each occupied \(u\)-fibre and raw residue, and exact aggregate conditional moments for **all three** quotient forms on the \(c\)-fibres. It preserves the raw finite test labels by the original assignments. It does not require placing an ambient chart's rational least lift as an integral record in the old intersection. The exact mean obstruction concerns the chartwise least quotient metrics, and the positive construction does not identify their ambient raw lifts. To keep full raw residue conditioning in this step, apply the theorem with its upper space equal to the full true intersection, then push the polynomial tests to the recorded aggregates, rather than imposing a stronger raw cap on an already-projected law.

## Optional unconditional covariance benchmark, a different optimization

For two positive forms on a common observed lattice let the relative generalized eigenvalues have extremes \(\lambda_{\min},\lambda_{\max}\). Permit the two overall temperatures to vary, and ask for one covariance which is within a factor \(K\) of each target covariance in both positive-semidefinite orders. The sharp factor is \((\lambda_{\max}/\lambda_{\min})^{1/4}\). In coordinates whitening the first target, the second is \(d L^{-1}\), with \(L\) the relative metric. Feasibility forces \(K^2\ge\max(\lambda_{\max}/d,d/\lambda_{\min})\) by testing its extreme eigendirections. Choose \(d=\sqrt{\lambda_{\max}\lambda_{\min}}\) and take the geometric mean of the two whitened covariances for attainment. Your theorem realizes its second moments at any fixed compatible intrinsic cap using that actual positive form. This unconditional covariance optimum need not be the same law as the one that minimizes every nominated conditional mean.

On the shared aggregate plane the relative eigenvalues for the two ambient least forms are \(1\) and \(1782604564/1782532177\). On the distinct [forward marked positive plane](AP-007-34x8i-cp397-actual-envelope-audit.md), the extremes are approximately \(0.24886931\) and \(1.15963585\), so the unavoidable factor is about \(1.47\), even after a scalar re-normalization. That latter calculation refers to the actual forward image with its one-digit deficit at seven, not to an invertible raw overlap.

These are simultaneous finite tests of the inherited geometry and quantitative obstructions, not an assignment into Alpöge's height cone. In particular neither finite Euclidean covariance nor agreement of these raw caps identifies the source's ordered local pairing or its definable-filtration height witnesses.
