# CP-117. Harmonic weights and the fourth cut

16 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-116-ordered-paths.md) · [Sources](../references.md#cp-117)

Starting main and D head 4ea1c06955d720910fbd589868e6e108698e6dc0. Serial continuation under D-019. Support S-020 unchanged at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone. No PR approval or merge. Proofs await independent review. No formal verification.

**Answer.** The harmonic model avoids the particular large-factor mechanism of the flat counterexample in the fixed-prime approximations below. The full arithmetic inequality remains open. Many small factors could still lose rank together. We prove the required price for every cutoff through $\log M\le24$. We also show that the finite variance question would settle the fourth cut and give a degree for every ordinary test on the same three flags, with no bound on repetitions or shifts. This gives it higher priority than at CP-116.

## 1. What can be proved without balance

Use the [original price](CP-116-ordered-paths.md#3-exact-next-arithmetic-test-on-the-harmonic-packet). Take opposite axis cuts $Y,Z$ at zero, diagonal cuts $U\subset U'$ at $a,-a$ with $a\ge0$, and project $U$ onto $Y$ along $Z$ modulo $U'$. Let $T_4$ be the torsion in the cokernel. Put $u=F(a)$ for the standard normal upper tail, $\kappa$ for the limiting average rational kernel fraction and $k_p$ for the corresponding fraction modulo $p$. Use the actual word lattice, common normalized harmonic weights or the original common random absolute amplitudes, and the rank limit before taking the supremum over moduli. With binary entropy $H$ and natural logarithms the target is
$$
 \sup_M D_M(T_4)\le C(u,\kappa)
 =2H(u)+2\log 2+(1-u)H\left(\frac{1/2-\kappa}{1-u}\right)
                 +uH(\kappa/u).
$$

[CP117-P](../research/intrinsic-comparison/harmonic-projection.md) filters the source and the quotient together until the partial diagonal score first leaves $[-a/2,a/2]$. At that point opposite words force either injection or surjection. Reflection of the prefix gives, for $a>0$,
$$
  D_M(T_4)\le(G(a)-\kappa)\log M,\qquad
  G(a)=\min\left\{1/2-u,\ u-2\sum_{j\ge2}(-1)^jF(ja)\right\}.
$$
At zero the projection is an isomorphism. The rational certificate proves $24G(a)\le C(u,0)\le C(u,\kappa)$ uniformly. This covers every positive integer $M\le26\,000\,000\,000$, including prime powers and products. The same estimate even holds on the flat construction, where the full inequality is false. No extrapolation to the supremum is valid.

[CP117-F](../research/intrinsic-comparison/prime-phases.md) proves that each $k_p$ has a genuine limit. More generally the limiting rank of any fixed scalar array of shifted steps in characteristic $p$ depends on an infinitesimal normalized weight list only through the limiting distribution of $\log_p w_l\bmod 1$ with masses $w_l^2$, when that distribution exists. Harmonic weights give the uniform law. For rational thresholds this gives a convergent calculation by finite matrices and normal probabilities, potentially very expensive.

The proof rounds phases and uses the cited tilting module formulas in each bin, adding a small Steinberg factor to justify decomposition after Frobenius twists. A smoothed character identity determines the limiting mixture. With uniform phases the probability, weighted by dimension, of **any one** bin summand of macroscopic score tends to zero as the mesh shrinks at fixed $p$. This is precisely where [the flat proof](../research/intrinsic-comparison/flat-divergence.md) loses its witness. The argument does not bound collective losses across bins, and its mesh depends on $p$.

## 2. A test independent of the rational limit

Put $t=\inf_p k_p$. Every subsequential mean rational kernel fraction satisfies $\kappa\le t$ by reduction. The first-depth cost alone is
$$
                         \sum_p(k_p-\kappa)\log p .               \tag{1}
$$
This follows by taking squarefree moduli and using the Smith identity [CP117-P (1)](../research/intrinsic-comparison/harmonic-projection.md). Hence **finite cost forces** $\kappa=t=\lim_{p\to\infty}k_p$. In particular, if the rational averages have two distinct limit points, every limit below their limsup incurs infinite first-depth cost. No rational convergence assumption is used.

There is also a finite way to certify a negative answer if the discrepancies are large enough. For any finite set of primes $S$ and any finite nonempty set $B$ of comparison primes, the original inequality requires
$$
        \sum_{p\in S}\big(k_p-\min_{q\in B} k_q\big)_+\log p
                       \le 2H(u)+3\log 2 .                       \tag{2}
$$
Indeed the left side is at most (1) and the two weighted entropies in $C$ sum to at most $\log 2$. At rational $a$ a strict violation could be verified to finite precision by CP117-F. No violation has been established. Even summability in (1) leaves the deeper primary lengths to control.

## 3. Why the variance problem now matters for repeated shifts

[CP117-R](../research/intrinsic-comparison/harmonic-rank.md) assumes [CP115-B (1)](../research/intrinsic-comparison/flag-balance.md) over the field under consideration. It computes the rank of a scalar array of arbitrary steps on a single common harmonic tensor product. For each of the three colors let $V_i(t)$ span the scalar columns of that color with input mass at least $t$. Write $V$ for the scalar target. The normalized image rank then tends to
$$
       \min_{W\subseteq V}\left\{\dim W+
       \sum_i\int_0^1\dim\big((V_i(t)+W)/W\big)\,dt\right\}.       \tag{3}
$$
The new point is that all levels of one color move together. At a critical array the three sums of Gaussian densities satisfy triangle inequalities by the ordinary scalar subspace constraints. The finite variance problem supplies every such triangle. A local maximum argument using the last logarithmic band gives (3) by induction on the scalar dimension.

For the projected map, the scalar minimum gives full rank even in characteristic two. Thus balance over an extension at **one** prime would give $k_p=0$ there and force $\kappa=0$ on every subsequence. Balance in each residue characteristic would give zero four-cut cost at every depth in the prescribed limit. This does not require the hypothesis in characteristic zero.

[CP117-D](../research/intrinsic-comparison/scalar-descent.md) separates scalar divisibility from the remaining torsion in the ordinary successive-column test. Shrinking the scalar lattice at a failing residue subspace decreases a nonnegative volume expression by exactly the change in the sum of charges, including the starting saturation. The descent terminates and the scalar part obeys the quadratic entropy bound. These steps are unconditional. With (3) in every residue characteristic the remaining charges vanish. [CP111-D](../research/intrinsic-comparison/column-degree.md) then yields a common degree with exact projection cuts on the generated one-packet system, even with half the initial entropy in the ordinary test. The scope excludes general interactions of distinct packets, arbitrary mixed alphabet moves and the full weighted comparison. [CP116-S](../research/intrinsic-comparison/ordered-separation.md) explains the last distinction.

## 4. Verification and continuation

Run from the root with Python 3.12.16 and SymPy 1.14.0, assertions enabled.

~~~sh
python computations/CP-117/check.py
~~~

[Source](../computations/CP-117/check.py) · [Recorded output](../computations/CP-117/output.txt). The price certificate uses 108 rational intervals on $[0,2]$ and a separate outer-tail bound. The script compares the stopping bound in two orders to 144 exact Smith forms, including 52 cases with torsion and 72 singular over the rationals. It checks 75,979 smoothed character identities at $2,3,5,7$ by signed Weyl sums and 100 lattice changes with successive saturation. The latter caught a sign reversal in the draft index calculation, corrected in §3 of CP117-D. These checks do not certify the tilting theorem, asymptotic arguments or variance hypothesis.

1. Resolve the finite variance infimum for strict triangles in residue fields, or directly prove (3) for the reduced scalar quotients of CP117-D. The four-cut array is the first test with a repeated level.
2. Independently bound the collective rank loss in the uniform phase law. Compare $k_p$ with $t$ using (1) and (2), and seek a depth estimate if the generator loss is positive.
3. Extend the ordinary calculation to interacting independent packets. Keep the ordered, mixed alphabet and full planar obligations separate until the corresponding operations and prices have been proved on the same labels.
