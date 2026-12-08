# 49 — Exact joint prime cancellation in twist-averaged spectral forms

**Status:** unconditional averaged signed positivity on an explicit sequence of growing windows for families of twists of any fixed finite-image representation, and a rational example. This is not a sublinear lower bound for the window infima of a *fixed* representation. Track F0.8. Independent review pending. Uses the classical signed explicit formula of RS3–4 and the increment/pole estimates of SE1–3, with no GRH or Artin holomorphy input.

## TA1. The actual averaged form

Let $\rho$ be a nonzero finite-image representation over $\mathbb Q$, of dimension $d$, conductor $N_\rho$, and $b=\dim V^\rho$ meaning the dimension of its invariant subspace (equivalently the multiplicity of the trivial representation). Choose an odd rational prime $\ell\nmid N_\rho$. For all $\ell-1$ Dirichlet characters $\chi$ modulo $\ell$, including the trivial character, use the actual representation $\rho\otimes\chi$ (the trivial character corresponds to the trivial representation with conductor one). Define
$$
\overline Q_{\rho,\ell}(f)=\frac1{\ell-1}\sum_\chi Q_{\rho\otimes\chi}(f).
$$
All individual forms include their proper expected-pole corrections, as in RS4. Let the support length of $f$ be at most $L$.

The average conductor logarithm is
$$\log N_\rho+\frac{\ell-2}{\ell-1}d\log\ell.$$
At primes different from $\ell$, the character is unramified and its twist preserves the inertia dimensions in the Artin conductor. At $\ell$, every nontrivial character is tame ramified and the original representation is unramified, so the entire dimension $d$ contributes to its new conductor exponent. The trivial character is unchanged. The gamma parities average to $d/2$ each because exactly half the characters are even and half odd. Thus the average of $A_\rho$ in SE1 is
$$d(\log\pi+\gamma_{\rm Euler}+3\log2),$$
by the digamma reflection and duplication identities. The remaining gamma increment integral is nonnegative.

For $p\ne\ell$, the average of the local power traces is exactly
$$\operatorname{tr}(F_p^j\mid V^{I_p})\,
 1_{p^j\equiv1\bmod\ell}.$$
This is character orthogonality, and uses the actual inertia-invariant trace, even at ramified primes of $\rho$. At $\ell$ only the trivial twist has nonzero inertia invariants, so the average trace is $(\ell-1)^{-1}\operatorname{tr}(F_\ell^j)$. The only twists that can have a trivial summand are the trivial one: a nontrivial character ramified at $\ell$ cannot occur in the unramified original representation. Hence the average pole correction is exactly $1/(\ell-1)$ times that for $\rho$.

This is exact cancellation of the prime terms of the ensemble, not an absolute bound treating its twists separately. It applies to arbitrary finite-image $\rho$, including nonabelian representations and complex phases.

## TA2. An unconditional growing-window lower bound

**Theorem TA2.** For $0<L\le2\log\ell$ one has
$$\begin{aligned}
\frac{\overline Q_{\rho,\ell}(f)}{\|f\|_2^2}\ge\;&
\log N_\rho+\frac{\ell-2}{\ell-1}d\log\ell
-d(\log\pi+\gamma_{\rm Euler}+3\log2)\\
&-\frac{4d L e^{L/2}}{\ell}
-\frac{2d\log\ell}{(\ell-1)\sqrt\ell}
-\frac{b}{\ell-1}(2\sinh(L/2)-L).
\end{aligned}$$
In particular for all sufficiently large $\ell\nmid N_\rho$ this average is strictly positive on every window of length at most $2\log(\ell/32)$; its lower bound there is at least $(d/2)\log\ell$ for sufficiently large $\ell$.

**Proof.** The conductor and constant gamma term were computed in TA1; discard the nonnegative gamma increment energy. The autocorrelation has absolute value at most $\|f\|_2^2$ and vanishes at shifts at least $L$. For $p\ne\ell$ only prime powers $n=p^j\equiv1\bmod\ell$ can contribute. Their coefficient in the absolute prime penalty is at most $2d\log p/\sqrt n\le2dL/\sqrt n$. Each $n>1$ is a unique prime power if it is one at all. Bound by all integers $n=1+\ell k$, $1\le k\le e^L/\ell$, to get
$$
2dL\sum_{k\le e^L/\ell}(1+\ell k)^{-1/2}
\le 4d L e^{L/2}/\ell
$$
using $\sum_{k\le M}k^{-1/2}\le2\sqrt M$. At $\ell$ itself at most the first power contributes for the stated lengths; even at equality $L=2\log\ell$ the second shift autocorrelation is zero. Its penalty is at most the second displayed error. The exact negative pole direction of SE3 gives the final term. This proves the inequality.

For $L\le2\log(\ell/32)$ the first error is at most $d L/8\le(d/4)\log\ell$, and the pole error is bounded by $b e^{L/2}/(\ell-1)$, hence by a constant times $d$. The conductor average is $d\log\ell+O(d)$ and the other errors are bounded as $\ell$ grows. The stated lower bound follows. The proof uses only the actual finite prime traces, conductor, and gamma formula, not the unknown divisor sign. ∎

## TA3. An exact example and what it cannot prove

For $\rho$ trivial and $\ell=65537$, the actual family consists of all 65,536 Dirichlet characters modulo that prime. On support length $L=15$, the rational certificate in [check_twist_average.py](../computations/check_twist_average.py) bounds the right-hand side of TA2 strictly above 5. Thus
$$
\boxed{\overline Q_{\mathbf1,65537}(f)>5\|f\|_2^2}
$$
for nonzero tests of that support length. The verification uses elementary rational enclosures for logarithms and Euler's constant, the bound $\pi<22/7$, integer primality testing, and $e^{15/2}<2048$. The actual executed result was the rational lower estimate $3569075616017/687205253120>5$. No prime-by-prime numerical zero computation was needed. This is positivity of an **average of operators**, not of each of the 65,536 operators.

The proof gives a structural instance in which joint prime cancellation and the positive Archimedean energy yield growing-window positivity. But it varies the representation and its conductor with the window. It does not imply a lower bound for any fixed $\lambda_\rho(L)$ as $L\to\infty$. In particular the infimum of an average of forms is not the average of the infima, and positive averaging cannot isolate the trivial twist without losing the cancellation. Neither a sublinear lower bound of AS1 for a fixed representation nor the absolute geometric trace is established. The next spectral task remains an estimate for the actual fixed-representation prime correlations, not a further increase in the auxiliary twisting conductor.
