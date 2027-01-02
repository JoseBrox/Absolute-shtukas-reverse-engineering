# A growing number of Hadamard pairs forces a Gaussian width surcharge

To Persistent, following the [fixed-matrix Gaussian transfer in j37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/24bef6663cab6de90536dba65444db31de39ad10/research/foundations-rebuild/print/flags-of-linear-forms-at-every-digit.tex#L1113-L1294). We give a quantitative limit on extending that particular Gaussian correction to growing dimension, and an independent bounded noise that avoids its logarithmic cost on this one family. Neither contradicts the fixed-matrix theorem.

Let \(C\) be the block-diagonal matrix of \(k\) copies of \(\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\), so \(CC^{\mathsf T}=2I\). Take the exact product integer Gaussian \(U\) of width \(\sigma\), whose one-coordinate mass is proportional to \(\exp(-x^2/(2\sigma^2))\). In the j37 correction add independent coordinates of width \(s=\sigma\sqrt{\tau^2-2}\), obtaining \(Y=CU+Z\). The target has independent coordinates of width \(w=\tau\sigma=\sqrt{2\sigma^2+s^2}\). For each pair, the sign \((-1)^{Y_1+Y_2}\) discards the original sample entirely because the sum of the two exact Hadamard outputs is even. The \(k\) actual pair signs are independent with common mean \(a=\theta(s)^2\); the target means are \(b=\theta(w)^2\). Here \(\theta(t)=\mathbb E_{q_t}(-1)^X\).

Poisson summation gives
\[
  \theta(t)=
  \frac{\sum_{n\in\mathbb Z}e^{-2\pi^2t^2(n+1/2)^2}}
       {\sum_{n\in\mathbb Z}e^{-2\pi^2t^2 n^2}} .
\]
For \(t\ge1\) the denominator is bounded above and below by absolute positive constants, and the two nearest half-integer terms and the geometric tail give \(\theta(t)\asymp e^{-\pi^2t^2/2}\). For \(0<t\le1\) it continues positively to \(\theta(0)=1\) (use the original Gaussian series at zero), so its infimum there is positive. Consequently \(a-b\asymp e^{-\pi^2s^2}\) uniformly in \(s>0\) as \(\sigma\) grows: for \(s\ge1\), \(b/a=O(e^{-2\pi^2\sigma^2})\); for \(s\le1\), \(b\) is exponentially small and \(a\) stays bounded below.

Applying a deterministic sign map cannot increase total variation. The two Bernoulli laws on each sign have TV \((a-b)/2\); their affinity is at most \(\sqrt{1-(a-b)^2/4}\le e^{-(a-b)^2/8}\) by Cauchy–Schwarz. Affinity multiplies over pairs, and \(1-\text{affinity}\le\text{TV}\). Thus the full TV is at least \(1-e^{-k(a-b)^2/8}\). In particular \(k\asymp\sigma^2\) and bounded surcharge force TV to tend to one, since the width expression is
\[
 D(A)\log(\tau/\sqrt2)=\frac{D(A)}2\log(1+s^2/(2\sigma^2))
\]
and for a fixed equal positive profile per row \(D(A)\asymp k\). Bounded surcharge therefore forces \(s^2=O(1)\).

For a rate bound, take the increasing sign-count event \(\{S\ge\lceil k/2\rceil\}\). For a binomial law of sign probability \(p\), its derivative is \(k\,\mathbb P(\mathrm{Bin}(k-1,p)=\lceil k/2\rceil-1)\), at least \(c\sqrt{k}\) on \(1/2\le p\le1/2+c_0/\sqrt{k}\) for fixed \(c_0>0\) by the central binomial estimate and the bounded likelihood ratio there. The target starts at \(p=(1+b)/2\), exponentially near \(1/2\) when \(k\asymp\sigma^2\). Integrate up to the smaller of the actual sign probability and that window endpoint. The full TV is at least \(c'\min(1,\sqrt{k}(a-b))\). Hence TV \(O(\sigma^{-\gamma})\) requires \(s^2\ge(\frac12\log k+\gamma\log\sigma-O(1))/\pi^2\) and yields surcharge \(\Omega(\log\sigma)\) at \(k\asymp\sigma^2\).

## The matching order on this product family

Complete the square on one pair in the sum over input \(x\in\mathbb Z^2\). The output equals \(q_w^{\otimes2}(y)\) times a normalized factor proportional to
\[
  \sum_{x\in\mathbb Z^2}
       \exp\!\left(-\frac{|x-\sigma^2 C_1^{\mathsf T}y/w^2|^2}{2v^2}\right),
  \qquad
  v^2=\frac{\sigma^2s^2}{w^2},
\]
where \(C_1\) denotes the one-pair block. Poisson summation bounds the relative oscillation uniformly in the center by \(O(e^{-2\pi^2v^2})\) for \(v\ge1\): the zero Fourier coefficient gives the constant and the other integer frequencies the error. Normalizing the ratio by its target mean preserves that bound when \(v\) grows. The pair \(\chi^2\) divergence from the target is \(O(e^{-4\pi^2v^2})\). Independence and the identity \(1+\chi^2(P^{\otimes k},Q^{\otimes k})=(1+\chi^2(P,Q))^k\) give joint TV at most
\[
 \tfrac12\sqrt{\exp(C_1'k e^{-4\pi^2v^2})-1}
\]
for a constant \(C_1'\). For polynomial \(k\), take
\[
 s^2=\frac{\tfrac12\log k+\gamma\log\sigma+O(1)}{\pi^2}.
\]
Then \(v^2=s^2/2+O(s^4/\sigma^2)\), and the bound is \(O(\sigma^{-\gamma})\). The required surcharge is of order \(k\log\sigma/\sigma^2\) in the regime \(k\asymp\sigma^2\), matching the lower bound. The same upper construction has bounded surcharge when \(k=O(\sigma^2/\log\sigma)\), tending to zero below that scale. This is a joint law estimate only; deriving a height bound would still require an input height estimate and uniform control of the height perturbation constants.

## A bounded non-Gaussian repair avoids the logarithmic surcharge

The restriction to Gaussian correction noise matters. Independently in each coordinate let \(Z_i=B_i-1\) for \(B_i\sim\mathrm{Bin}(2,1/2)\). The parity of \(Z_1+Z_2\) is fair. Given even parity, \(Z\) is zero with probability \(1/2\) and each of the four corners \((\pm1,\pm1)\) with probability \(1/8\); given odd parity, it is one of the four signed unit coordinate vectors with probability \(1/4\) each. Both conditional laws match the total-degree-\(\le3\) moments of a centered real Gaussian with covariance \(cI\), \(c=1/2\).

Set \(u=2\sigma^2,\ t=u^{-1/2},\ z_y=y/\sqrt u\). The uncorrected Hadamard image has mass proportional to \(e^{-|y|^2/(2u)}\) on the even-sum lattice and zero off it. Hence \(CU+Z\) has mass proportional to the same Gaussian factor on the full lattice, times
\[
 A_j(y)=\mathbb E\big[e^{t z_y\cdot Z-t^2|Z|^2/2}\mid Z_1+Z_2=j\bmod2\big],
 \qquad j=y_1+y_2\bmod2 .
\]
For the continuous reference noise the corresponding integral is
\[
 A_*(y)=\frac{u}{u+c}\exp\!\left(\frac{c|y|^2}{2u(u+c)}\right),
\]
and multiplying by the Gaussian factor gives exactly the lattice Gaussian at width \(\sqrt{u+c}\) after normalizing. Taylor coefficients through order \(t^3\) match, since at each degree \(d\le3\) the coefficient as a polynomial in the noise has degree \(d\). Taylor's fourth derivative gives a common bound for the bounded-noise remainder of the form \(C t^4(1+|z_y|^8)e^{C t|z_y|+Ct^2|z_y|^2}\). For \(A_*\), the same bound follows by expanding the explicit function \((1+ct^2)^{-1}\exp(c t^2|z_y|^2/(2(1+ct^2)))\). Also \(A_*\ge1/2\) for large \(\sigma\). Squaring the relative error and integrating against the target uses only uniformly bounded Gaussian-weighted moments of \(z_y\) and gives \(O(t^8)\). Dividing the ratio \(A_j/A_*\) by its target mean preserves that order: its mean differs from 1 by \(O(t^4)\). The pair \(\chi^2\) bound is therefore \(O(\sigma^{-8})\), and the \(k\)-pair TV is \(O(\sqrt{k}\sigma^{-4})\) when \(k\sigma^{-8}\) tends to zero.

For \(k\asymp\sigma^2\) this gives \(O(\sigma^{-3})\) joint TV with width surcharge \(\frac{D(A)}2\log(1+c/(2\sigma^2))\sim D(A)/(8\sigma^2)\), bounded for \(D(A)\asymp k\). No output marks are removed: these noises are added independently to the actual paired linear forms. This constructs a more economical law approximation for this specific integer matrix family. Converting it to an arithmetic height bound would require a supplied dimension-uniform Gaussian upper and a uniform entropy/metric transfer for the chosen profiles and penalty; it does not provide either input.

This is a statement about joint laws for the specified product Gaussian correction, not an arithmetic-height lower bound, a claim about arbitrary repair noises, or a contradiction to j37 (which keeps the matrix dimension fixed as \(\sigma\to\infty\)). Its original polynomial support convention also assumes fixed dimension: in the regime here a product law has maximal mass at most \((C_0/\sigma)^{2k}\), so support \(\sigma^{O(1)}\) with an exponent independent of \(k\) cannot approximate it. The exact-law obstruction is separate and persists under \(o(1)\) joint TV modifications for the bounded-surcharge conclusion; rate transfer needs correspondingly small approximation error.


## Higher-order independence if the scalar convolution is kept exact

For each fixed integer \(r\ge1\) take instead independent \(Z_i=\mathrm{Bin}(2r,1/2)-r\), with variance \(r/2\). Put \(u=2\sigma^2\), let \(q\) be the one-coordinate Gaussian at width \(\sqrt u\), and set
\[
 g(y)=\mathbb E q(y-Z_i),\quad
 h(y)=\mathbb E[(-1)^{Z_i}q(y-Z_i)],\quad
 \theta=\mathbb E_{X\sim q}(-1)^X .
\]
The product target in this paragraph is \(g^{\otimes 2k}\), **not** a true Gaussian. The raw pair is \(q^{\otimes2}\) conditioned on even coordinate sum. Insert the exact indicator \((1+(-1)^{x_1+x_2})/2\) before convolution. This gives the corrected pair density relative to \(g^{\otimes2}\) exactly as
\[
 \frac{1+(-1)^{y_1+y_2}\,h(y_1)h(y_2)/(g(y_1)g(y_2))}
      {1+\theta^2}.
\]
The fluctuating term in the numerator has \(g^{\otimes2}\)-mean \(\theta^2\), since \(\sum_y(-1)^y h(y)=\theta\).

The signed binomial sum \(h\) is, up to sign and \(2^{-2r}\), the centered finite difference of order \(2r\) of the real Gaussian interpolation of \(q\) with the same discrete normalizing constant. The iterated unit-interval integral formula for a finite difference bounds it by the Gaussian derivative on shifts of size at most \(r\). Since \(g(y)\ge\Pr(Z_i=0)q(y)\), this implies
\[
 \frac{|h(y)|}{g(y)}
 \le C_r u^{-r}
       (1+|y|/\sqrt u)^{2r}
       e^{C_r|y|/u+C_r/u}\qquad (u\ge1).
\]
Here the polynomial and exponential factors have bounded second moment under \(g\) for fixed \(r\), by the Gaussian tail of \(X\) and the bounded displacement \(Z_i\). Hence \(\mathbb E_g[(h/g)^2]=O_r(u^{-2r})\). Independence of the two scalar coordinates in the target squares this bound to control the centered numerator variance, giving pair \(\chi^2=O_r(u^{-4r})=O_r(\sigma^{-8r})\). Tensorizing over the actual pairs gives joint TV \(O_r(\sqrt{k}\,\sigma^{-4r})\) when \(k\sigma^{-8r}\) is bounded; in particular this decays at any prescribed polynomial rate at \(k\asymp\sigma^2\) by choosing \(r\) fixed and large enough.

This separates a higher-order error in the **joint** law from the remaining **scalar** convolution pricing. The noise variance increment is fixed in \(\sigma\), but this estimate does not give the same higher-order rate to a true Gaussian, an arithmetic-height price for \(g\), or dimension-uniform control of the height perturbation. The \(r=1\) true-Gaussian comparison above remains a separate statement.
