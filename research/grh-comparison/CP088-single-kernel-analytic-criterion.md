# CP088-A — A single fixed compact kernel for the analytic target

**F0.8 / BN-10, unconditional reduction, not a proof of ERH/GRH or Artin holomorphy.** Main D-008, base 46e96f931974e0c58b866f562da6e9ad4ae8eefe. Start from the exact signed RS3–4 distribution ([Chapter 17](../../manuscript/17-ramified-spectral.md)), AS1, PL1–3, the actual IR74 inertia-invariant return data, and Support's [Dyn local Poisson calibration](../intrinsic-comparison/dynamics-pressure-comparison.md#3-a-precise-local-dynamical-trace-and-a-reason-random-phases-alone-cannot-work). Credit the classical explicit formula, Landau principle and spectral-distribution methods. The new project reduction uses one explicitly specified compact smooth test whose centered transform does not vanish anywhere in the closed critical strip. This narrows the needed arithmetic estimate to a single translated, localized prime-power sum rather than all arbitrary-window functions. No priority claim for the classical underlying methods.

## A1. One fixed compact test seeing every spectral point

For j>=1 let f_j be the uniform probability density on [-2^{-j},2^{-j}]. Let f_0 be the density of their infinite convolution. Existence follows, for example, by taking independent bounded random variables with those laws; the sum converges absolutely and its law is supported on [-1,1]. Its bilateral Laplace transform is the uniformly compact-convergent product

$$
\int f_0(t)e^{wt}\,dt
=\prod_{j\ge1}\frac{\sinh(2^{-j}w)}{2^{-j}w}.
$$

The individual removable value at w=0 is one. The Fourier transform decays faster than any power: for any fixed k bound the first k factors on the imaginary axis by min(1,2^j/|y|), and the rest by one. Fourier inversion therefore gives an actual nonnegative C_c^infty density f_0 with that transform. Uniform compact convergence of the product follows by the sum of O(2^{-2j}|w|^2) for the tail. A convergent product of factors asymptotic to one with absolutely summable differences from one cannot vanish unless a factor vanishes. All these factor zeros are imaginary and nonzero.

Choose once and for all the real test f(t)=e^t f_0(t), with support [-1,1], and define F(s)=int f(t)e^{(s-1/2)t}dt. Its product is the preceding product at w=s+1/2. Every s in 0<=Re s<=1 has Re w>=1/2. Consequently F has **no zero anywhere in the closed critical strip**. The reflected value F(1-bar s) is also nonzero there. There is no choice depending on a hypothetical zero or representation. This is a fixed, explicit smoothing kernel, not a spectral measure constructed from the unknown zeros.

Put g=f*tilde f. It is smooth, even, real, nonnegative, supported on [-2,2]. Its centered transform is H_g(s)=F(s) overline(F(1-bar s)), nonzero throughout the strip. Let Q and the Hermitian form B be the actual RS4 corrected signed form for one finite-image rho, with divisor D_rho and net signed multiplicities m_z. Define the translated correlation

$$
C_\rho(T)=B(f(\cdot-T),f)
=\sum_z m_z H_g(z)e^{(z-1/2)T}.
\tag{A1}
$$

This equality follows by translating the Laplace transform. All signed coefficients w_z=m_z H_g(z) are absolutely summable by strip-uniform rapid vertical decay and polynomial absolute counting. The sum converges uniformly on compact T-intervals; its growth for real T is at most O(e^{|T|/2}). B and C use the actual divisor; the arithmetic expression below is the intended way to estimate them without knowing zeros.

## A2. A scalar criterion for off-line zero and pole exclusion

**Theorem.** For any fixed signed discrete divisor in the closed strip with the RS4 reflection symmetry and polynomial absolute counting bound, the following are equivalent:

1. All its nonzero net multiplicities are on the critical line.
2. C(T) is bounded for T>=0.
3. For each epsilon>0, |C(T)|=O_epsilon(e^{epsilon T}) for T>=0.

Indeed (1) gives (2) by absolute summability and (2) gives (3). For (3), the Laplace transform int_0^infty C(T)e^{-uT}dT is holomorphic in Re u>0 by dominated convergence on compact sub-half-planes. On Re u>1/2 it equals

$$
\sum_z \frac{w_z}{u-(z-1/2)} .
\tag{A2}
$$

Interchange there is justified by absolute summability and the fixed strip bound. The sum is meromorphic throughout the plane, with normal convergence on compact subsets outside the discrete set of divisor points shifted by -1/2: outside a sufficiently large vertical range the denominators are bounded away from zero uniformly on that compact set. Its residue at z-1/2 is the nonzero w_z, since F has no strip zeros. Hence holomorphy in Re u>0 precludes every off-line point in the right half of the strip, and reflection excludes the other half. This proof includes signed multiplicities/poles; it does not presuppose Artin holomorphy.

**One-sided variant for Dedekind zeta.** If the corrected divisor is conjugation invariant and has nonnegative multiplicities at real points, C(T) is real since f is real and the divisor is conjugation invariant. The single condition C(T)<=C_epsilon e^{epsilon T} for all sufficiently large T and every epsilon>0 suffices. For fixed epsilon, the tail of C_epsilon e^{epsilon T}-C(T) is nonnegative. Its Laplace transform initially exists on Re u>1/2 (or Re u>max(epsilon,1/2)); on Re u>epsilon its only possible poles are at u=z-1/2 with residue -w_z. At any positive real such pole w_z>0: m_z>0 and H_g(z)>0 for real z, since g is nonnegative and nonzero. Landau's lemma for nonnegative measures says a finite real abscissa of convergence is a singularity. If this abscissa exceeded epsilon, the meromorphic continuation could have there only a negative real residue, contradicting nonnegativity of the Laplace transform as u decreases to it from above. Thus the transform is analytic in Re u>epsilon, excluding all off-line points there. Let epsilon decrease to zero, then reflect. Finite changes of the tail add entire functions. Dedekind zeta (or its permutation representation induced over Q) satisfies the real multiplicity requirement after correcting the two known completion poles. No corresponding one-sided assertion for an arbitrary signed Artin divisor with possible real poles is claimed.

This gives a single scalar test for ERH for each fixed field; for signed Artin factors use the two-sided version unless the necessary real sign condition is independently established. The quantifiers remain all sufficiently large translations and, for the asymptotic version, every positive epsilon. A bounded finite range is not evidence for the needed estimate.

## A3. The exact local arithmetic estimate, with the archimedean cost retained

By (A1), C_rho(T)=Z_rho(g_T)+b_rho(H_(g_T)(0)+H_(g_T)(1)), g_T(t)=g(t-T). For T>2, the conductor term vanishes, and g_T is supported in positive times only. The exact RS3 formula becomes

$$
\begin{split}
C_\rho(T)=&
b_\rho H_g(1)(e^{T/2}+e^{-T/2})
-\sum_{p,j\ge1}\frac{\log p}{p^{j/2}}\operatorname{tr}(F_p^j)
                  g(j\log p-T)\\
&-\int_0^\infty g(t-T)
 \frac{d_+ e^{-t/2}+d_- e^{-3t/2}}{1-e^{-2t}}\,dt .
\end{split}
\tag{A3}
$$

Here evenness of g gives H_g(0)=H_g(1)>0; the local F_p are the actual arithmetic Frobenius on inertia invariants, including ramified primes, not independent random phases. To verify the last line, on Re s=c>1 use the convergent digamma expansion

$$
\frac12\psi((s+a)/2)=-\frac{\gamma}{2}
+\sum_{n\ge0}\left(\frac1{2(n+1)}-\frac1{s+a+2n}\right),\quad a=0,1 .
$$

The constants pair with g_T(0)=0. The reciprocal linear factor gives the Laplace kernel e^{-(a+2n+1/2)t} on t>0 by Fourier inversion. One can first use finite partial sums and dominated convergence on the fixed support away from zero; the paired digamma sums have at most logarithmic growth in imaginary s uniformly up to a constant on this line, so the rapid vertical decay of H_(g_T) justifies the limit. The dual term pairs with g_T(-t) and vanishes on the positive kernel. Sum the geometric series to obtain (A3). The last integral is O_rho(e^{-T/2}) for T>=3, with constants for our fixed test. The complete expected-pole term is essential, not a discarded sign.

Thus for a Dedekind permutation representation an equivalent ERH target is the **one-sided localized prime-power lower bound**

$$
\sum_{p,j\ge1}\frac{\log p}{p^{j/2}}\operatorname{tr}(F_p^j)
                   g(j\log p-T)
\ \ge\
b_\rho H_g(1)e^{T/2}-O_{\rho,\epsilon}(e^{\epsilon T})
\quad(\text{each }\epsilon>0).
\tag{A4}
$$

Only prime powers in [e^{T-2},e^{T+2}] contribute; all actual local inertia and residue degrees are retained. The trace is real and nonnegative for a permutation representation. The expected pole coefficient is the actual trivial multiplicity (one for a transitive permutation representation). The two-sided version with absolute difference O(e^{epsilon T}) gives the signed Artin off-line conclusion. Neither (A4) nor that two-sided bound has been proved here. This is a fixed-smoothing explicit-formula reduction, complementary to PL1's different one-sided weighted remainder. Its novelty relative to classical smoothed explicit-formula criteria requires literature review; we claim the explicit reduction and its usefulness, not priority.

## A4. Remaining critical-line signs and a narrower positivity test

If A2 has been established, the absolutely convergent Fourier series C(T)=sum m_(1/2+i gamma)|F(1/2+i gamma)|^2 e^{i gamma T} has real coefficient weights. For every real gamma, its Bohr coefficient is

$$
\lim_{U\to\infty}\frac1U\int_0^U C(T)e^{-i\gamma T}\,dT
=m_{1/2+i\gamma}|F(1/2+i\gamma)|^2.
$$

This follows by dominated convergence of the absolute sum. All nonnegative coefficients are equivalent to nonnegative net multiplicities since our F does not vanish on the line. In particular full signed RS4 positivity is equivalent to positive definiteness of this single fixed autocorrelation kernel C on real translations: positive definiteness implies boundedness by the two-by-two positive semidefinite test, hence A2; after line restriction the above coefficient is nonnegative for a positive-definite continuous function by Bochner's theorem, or directly by integrating the positive quadratic form against e^{i gamma t} on [0,U] and dividing by U^2. Conversely a positive discrete Fourier measure gives the positive-definite kernel. This is an exact restricted-test reformulation, not an actual sign proof. Line-pole exclusion remains necessary for Artin holomorphy.

## A5. Dynamics decision and real blocker

Use the actual fixed-representation return algebra of IR74 and Support's local positive Poisson kernels to target (A4) on the same arithmetic data. A successful dynamical or noncommutative trace realization must reproduce (A3), including pole, gamma, ramification and normalization, and prove its estimate by an independent geometry/cost/nondegeneracy argument. There is no need to assume a Hilbert–Pólya spectrum or rely on frequency averaging. Support's exact Kronecker phase-alignment obstruction forbids deriving a uniform full-translation prime cancellation by treating finite local rotations as independent random phases. The present reduction preserves compact support, retains the actual trace, and narrows the task to one kernel. It supplies **no independent bound** on the prime-power sum or line signs. No proof of ERH, GRH, Artin holomorphy or global geometric trace has been obtained.

Analytic proof above uses only the signed classical explicit formula, Fourier inversion, elementary complex analysis, Landau and positive-definite kernel theory; no zero simulation, external tensor theorem or new Lean replay. Related sources: Deninger's [Primes, knots and periodic orbits, §3](https://arxiv.org/html/2301.11643v1) (distributional orbit comparison, with explicit limitations), Connes [arXiv:math/9811068](https://arxiv.org/abs/math/9811068) (adèle-class trace and absorption interpretation), and Eto [2612.01637v1](https://hexagonmath.org/pdf/2612.01637v1) (separate arithmetic bound and independent nondegeneracy). These are comparison benchmarks, not assumed identifications.
