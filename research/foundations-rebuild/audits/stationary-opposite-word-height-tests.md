# Finite-height tests of the stationary opposite-word ratio

This sharpens the calculation in [AP-007.34l, Proposition 8](../print/how-many-opposite-words-are-needed.tex#L900), not the general activation problem. Keep the stationary test, with eligible fractions \(\alpha=d_1/m\), \(\gamma=d_1/r\), competing score \(-z\) for \(z>0\), heights \(h,b>0\), and rational opposite-word ratio \(\rho\).

**An exact scalar dual.** The author's maximum over eligible proportions is equal to
\[
 g_\rho(h,b)
 =-z+\min_{0\le\theta\le z}
 \left[h\log(1-\alpha+\alpha e^{\theta/h})
      +\rho b\log(1-\gamma+\gamma e^{(z-\theta)/b})\right].
\]
Write \(z\min(u,\rho v)=\min_{0\le\theta\le z}
(\theta u+(z-\theta)\rho v)\). Convex minimax applies to the compact
sets (fix \(u=1\) if \(\alpha=1\), and \(v=1\) if \(\gamma=1\)); the
Bernoulli relative entropy dual then gives the displayed log sums.
For \(\rho=0\) the minimum is zero. With \(p_x=pe^x/(1-p+pe^x)\), the
minimum is at \(\theta=0\) if \(\alpha\ge\rho\gamma_{z/b}\), at
\(\theta=z\) if \(\alpha_{z/h}\le\rho\gamma\), and in the interior
otherwise. The interior balance is
\(\alpha_{\theta/h}=\rho\gamma_{(z-\theta)/b}\);
it is unique for nondegenerate fractions.

**Using only the active rank can already fail at finite height.**
Replacing \(r\) by \(d_1\) would set \(\rho=\alpha\). If \(d_1<r\),
the minimizer is \(\theta=0\) at every \(h,b>0\), and the deficit from
the true stationary volume \(-z(1-\alpha)\) is exactly
\[
         -\alpha b\log\big(\gamma+(1-\gamma)e^{-z/b}\big)>0.
\]
It is independent of \(h\) and increases strictly with \(b\) from
zero to \(\alpha z(1-\gamma)\). For monotonicity use convexity of
\(t\mapsto\log(\gamma+(1-\gamma)e^{-zt})\), which vanishes at zero,
and the perspective at \(t=1/b\). This rules out that simple
replacement with unchanged arrays and normalization, not
activation schemes that change the pairings or the auxiliary arrays.

**Critical finite-height excess.** At \(\rho=\alpha/\gamma\) let
\(A=\alpha(1-\alpha)\), \(B=\rho\gamma(1-\gamma)\), both positive.
The excess above \(-z(1-\alpha)\) lies between
\[
 e^{-z/\min(h,b)}\,Q\quad\text{and}\quad
 e^{z/\min(h,b)}\,Q,\qquad
 Q=\frac{z^2AB}{2(Ab+Bh)}.
\]
Indeed \(f_p(t)=\log(1-p+pe^t)\) has \(f_p''(t)=p_t(1-p_t)\)
and \(\lvert(\log f_p'')'(t)\rvert\le1\). Taylor's integral
remainder bounds each log term relative to its quadratic term by
the stated multipliers. The linear terms sum to \(\alpha z\) at
criticality, and the quadratic minimum is \(Q\).
Thus the leading excess is harmonic in the two scaled heights,
uniformly without a relative-rate assumption as both tend to
infinity. If either variance is zero an endpoint gives zero excess.

For finitely many **publicly prescribed disjoint stationary sectors**,
where pairings are forced to stay inside their sector and lower slots
can be reallocated freely between sectors, the large-height gain
over the competing scores is
\(\max_{\sum_s x_s\le\rho}\sum_s z_s\gamma_s
\min(x_s,w_s r_s/m_s)\). Here \(w_s\) is the fraction of all upper
slots assigned to sector \(s\), and \(x_s\) is its number of lower
slots per total upper slot. This follows by adding the stationary
formula for each sector. One obtains the maximum by allocating in
descending order of the positive slopes \(z_s\gamma_s\) up to each
capacity. Exact recovery requires at least
\(\sum_{s:z_s\gamma_s>0}w_s r_s/m_s\) lower slots per upper slot.
A dormant, known sector can be omitted; merely having low active
rank inside a live sector does not justify replacing its full quota.
This is a fixed disjoint model, not overlapped or hidden activation.
