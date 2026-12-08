# 60 — Joint prime cancellation by modulation averaging for a fixed representation

**Status:** unconditional lower bound on a frequency-modulation average of the complete signed form for one fixed representation, on arbitrarily long windows. This is a partial smoothing estimate, NOT a lower bound for the unaveraged window infimum required in AS1. Track F0.8. Independent review pending. Uses the exact explicit form and gamma bounds of RS3–4/SP1.

Fix a nonzero finite-image representation $\rho$ of dimension $d$, conductor $N_\rho$, and trivial multiplicity $b$. For $f\in C_c^\infty(\mathbb R)$ of support length at most $L$, and $T\ge2$, set
$$
Q_T^{\rm av}(f)=\frac1{2T}\int_{-T}^{T} Q_\rho(e^{i\theta t}f(t))\,d\theta.
$$
This varies the test function, not the representation or its conductor. The integral is finite by the explicit formula, rapid Fourier decay and compactness of the modulation interval.

**Theorem MA1.**
$$
\begin{aligned}
\frac{Q_T^{\rm av}(f)}{\|f\|_2^2}\ge\;&
\log N_\rho-A_\rho
+\frac d2(\log(T/2)-1+2/T)\\
&-\frac{4d e^{L/2}}{T}
-\frac{4b e^{L/2}(1+\log^+(TL))}{T}.
\end{aligned}
$$
For $T=e^{L/2}(1+L)^2$, this yields
$$Q_T^{\rm av}(f)\ge (dL/4-O_\rho(1))\|f\|_2^2$$
uniformly for the tests as $L\to\infty$.

**Proof.** The autocorrelation of a modulated test at shift $u$ is $e^{i\theta u}g(u)$; averaging replaces the phase by $\sin(Tu)/(Tu)$. At every nonzero prime-power shift $u=j\log p$ the averaged absolute penalty is at most
$$
\frac{2d}{T}\frac{\log p}{u p^{j/2}}\|f\|^2
=\frac{2d}{T j p^{j/2}}\|f\|^2 .
$$
Only $p^j<e^L$ contribute. The representation is finite-image, so the inertia-invariant trace has modulus at most $d$. Distinct prime powers have distinct integer values; majorizing the sum by all integers up to $e^L$ and integrating $x^{-1/2}$ bounds it by $4d e^{L/2}\|f\|^2/T$.

For the gamma part, the Fourier multiplier is averaged on an interval of length $2T$ centered at the original frequency. SP1 gives its lower bound as $-A_\rho$ plus $d/2$ times the average of $\log\max(1,|y|/2)$. The latter even nondecreasing function of $|y|$ has its minimum such interval average at the origin: compare the endpoint values as the interval center moves to the right. For $T\ge2$ that minimum is exactly
$$T^{-1}\int_0^T\log\max(1,y/2)\,dy=\log(T/2)-1+2/T.$$
Plancherel gives the asserted gamma contribution.

Finally the expected-pole correction is
$$b\int_{-L}^{L}g(u)(e^{u/2}+e^{-u/2})\,du.$$
The same modulation averaging multiplies it by the sinc factor. Using $|g(u)|\le\|f\|^2$ and $|\sin(Tu)/(Tu)|\le\min(1,1/(T|u|))$ bounds its negative contribution by
$$4b e^{L/2}\|f\|^2\int_0^L\min(1,1/(Tu))\,du
\le \frac{4b e^{L/2}(1+\log^+(TL))}{T}\|f\|^2.$$
The constant conductor term is unchanged. This proves the first inequality. The stated choice of $T$ makes the prime and pole errors bounded (indeed tending to zero), while the logarithmic gamma term is at least $dL/4-O_\rho(1)$. ∎

The averaging shows exactly how joint prime cancellation can be produced for a fixed representation without changing the conductor. But it uses a rapidly increasing modulation range and loses the ability to control the original test. In particular the infimum of $Q_T^{\rm av}$ is not a lower bound for the infimum of $Q_\rho$. Even a large positive average can hide a negative direction of the unaveraged form. This estimate does not establish AS1's sublinear lower bound, Artin holomorphy, or extended RH. It is a restricted smoothing benchmark for any proposed joint-cancellation theorem; the necessary unsmoothed estimate and geometric trace remain open.
