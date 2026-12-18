# Exact pair of order-one Beal slot pivots

**Scope.** A further exact calculation on the same localized column as [the integral-slot comparison](beal-integral-slots-and-jet-stability.md). The primary source is [OpenAI, *Beal’s conjecture and primes of order three*, lines 1381–1511](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1381-L1511). This is a pair of **order-one** receivers only, with no other constraints. It does not replace the paper’s paired $(2,1)$ and $(2,2)$ tests at $2$ and $3$, or assert that its test family has pairs at $p\ge5$; see [lines 1578–1642](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1578-L1642). In particular these formulas do not calculate a second-order untilt pivot.

Let $i<j$, $q=p^{j-i}$, and let $T$ be the common bracket with rational value $\tau\ge0$ at slot zero. Write $T_k=\theta_k(T)$ and $a_k=p^k\tau$. The actual common inputs are $Y_1=Tz$, $Y_2=T^{-1}y$, $z,y\in A_{\inf}$. At receiver $k$ the output is $T_k\theta_k z+sT_k^{-1}\theta_k y$, for the single algebraic $s$ with $c=v(s)\ge0$ fixed in the source. This uses only the zeroth values of the coefficient lifts. The second pivot below is evaluated after imposing the **actual first receiver kernel**.

* If $s=0$, the two pivots are $a_i$ and $a_j+1$.
* Suppose $s\ne0$ and $c\ge 2a_i$. Set $R_k=s/T_k^2$. The first pivot is $a_i$. If $v(R_j)<0$, the second pivot is $a_j+v(R_j)=c-a_j$. Otherwise the second pivot is
  $$
        a_j+\min\{1,v(R_j-R_i^{\,q})\}.
  $$
* Suppose $s\ne0$ and $c\le 2a_i$. Set $R'_k=T_k^2/s$. The first pivot is $c-a_i$ and the second pivot is
  $$
        c-a_j+\min\{1,v(R'_j-(R'_i)^{\,q})\}.
  $$
  As usual $v(0)=+\infty$. At equality either formula applies.

**Proof.** For any $u\in A_{\inf}$, $\varphi^{j-i}u\equiv u^q\bmod p$ because Witt Frobenius lifts the $p$th power map. Hence
$$
        \theta_j u\equiv (\theta_i u)^q\pmod{p\mathcal O_{\mathbf C_p}} .
$$
In the first-sided normalization, divide each output by $T_k$. The first kernel is exactly $\theta_i z=-R_i\theta_i y$, and $R_i$ is integral, so any $y\in A_{\inf}$ may be used with a suitable lift $z$. If $R_j$ is nonintegral, the $j$ term involving $y$ can attain value $v(R_j)<0$ by choosing $y=1$, and no integral $\theta_j z$ can cancel it. If $R_j$ is integral, the normalized upper output satisfies the exact congruence
$$
 \theta_j z+R_j\theta_j y
 \equiv (R_j-R_i^q)(\theta_i y)^q\pmod{p\mathcal O_{\mathbf C_p}} .
$$
The minus sign is valid modulo $p$ also at $2$. This gives the lower bound. If the valuation of the difference is below one, choose $y=1$ and use surjectivity of $\theta_i$ for $z$. If it is at least one, take $y=0$ and $z=\xi_i$: then $\theta_i z=0$ while $v(\theta_j z)=1$. Thus both lower envelopes are attained.

For the second-sided normalization divide each output by $s/T_k$ and exchange $y,z$; now $R'_k$ is integral at both slots because $a_j\ge a_i$. The same argument applies. For $s=0$ the first kernel is $z\in\xi_i A_{\inf}$, and again $v(\theta_j\xi_i)=1$. In the tie with $\tau>0$ the upper $R_j$ is nonintegral, while $R'_i$ is a unit and $R'_j$ is a nonunit, giving the same unshifted upper value $c-a_j$ on both sides. In the tie with $\tau=0=c$ all ratios are units, and their two Frobenius differences differ by a unit factor, so their valuations are equal.

**Arithmetic form of the correction.** The bracket identity $T_j=T_i^q$ makes this a genuine Frobenius defect of the coefficient $s$. If $b=v(s-s^q)$, the respective valuation corrections are
$$
 v(R_j-R_i^q)=b-2a_j,\qquad
 v(R'_j-(R'_i)^q)=b+2a_j-(q+1)c.
$$
For $c>0$ one has $b=c$, so the answer then uses only the two valuation gaps; for units the defect of Frobenius can be essential. For example take $i=0$, $j=1$, $s=p^a$ with integer $a\ge1$, and choose rational $\tau$ so that $a-2p\tau=\varepsilon\in(0,1)$. Both isolated minima strictly prefer $Y_1$, but the weighted sum on the shared column is $2\tau+\varepsilon/p$, distinct from the sum $2\tau$ with no upper kernel constraint and from $2\tau+1/p$ for a pure shared $Y_1$ column. Thus the precise same-column constraint shows up already before the Witt conormal layer.
