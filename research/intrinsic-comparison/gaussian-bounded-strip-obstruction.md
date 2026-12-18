# A quantitative obstruction to exhausting a bounded Gaussian rectangle

The [countable matched strips](gaussian-countable-cut-inverse-system.md) go to infinity. They cannot be replaced by exhaustion of a fixed rectangle with nonempty interior inside that active-visible class. In fact one finite tensor grid in **each** such rectangle has an explicit lower bound on the maximum mixed-rank defect. The proof has two distinct hypotheses: sum-blind active-visible control gives analytic rigidity, and a one-sided window or an independent held-out hypothesis supplies a uniform defect. Merely fixing the physical projectors does not give either conclusion for an arbitrary phase which reads the physical sums.

## 1. Scope and an absolute ordinary witness

Use the same source $X$ and two target readings $Y$, same physical $S_{13},S_{24},D_{13},D_{24}$, and same auxiliary Gaussian ranks as in the countable strips. Target gauges fix all physical projectors and parity multiplicities literally, and retain intrinsic chart tests by conjugacy. They can read contrasts, ordinary private labels and a selector, but do not read either physical sum $S_{13},S_{24}$. The inactive maps preserve the product law and reindex as in the preceding proofs. The private visible mark can be transported. In particular this includes the countable construction, its finite gauge truncations in their true Gaussian limit, and selector mixtures. All CDFs below are normalized **ordinary mixed ranks** of those Gaussian limits.

For the following uniform witness it suffices to assume the visible/private permutation is off for every active contrast whenever
$$
             -220<z=2Z<-180,\qquad |h|=|H_e/\epsilon|\le8 .
                                                               \tag{1}
$$
For example all compact positive-forward windows with inverse visible mark $|z|\le8$, and arbitrary four-box patches supported past the fixed far threshold 1000, have (1). This includes filling the old *positive* held-out gap by more positive-forward windows. No restriction on private selectors at the positive counterpart of (1) is needed. The private main $B$ phase has the same bound as before: after inactive reindexing, conditional on the ordinary exterior and packet rank, the expected absolute maximum of active shifts is at most $\sigma'\sqrt{32}$; either previous $B$ mode satisfies this uniformly. This ensures the baseline mean-error estimate below, and is not a consequence of sum-blindness alone.

Write the low-minus-high lower-cut gap
$$
       D(x,y)=\Pr_\ell(X\le x,Y\le y)-\Pr_h(X\le x,Y\le y).
$$
Then the **negative** ordinary cut has an absolute defect:
$$
        D(-345,-1000)<-q/10,\qquad
        q=\Pr(N(0,5/2)>1000)>\tfrac14 e^{-200401}.            \tag{2}
$$
To prove it, condition on $Y=y\in[-1001,-1000]$. Before the visible/private edit the ordinary regression centers of $X$ are $m_\ell(y)=.8p\,y$ and $m_h(y)=(.4p+.2)y$. The mean absolute errors from these centers are $<5.6$, including both the bounded-expectation private quantile oscillation and the centered Gaussian exterior, uniformly in the two options for the $B$ phase. This is the same calculation as in the positive-window proof, and does not require symmetry of that phase. Now $m_\ell(y)>-1001/3$ and $m_h(y)<-360$. Hence Markov gives
$$
 \Pr_\ell(X\le-345\mid Y=y)-\Pr_h(X\le-345\mid Y=y)
 < -1+\frac{5.6}{34/3}+\frac{5.6}{15}<-.13 .
$$
The conditional good event $|Z-y/10|\le9.5,\ |h|\le8$ forces (1), since $\mathbb E[Z\mid Y=y]=y/10$ and $\operatorname{Var}(Z\mid Y)\le1/4$. It fails with probability $<1/361+1/4096<.004$, by conditional Chebyshev and the standard Gaussian tail bound for the old hidden rank. On the good event the visible/private edit has no effect on the conditional quantile: it is off for **all** active contrast values at those old labels. Each conditional probability thus changes by at most $.004$, regardless of selectors elsewhere. The rest of the lower tail $Y<-1001$ has mass $<.01 q$ by a unit shift of the Gaussian density. Integrating gives $D(-345,-1000)<-(.13-.008)(.99)q+.01q<-q/10$. The lower bound on $q$ follows by the unit interval $[1000,1001]$. In particular $d_*:=e^{-200401}/40$ is a uniform absolute witness. If working instead in any other class with a proven uniform held-out defect, replace $(-345,-1000)$ and $d_*$ by that witness in what follows. Without such a witness only the analytic necessity in §2 follows.

## 2. Sum-blindness forces a bivariate analytic mixed rank

Set $S=(S_{13},S_{24})$, comprising two independent standard Gaussians. Under each reading, the physical sum part of the score pair is
$$
 L_\ell S=\frac1{\sqrt2}
   \begin{pmatrix}p+1&p\\1&3/2\end{pmatrix}S,\qquad
 L_h S=\frac1{\sqrt2}
   \begin{pmatrix}p+1&p\\3/2&1\end{pmatrix}S .
$$
The rest of $(X,Y)$ is independent of $S$: the active quantile and its context are sum-blind, and the conditional antithetic packet marginal is independent of the sums. Adding back the linear score translation from $S$ does not change a conditional quantile's other dependence. This factorization holds separately for selector copies, and the selector is independent of $S$, so it survives mixtures. The determinants are $(p+3)/4$ and $(2-p)/4$, and the Frobenius norms are $<7/4$ (use $p<5/12$). Thus the smaller singular value of either matrix is $> (19/48)/(7/4)=19/84>1/5$. With $\sigma=1/5$, both score pairs consequently have the distributional decomposition
$$
             (X,Y)\ \overset{\rm law}= \ (U,V)+N(0,\sigma^2 I_2),
                                                               \tag{3}
$$
where the last summand is independent. Indeed subtract $\sigma^2 I_2$ from the covariance of $L_t S$, split into two independent centered Gaussian laws, and absorb the remainder in $(U,V)$. This is a statement about the score law; no new physical identifications or chart operations are made.

Let $\Phi_\sigma$ be the centered one-dimensional normal CDF of standard deviation $\sigma$, analytically continued. Along a horizontal line in the complex plane, integrating its density from $-\infty+i\,\Im z$ gives
$$
              |\Phi_\sigma(z-r)|\le e^{(\Im z)^2/(2\sigma^2)}
              \qquad(r\in\mathbb R).
$$
The expectation in (3) of the product $\Phi_\sigma(z-U)\Phi_\sigma(w-V)$ therefore extends holomorphically (the bound is uniform on compact sets), and the mixed-rank gap satisfies
$$
               |D(z,w)|\le 2 e^{((\Im z)^2+(\Im w)^2)/(2\sigma^2)} .
                                                               \tag{4}
$$
In particular if the ordinary mixed ranks agree on a dense subset of a rectangle of nonempty interior, continuity gives equality there, and successive one-variable analytic uniqueness gives equality on all of $\mathbb R^2$. Thus even **without** (1), bounded open-strip agreement in this class requires full ordinary joint-law equality; the property is not local. With (2) it is impossible. This logic concerns untagged mixed ranks and leaves the distinct physical marks where they were. The literal active-contrast obstruction in the countable note is a separate, stronger marked-law test.

## 3. A finite quantitative bounded-rectangle obstruction

Take $K=[a,b]\times[c,d]$ with $a<b,\ c<d$, and let $(x_*,y_*)$ denote the fixed witness, here $(-345,-1000)$. Define
$$
 \begin{gathered}
 R_x=\max(1,|x_*-a|,|x_*-b|),\quad
 R_y=\max(1,|y_*-c|,|y_*-d|),\\
 A_x=2eR_x/(b-a),\quad A_y=2eR_y/(d-c),\qquad
 B=\max(1,\sqrt e\,R_x/\sigma,\,A_x\sqrt e\,R_y/\sigma).
 \end{gathered}
$$
Choose an integer $m\ge1$ with
$$
        m+1\ge \max(4B^2,\,\log_2(8/d_*)).
$$
Use the $(m+1)\times(m+1)$ equally spaced tensor grid $\Gamma_m\subset K$. Then **every** phase in the class, and every selector mixture, satisfies
$$
       \max_{(x,y)\in\Gamma_m}|D(x,y)|
                        \ \ge\ \frac{d_*}{2(A_xA_y)^m}>0 .
                                                               \tag{5}
$$
Here the count of grid entries has no significance as a count of mathematical results. The large exponent in (5) is only a guaranteed bound, not optimal.

For the proof, (4) and one-variable Cauchy estimates with radius $\sigma\sqrt{k}$ give, on the real plane,
$$
 \frac{|\partial_x^k D|}{k!},\ \frac{|\partial_y^k D|}{k!}
              \le 2\left(\frac{\sqrt e}{\sigma\sqrt k}\right)^k .
$$
At the witness coordinate, interpolation from the $x$ grid has Lebesgue factor at most
$$
 \sum_{i=0}^m\frac{(R_x m/(b-a))^m}{i!(m-i)!}
          =\frac{(2R_xm/(b-a))^m}{m!}\le A_x^m ,
$$
and similarly in $y$. The one-dimensional real interpolation error at $x_*$ is bounded by $2(\sqrt e R_x/(\sigma\sqrt{m+1}))^{m+1}$, and similarly at $y_*$. This also applies outside the interpolation interval using the derivative bound on its convex hull with the evaluation point. Performing the $x$ interpolation first and the $y$ interpolation second yields
$$
 |D(x_*,y_*)|
 \le (A_x A_y)^m \max_{\Gamma_m}|D|
      + 4\left(B/\sqrt{m+1}\right)^{m+1}
 \le (A_x A_y)^m\max_{\Gamma_m}|D| + d_*/2.
$$
The witness gives (5).

For the upper-tail normalized gap of the countable proof, the source marginals agree and $|D(x,y)|=q(y)|\Delta(x,y)|$ with $q(y)=\Pr(N(0,5/2)>y)$. On $K$ this factor is bounded above by $q(c)$ and below by $q(d)>0$. The same obstruction in normalized units is (5) divided by $q(c)$. Thus normalization cannot conceal the obstruction on a fixed bounded rectangle. More generally it applies to pointwise repaired passages on a fixed dense list: all such $D$ have a common real Lipschitz bound from the same Gaussian kernel, so replace the finite grid points by arbitrarily near members of that list and use (5). This excludes not just a final exact continuum match but any sequence of admissible Gaussian-limit phases converging to zero gap on each fixed member of a dense bounded list. The assertion is about the true Gaussian-limit rank families, not about differentiating step functions of a finite rational mesh.

## 4. Necessary compatibility when the one-sided guard is removed

A useful exact restatement of the preceding analytic necessity does not assume (1), or any positive or negative held-out mismatch. Suppose all active-visible controls remain sum-blind but one tries matching the untagged rank on a bounded rectangle by more general two-sided edits. Write $\varphi_\ell^0,\varphi_h^0$ for the characteristic functions of the pair scores with their physical sum parts $L_\ell S,L_h S$ removed. The diagonal entries of $L_\ell L_\ell^\top,L_h L_h^\top$ are equal and their off-diagonal entries differ (high minus low) by $1/4$. Any exact rectangle match forces
$$
                 \varphi_\ell^0(u,v)
                      =\varphi_h^0(u,v)e^{-uv/4}
                 \qquad(u,v\in\mathbb R).                   \tag{6}
$$
This follows by full CDF equality from §2 and cancellation of the two Gaussian factors, neither of which vanishes. In particular the low residual sum and the high residual difference have characteristic magnitude at most $e^{-r^2/4}$ at frequency $r$. These are necessary conditions on a global repair, not an impossibility result for all sum-blind active-visible gauges. With a sum-dependent controller, even maintaining literal physical and parity marks does not justify (3) or (6).

[Exact checker](../../computations/check_bounded_strip_obstruction.py) for the numerical margins and the interpolation constants.
