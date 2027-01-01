# Marked determinants and the height of a complete fibre

**AP-007.34x8j28, 1 January 2027.** [Proof, 15 pages](print/marked-determinants-and-the-height-of-a-complete-fibre.pdf) · [TeX](print/marked-determinants-and-the-height-of-a-complete-fibre.tex) · [Checks](../../computations/support/marked_determinants_and_complete_fibres.py). Submitted for review.

## Which determinant?

For a frame $W$ of $S\subset E$ keep the polynomial $f_W(Z)=\det(ZW)$ in a variable system of covectors. For a map $D:E\to F$ compare the numerator and denominator of
$$
      \frac{f_W(Z+UD)}{f_W(Z)}
$$
on the same $E\oplus F$. At infinity take the Haar probability on the orthonormal complex frames of dual covectors using the given metric. The mean log absolute ratio is the change in log volume from the zero graph to the actual graph. At a finite place take the log ratio of Gauss norms in the stated lattice coordinates. If $L,N$ are the two lattices this gives
$$
     \frac{\log p}{e_v}\operatorname{length}
              \big((S\cap L)/(S\cap L\cap D^{-1}N)\big).
$$
Varying $N$ through powers of the maximal ideal reads the raw images at every cap, including for any named restriction of $D$. Keeping the polynomial on the graph before taking its norm retains the action on truncated functions. Taking a product over a finite fibre can erase all the first derivatives, as the example on page 5 shows.

## The public control

Let $B,C$ be coprime nonzero rational integers, $A=B+C\ne0$, $m$ even and $\ell$ an odd prime. Put $M=\max(|A|,|B|,|C|)$ and $(a,b,c)=(|A|,|B|,|C|)/M$. Choose $\zeta$ of order $\ell$ and $\epsilon=1$ or $i$. Use the marked lines
$$
 w=\mu(1,\zeta)-\lambda(1,\zeta^{-1}),\qquad
 z^m=-B/C,\quad \mu^\ell=1-z,\quad \lambda^\ell=\epsilon(1+z)
$$
with all phases of $\lambda$ and both $z,-z$. Keep the standard lattice and the metric making the two displayed directions orthogonal with squared lengths $|\zeta^{-1}-\zeta|$. This is the [public metric](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L935-L1096) for $\ell=3$.

The average negative degree of the primitive lines is
$$
 \frac{\log M}{m\ell}+\frac{\log\ell}{2(\ell-1)}
 +R_{m,\ell}(a,b,c)
 -\frac{\gamma_2\log 2+\gamma_\ell\log\ell}{m\ell}.
$$
The finite corrections $\gamma_p$ are the minimum coefficient valuations of the product of the evaluation forms after multiplication by $C$. [Theorem 4](print/marked-determinants-and-the-height-of-a-complete-fibre.pdf#page=6) computes them. [Theorem 8](print/marked-determinants-and-the-height-of-a-complete-fibre.pdf#page=11) gives a positive integral for the real term via the traces of powers of two by two positive matrices. It gives strict coordinate monotonicity and strict convexity in logarithmic coordinates up to common scaling. The known cubic comparison and [rational signed-sum bounds](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2818-L2869) are recovered on pages 13–14.

## What happens to the map to the opposite quotient?

Pair $W$ with $V$ by $(\mu,\lambda)\mapsto(\lambda/\alpha,\alpha\mu)$ for a fourth root of unity $\alpha$ with $\alpha^\ell=\epsilon$. The norm of $W\to K^2/V$ is the absolute wedge divided by the product of the two norms. At a finite place its negative log in units $\log p$ is the index of the actual integral map divided by $e_v$. The sum of those indices in these units over the $m\ell$ labels is
$$
  m\ell\,v(\zeta-\zeta^{-1})+2m\,v(2)+|v(B/C)|-2\gamma_p .
$$
[Theorem 6](print/marked-determinants-and-the-height-of-a-complete-fibre.pdf#page=9) gives the individual indices for every pair of lines, including distinct phases above the same root. In the 196-line example with $\ell=7$, $m=28$, $\epsilon=i$ and $B/C=5487$, the individual line losses occur above $2,7$. The map to the quotient incurs losses also above $3,31,59$. Globally the average negative log contraction is twice the mean height.

These tests prove the formulas on the domain of the [frozen prediction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/08bacde49764cb4328e59d43692c9a6a8095871f/mailbox/replies/AP-007-frozen-prediction-marked-evaluation-determinant.md). No blind comparison has been opened. The old companion identity and old rational maximum are prior information. The actual local auxiliary flags, their inequalities and a bound on the same charged operands remain separate requirements.
