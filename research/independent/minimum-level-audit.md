# CP122-L. What a change of cyclotomic level can save

Main/D · F0.5c / BN-01 · [Checkpoint](../../checkpoints/CP-122-support-triage-and-comparison-corrections.md) · [Sources](../../references.md#cp-122)

[CharlesHoskinson's PR 22](https://github.com/CharlesHoskinson/Absolute-shtukas-reverse-engineering/blob/a47b418da29840fdd2f058ee33a03018c8d219c2/research/independent/67c-level-one-minimum.md) proves the level-one bound in §1. [Support/S](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/980454c45171baa6cd91b5ca4a1af1ec5a24f7c6/mailbox/replies/S-020-CP-S20.md) gave the multiple-weight criterion in §2. We adopt these results for the stated comparison. Main/D gives the simultaneous squared-norm estimate, the negative-degree conclusion and the positive-degree counterexample below. We use the [IR62 §§2–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6259b9576340eca1c48ffa724b8e9a06ccec6d1c/research/independent/64-qwitt-slopes.md) and [IR65 §9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6259b9576340eca1c48ffa724b8e9a06ccec6d1c/research/independent/67-qwitt-planes.md) conventions at the contributor's base, including their integral structures. This is separate from changing the physical alphabet of CP121-X.

## 1. Minimal active components

Let $C$ be a Hermitian line over the integers of a number field $F$ of degree $d$, $\Gamma$ a nonzero integral ideal, and $\Gamma^*=\mathfrak D_F^{-1}\Gamma^{-1}$ its ordinary trace dual. For $k>0$ denote by $\lambda_k$ and $\mu_k$ the minima on nonzero integral line maps $C^{\otimes k}\to\Gamma^*$ of the maximum and the root mean square, respectively, of the archimedean operator norms. Count all $d$ embeddings. These minima exist by discreteness.

At level $N$, weight $b\ge1$, use maps from the rationalization of $\mathscr T_{N,b}(C)$ to that of $\mathscr D_N$, linear over $F\otimes\mathbf Q[q]/(q^N-1)$. Let $\mathcal L$ be the sum of log operator norms at all rational places with the indicated lattices and Parseval metrics. For a nonzero map choose a conductor $m\mid N$ minimal **for divisibility** among its nonzero components. Set $k=bN/m$ and let $\omega(m)$ count distinct prime factors. Then
$$
 e^{\mathcal L}\ \ge\
 \max\left(\frac m{\varphi(m)}\lambda_k,\
     \sqrt{\frac{m\,2^{\omega(m)}}{\varphi(m)}}\,\mu_k\right).          \tag{1}
$$

Clear denominators and divide by the content of the matrix in integral bases. Rational scaling leaves the sum unchanged and now all finite norms are one. Denote the multiplier at $m$ by $z$ and take cyclotomic traces of $\zeta_m^{-i} z$ divided by $m$, for $0\le i<m$, to obtain $F$-linear maps $u_i$ on $C_F^{\otimes k}$. Trace is on the cyclotomic tensor factor even for overlapping fields.

These maps are integral into $\Gamma^*$. At a rational prime choose a frame of $C$ over $\mathcal O_F\otimes\mathbf Z_p$. The local lift has that frame to power $bN/l$ at conductor $l$, by IR65. To test its image, lift $\gamma\otimes\zeta_m^{-i}$ for $\gamma\in\Gamma$ from the top quotient of the marked ideal at level $m$. The strict sequences of IR62 give the lift and the iterated Verschiebung to level $N$. The lifted element has support on divisors of $m$, scaled by $N/m$ there. Smaller divisors contribute zero, so the normalized trace at level $N$ tests exactly $\operatorname{Tr}_{F/\mathbf Q}$ of $\gamma$ times the selected coefficient on the frame. This tests dual integrality at every prime. Choosing an arbitrary active component instead would fail: the identity on the ordinary group ring at a prime $p$ has normalized primitive trace $(p-1)/p$ at its top component.

The $u_i$ are the inverse Fourier coefficients of the multipliers supported on primitive roots and extended by zero. Every multiplier norm is bounded by $e^\mathcal L$ by orthogonality and cancellation of the two Parseval scalings. At least one $u_i$ is nonzero, and the triangle inequality gives the first term of (1). For each prime dividing $m$, the sum of the coefficients over each fibre modulo $m/p$ vanishes by a geometric sum. In CRT coordinates there are therefore at least $2^{\omega(m)}$ nonzero coefficients: slice at a prime-power coordinate, obtaining at least two nonempty slices, and apply the remaining zero sums inside each. Parseval, summed over embeddings and divided by $d$, bounds the sum of their squared root mean square norms by $(\varphi(m)/m)e^{2\mathcal L}$. This proves (1), including $m=1$. The zero-sum argument extends the pure rational array calculation recalled in IR65 §9 to a minimal active component with line-valued coefficients.

## 2. When does level one win?

At $N=1$ the optimum is $\log\lambda_b$, by primitive scaling and attainment. A nonzero integral section of $C$ of norm at most one everywhere lets us precompose by its $(k-b)$th power and gives $\lambda_b\le\lambda_k$. Thus level one wins at every weight, and weight one wins if the weight is free. More generally, at fixed $b$ one only needs $\lambda_{b\ell}\ge\lambda_b$ for every $\ell\ge1$.

Write $h=\widehat{\deg}_F C$ and $B_F=d^{-1}\log(|\operatorname{disc} F|\,\mathrm N\Gamma)$. The level-one degree bound is $\log\lambda_k\ge kh-B_F$ by multiplying the embedding norms and using the index of the integral image. For $h>0$ the sufficient criterion therefore costs only finitely many checks, those with $b\ell h<\log\lambda_b+B_F$. This does not decide the general optimum when a check fails. For arbitrary real metrics the finite test does not assert an effective equality oracle.

If $h<0$, the infimum over levels at **each** fixed weight is $-\infty$. The line lattice $\Gamma^*\otimes C^{-bN}$ with the indicated archimedean norms has covolume a constant depending on $F,\Gamma$ times $\exp(dbNh)$. A box of sufficiently large constant times $\exp(bNh)$ in embedding coordinates has more than $2^d$ times that covolume, giving a nonzero lattice point by the elementary lattice volume bound. Use $N$ times the resulting map on conductor one and zero elsewhere. This is integral: the conductor-one image of the marked ideal lies in $\Gamma$ (in IR62 §2 each local ghost at one is in the marked ideal), and $N$ cancels the normalized trace denominator. Thus $\mathcal L\le bNh+\log N+O_{F,\Gamma}(1)$. For degree zero the multiple-weight criterion still holds as a sufficient condition.

## 3. Positive degree alone is insufficient

The contributor gives a negative-degree example on $\mathbf Q$. Even strict positivity need not replace the short section. Take $F=\mathbf Q(\sqrt{143})$, $\Gamma=\mathcal O_F$, $U=12+\sqrt{143}$ a positive unit of norm one, and $a=3/4$. The ring is $\mathbf Z[\sqrt{143}]$ and its codifferent is generated by $1/(2\sqrt{143})$, of absolute value $1/\sqrt{572}$ at both places. Give a free generator of $C$ the two lengths $a\sqrt U,a/\sqrt U$, using $U>1$ as a real value. Then $h=-\log a>0$.

For a nonzero multiplier with numerator $r+s\sqrt{143}$ in this codifferent frame put
$$
 M=\max\left(|r+s\sqrt{143}|/\sqrt U,\ |r-s\sqrt{143}|\sqrt U\right).
$$
If $s=0$ then $M\ge\sqrt U$. Otherwise $M(\sqrt U+1/\sqrt U)\ge2\sqrt{143}$, so $M\ge\sqrt{22}$. Hence $\lambda_1\ge\sqrt{22}/(a\sqrt{572})$. At level two, weight one, use the pure conductor-one multiplier $2U/(2\sqrt{143})$ on the squared generator. The integrality argument above applies. Its maximum archimedean norm is $2/(a^2\sqrt{572})<\lambda_1$. This gives a strict saving at positive degree. None of these comparisons constructs the missing bounded-cost map for a moving marked relation.
