# A194. Positive-density detection and divergent mean local order

Continue with the CB72 dual lattice L and the mixed quadratic Frobenius evaluation. Let \(\alpha\in H^1(G_{\mathbf Q,S},L)\) be primitive modulo integral torsion, and let \(t_p\) be the order of its localization at a good prime in \(H^1_{\rm ur}(\mathbf Q_p,L)\). This group is finite since no eigenvalue of weight −4 Frobenius is one. Among primes \(p\equiv-1\bmod 2^N\), for every fixed \(N\ge3\), at least one quarter of primes satisfy \(t_p\ge2^N\). In particular
\[
 \lim_{X\to\infty}\frac{1}{\pi(X)}\sum_{\substack{p\le X\\p\notin S}}t_p=+\infty .
\]
The same conclusion holds for every integral class of nonzero free image. The estimates use the prime number theorem for each *fixed* reduced arithmetic progression. No uniform error term in the modulus is required.

Indeed \(\chi_{-1}=1\) and \(\chi_2=0\) on this progression. The remaining five quadratic bits from the odd S-primes are uniformly and independently distributed over 32 possibilities by quadratic reciprocity, the Chinese remainder theorem and the prime number theorem for arithmetic progressions. In the four A175 coordinates of the quotient of \(I_4\) by torsion residuals, there are fifteen nonzero masks. For each, the mixed bit in (1) is a polynomial of degree at most two in the five free bits. Its nonvanishing as a function follows from the rank-four seed matrix. Every nonzero multilinear binary polynomial of degree at most two in five bits has weight at least eight: choose a monomial of maximal degree d; setting the other bits arbitrarily leaves this monomial with nonzero coefficient, and at least one of the \(2^d\) inputs then gives value one. Alternatively, exact enumeration gives the following distribution.

| number of masks | relative frequency of bit one |
|---:|---:|
| 10 | 8/32 |
| 4 | 12/32 |
| 1 | 16/32 |

Since \(v_2(p^2-1)\ge N+1\), every bit one yields scalar quotient order at least \(2^N\). Such primes have absolute natural density at least \(2^{-N-1}\), independent of the particular primitive integral class. For each fixed \(M\ge3\) use the pointwise lower bound
\[
 \min(t_p,2^M)\ge\sum_{N=3}^M 2^{N-1}{\bf1}_{t_p\ge2^N}.
\]
Averaging and using the detecting subsets gives lower limiting mean at least \((M-2)/4\). Letting M grow proves divergence. Scaling a primitive class by \(2^k\) times a unit reduces orders by a factor at most \(2^k\). Adding a global torsion class of order at most two preserves every local order greater than two. This yields the assertion for the whole nonzero free part.

**Integral localization.** An element of K has bounded good-prime localization orders across the four detecting families precisely when it is torsion. Each nonzero integral global torsion class also restricts nontrivially at every good prime. Represent it by \((g-1)x\) with \(x\in L[1/2]\setminus L\). Since good Frobenius minus one is rationally invertible, this is never the coboundary of an integral vector at such a prime. In particular localization on the union of the four families is injective integrally.

**Verification.** Run `python3 computations/A34/check_frobenius_frequencies.py` for the exact support weights of all sixteen masks. The mixed-digit formula and its hypotheses are proved in [A193](F0-5c-A34-frobenius-orders.md).
