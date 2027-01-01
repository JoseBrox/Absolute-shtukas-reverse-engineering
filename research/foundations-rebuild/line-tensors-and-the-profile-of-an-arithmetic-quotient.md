# Line tensors and the profile of an arithmetic quotient

**AP-007.34x8j29, 1 January 2027.** [Proof, 23 pages](print/line-tensors-and-the-profile-of-an-arithmetic-quotient.pdf) · [TeX](print/line-tensors-and-the-profile-of-an-arithmetic-quotient.tex) · [Checks](../../computations/support/line_tensors_and_arithmetic_quotients.py). Submitted for review.

## Which part of the row reaches a quotient?

Fix the marked row, its metric and two full lattices $M_1\subseteq M_0$. On a subspace $A$ the change in negative degree is the weighted log index
$$
 q(A)=\log[(A\cap M_0):(A\cap M_1)]
$$
in the normalization of the paper. Keep the actual arrow into $M_0/M_1$. For a flag $x$ of rank $r$ write $x_s$ for its step at heights at least $s$. We want the function $q(x_s)$ before integrating or combining charges.

Let $C_i$ be the cost of a flag using $M_i$ throughout. Let $y_i$ minimize $C_i(y)+\tau d(y,x)^2/2$ at the same target. Then
$$
 w(\tau s)=\tau\int_s^\infty
       \big(\operatorname{rk}((y_0)_t)-\operatorname{rk}((y_1)_t)\big)\,dt
$$
is nonnegative and decreasing. If $L$ bounds the Lipschitz constant of the change in cost, [Theorem 5](print/line-tensors-and-the-profile-of-an-arithmetic-quotient.pdf#page=6) gives
$$
 \int_{\mathbb R}|w(\tau s)-q(x_s)|\,ds
      \le Ld(y_0,x)+\frac{L^2}{2\tau}.
$$
The second term is exact on one line. The proof minimizes a submodular function on subspaces at every height. Its largest minimizers form a flag. The actual inclusion of images orders the two flags. A comparison with the minima above and below a fixed subspace gives quadratic growth using ranks alone.

## The same target and a single linear penalty

At a cutoff $a$ use the cost $C_0(z)+\int_a^\infty q(z_t)\,dt$. Tensor by a line of height $b$, which adds $b$ times the signed first moment. Take the minimum value with linear penalty $\Lambda d(z,x)$. A fixed positive line, such as a labelled line of the [public control](marked-determinants-and-the-height-of-a-complete-fibre.md), and its dual generate all the required prices by powers proportional to the factorial scale.

Suppose the ordinary height with this penalty is at most $B>0$. Suppose also that the uniform and mixed changes from ordinary cost have Lipschitz bounds at most $K<\Lambda$. Use any $0<\tau\le\Lambda(\Lambda-K)/B$. For each threshold $s$ vary $|b|\le\Lambda/\sqrt r$ and set $a=s-b/\tau$. The maximum after an explicit scalar correction is the quadratic minimum at $s$. Subtract the uniform reference and differentiate in $s$ to get $-w(\tau s)$. [Theorem 10](print/line-tensors-and-the-profile-of-an-arithmetic-quotient.pdf#page=18) proves this by completing the square and choosing a scalar translate at which the two penalties touch. This requires a family of measurements. Neither the target nor its law is moved.

## What changes with several coefficient positions?

At fixed field and fixed scalar rank the limiting normalized logarithms $b_i$ of successive minima suffice for the optimized comparison on a repeated target, even with competitors mixing all positions. At a fixed inner penalty $\tau$ the difference from using their mean $b$ on every position is
$$
 -\frac r{2\tau}\sum_i(b_i-b)^2+
 \frac1\tau\int_{\mathbb R}
      \left(\sum_i(u-b_i)_+-n(u-b)_+\right)\,d\nu_\tau(u).
$$
Here $n$ counts the positions and $\nu_\tau$ has upper tail $w$. [Theorem 8 and Corollary 9](print/line-tensors-and-the-profile-of-an-arithmetic-quotient.pdf#page=15) give the linear optimization and sharp bounds. Minkowski's second theorem bounds both the finite index and every archimedean distortion before taking the limit. The calculation does not identify any individual finite cap with a split model.

## The two arithmetic tests

For the signed Rees gain take the common larger lattice $H+M$ and subtract the two responses. Its optimizing rank cancels. For the translated Witt test take the two successive quotient arrows, first to the specified high quotient and then to the full change. Their measures add at a common $\tau$.

[Theorem 11](print/line-tensors-and-the-profile-of-an-arithmetic-quotient.pdf#page=21) applies on each of the original cut and the chosen free negative retaining calibration. At the source penalty $\Lambda_*$ the integrated absolute error in each profile is
$$
 O\!\left(\frac{(\log S)\,\|\xi\|\,\|u\|}
                     {S^4\sqrt{\log S}}\right).
$$
This uses the [same-witness bound](ordered-prime-costs-and-a-compensator-for-the-cut.md) and the [actual moving conditions](the-measured-witt-quotient-in-the-arithmetic-determinant.md). It distinguishes the order $\rho^{-4}$ of the specified high quotient on the stated range from the leading order of the full change. These conclusions assume the supplied arithmetic model, metric and operators. The inversion recovers numerical profiles given the arrows. It does not construct those arrows from their ranks or identify the inherited physical Gram with the tower metric.
