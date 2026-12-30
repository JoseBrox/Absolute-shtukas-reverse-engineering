# The origin-disc cost persists without an affine chart

Fix the actual many-pole test on the unchanged native Hermite actor. The rational marks are \(m_j=Kj\), \(1\le j\le M\), with \(K=5Q,\ M\ge2\), together with infinity; the evaluation point is \(i\), over \(\mathbf Q(i)\). In the [integral source PoleDiscs interface](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FibreHeight/Poles.lean#L11-L21), let the centre chart be arbitrary,
\[
        f(X)=\mathcal X(X)/\mathcal Y(X),\qquad f(0)=i,\quad
                       \mathcal Y(0)=1.
\]
We do not assume that \(\mathcal X,\mathcal Y\) or \(f\) are affine. Write \(\sigma_i\ge1\) for the reciprocal radius in that actual chart. Then, for an absolute constant \(C\),
\[
 \left|f'(0)\right|\ge K^M M,\qquad
             \log\sigma_i\ge (M-1)\log K+\log M-\log C .
\]

## Finite-place divisibility

The series \(f\) is integral formally at each Gaussian place since \(\mathcal Y(0)=1\). Its linear term \(a=f'(0)\) is nonzero: in the centre identity the numerator at its own mark is nonzero, the left side has order one in \(X\), and the right side contains \(f-i\) with order at least one.

For a marked rational pole \(m_j\), the actual identities forbid \(f(t)=m_j\) for every \(0<|t|_{\mathfrak p}<1\), even in an algebraic extension of the local completion. Indeed all integral series converge there, \(\mathcal Y(t)\) is a unit, and the identity at \(m_j\) would make its nonzero numerator times \(t\) vanish. Consequently **every positive Taylor coefficient of \(f\)** has valuation at least \(\operatorname{ord}_{\mathfrak p}(m_j-i)\). If one coefficient had larger absolute value than the constant of \(f-m_j\), choose an algebraic radius \(r<1\) sufficiently close to one that its scaled term still dominates the constant. Shrink the choice slightly to avoid a tie of dominant terms. The series in a variable scaled to that radius is restricted over a finite extension of the completion; one-variable Weierstrass preparation gives a positive-degree distinguished polynomial and a root of modulus at most one in an algebraic extension. The corresponding nonzero \(t\) has \(|t|_{\mathfrak p}\le r<1\), a contradiction. This uses the already supplied integral identities at an auxiliary local parameter, not a different field chart.

Thus the Gaussian least common multiple of the \(m_j-i\) divides \(a\). At primes dividing \(K\) none of those differences has positive valuation. At other primes the indices \(j\) in any valuation threshold \(k\) occupy one residue class modulo \(p^{\lceil k/e_{\mathfrak p}\rceil}\), because subtracting two differences gives \(K(j-j')\). The sum of the \(M\) valuations minus their maximum is bounded by the valuation of \((M-1)!\). Hence the product of the \(m_j-i\) divides their least common multiple times \((M-1)!\), and
\[
  |a|\ \ge\ \frac{\prod_{j=1}^M|Kj-i|}{(M-1)!}\ \ge\ K^M M.
\]

The same obstruction survives any auxiliary number-field extension for the usual single common reciprocal radius: divisibility of \(a\) by this Gaussian lcm holds at every extended prime, so \(a/h_i\) is a nonzero algebraic integer. Some complex embedding has modulus at least one by the norm. Use that embedding below (the centre can be \(i\) or \(-i\)). This does not claim branchwise or pointwise archimedean lower bounds on every embedding.

## The complex radius, including common zeros

All the source coordinate series and \(\chi\)-series converge in the open complex disc of radius \(1/\sigma_i\). At any common zero of the homogeneous coordinates, factor out their greatest common local vanishing order. The numerator and the product of the parameters have the **same homogeneous degree**, so this common factor cancels in each source identity to that degree. If the reduced projective value were one of the marked poles, its corresponding numerator would be nonzero while the parameter product vanished. The chart parameter is not zero at such a point because the centre is \(i\). This contradicts the identity. In particular infinity is omitted, so the ratio is holomorphic on the entire open disc, after removing any removable common zero.

On the unit disc \(g(w)=(f(w/\sigma_i)-K)/K\) omits \(0,1,\infty\) and satisfies \(g(0)=-1+i/K\). The Schwarz–Pick bound for the twice-punctured plane bounds \(|g'(0)|\) by an absolute \(C\), since the displayed initial values lie in one compact subset away from the punctures. Equivalently this follows from Montel normality and the derivative estimate at an interior finite value. Therefore \(\sigma_i\ge |a|/(CK)\), giving the asserted estimate.

## A matching actual disc system up to a universal factor

The lower bound in terms of the Gaussian least common multiple is sharp up to a universal multiplicative constant for the *centre radius*. For each finite mark \(w\) (including \(i\)), put
\[
  h_w=\operatorname{lcm}_{v\ne w,\ v\ \mathrm{finite}}(w-v),
  \qquad \delta_w=\min_{v\ne w,\ v\ \mathrm{finite}}|w-v|,
  \qquad \sigma_w=2|h_w|/\delta_w .
\]
Use the affine chart \((w+h_wX,1)\). At infinity take chart \((1,X)\), \(h_\infty=1\), and \(\sigma_\infty=4H\) with \(H=\max(1,\max_v|v|)\). With \(\ell_v\) the homogeneous vanishing parameter and \(u_v\) the nonzero coordinate at the mark, use
\[
               N_v=h_v u_v\!\!\prod_{t\ne v}\ell_t .
\]
These have the required degree and nonzero mark values. The actual source power-series identities have \(\chi_{v,v}=1\). On distinct finite marks \(w,v\), the ratio is
\[
 \chi_{v,w}=\frac{h_v}{w-v}X\left(1+\frac{h_w}{w-v}X\right)^{-1}.
\]
It is integral by the two least common multiples; at radius \(1/\sigma_w\) the geometric absolute coefficient sum is at most \(\sigma_v/\sigma_w\). For \(v=\infty,w\) finite it is \(X(w+h_wX)\), bounded by \((|w|+\delta_w/2)/\sigma_w\). For \(v\) finite, \(w=\infty\), it is \(h_vX^2/(1-vX)\), bounded by \(2|h_v|/\sigma_\infty^2\le\sigma_v/\sigma_\infty\). These satisfy the actual source whole-series bounds at every pair, not just the absence of Euclidean overlaps. The centre has \(\sigma_i=2|h_i|/\sqrt{K^2+1}\), comparable to the nonlinear lower bound \(|h_i|/(CK)\).

## Consequence for the displayed certificate

If the actual fibre \(y_M\), after ordinary conditional projection and division by \(M\), is to approach the same nonzero digit point, then \(\|y_M\|\) is at least \(M(\|y_i(V)\|-o(1))\). The [displayed uncharged source certificate](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FibreHeight/Limit.lean#L25-L33) includes \(\frac12\log\sigma_i\,\|y_M\|^2\). Its contribution after division by \(M\) grows at least on the order of \(M^2\log K\) for this fixed marked family, even when the centre chart is nonlinear. This supersedes the [affine-only cost check](native-or3-same-actor-hermite-evaluator.md) for this source interface. It is not a lower bound for intrinsic height, charged cancellations, arbitrary choices of nodes, or an approach with independently normalized place charts outside this integral interface. The direct charged upper is still open.

Two independent source and local-analytic checks. No Lean compilation.
