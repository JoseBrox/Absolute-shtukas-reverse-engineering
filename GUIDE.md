# A short guide

**Purpose.** Develop and test a candidate arithmetic geometry inspired by absolute shtukas. This guide is an accessible map of the current programme; precise definitions and proofs live in the [manuscript](manuscript/README.md).

## 1. From an integer to a geometric object

Write $12=2^2\cdot3$. Its deformation is

$$[12]_q=\Phi_2\Phi_3\Phi_4\Phi_6\Phi_{12}.$$

At $q=1$, the factors $\Phi_2,\Phi_4,\Phi_3$ contribute $2,2,3$ respectively, while $\Phi_6,\Phi_{12}$ contribute $1$. Thus successive prime-power layers remember the exponents in an ordinary factorization. The Habiro completion packages compatible expansions at roots of unity; it does not make these expansions independent.

## 2. Why count a prime only once?

For $a+b=c$ with coprime positive integers, let $R=\operatorname{rad}(abc)$. The abc conjecture says that $\log c$ cannot be much larger than $\log R$, up to a constant and an arbitrarily small proportional error.

For example, $1+8=9$ has radical $6$. Multiplicity sees $2^3\cdot3^2$; the logarithmic conductor sees just $\log 2+\log 3$. For the marked line with $x=1/9$, degeneration occurs at these same two primes. The challenge is to relate its global height to that reduced degeneration, not to recover the factorization itself.

## 3. What is a local modification?

A lattice over $\mathbb Z_p$ is an integral model of a rational vector space. Enlarging $t\mathbb Z_p$ to $(t/p)\mathbb Z_p$ for nonzero $t\in p\mathbb Z_p$ has index $p$, irrespective of the valuation of $t$. This models one unit of logarithmic degeneration.

A Frobenius defect, $(t-t^p)/p$, generates precisely the enlarged lattice. On jets of weights $0,1,\ldots,N-1$ the index becomes $p^{N(N-1)/2}$. The determinant of the graded jet bundle has the same triangular coefficient. This numerical match is promising, but it does not produce a global inequality on its own.

## 4. What has actually been proved here?

![Two cyclotomic layers meet over a thickened characteristic-p point; a global integral section must agree on their overlap.](assets/gluing.svg)

The cyclotomic layers have nontrivial overlaps. We compute their exact integral gluing indices, even for thickened layers. For instance, the two rings corresponding to $q=1$ and to primitive $p$-th roots can be joined only when their values agree modulo $p$. At deeper layers the overlap is a thicker finite scheme.

We also compute the best possible determinant bound for a freely chosen integral map of rational adelic lattices. It depends only on their covolumes. Applied to the naive abc interpolation proposal, it is exactly equivalent to abc; it provides no independent way to prove abc.

We now construct normalized Laurent-series discs on smooth pointed curves of every positive genus, including marked points. At a place of smooth, separated reduction, Riemann–Roch supplies the required pole orders integrally; elsewhere explicit implicit-function estimates give a sufficiently small disc. The converse is also useful: two consecutive normalized pole orders force an embedded complex disc of radius at least one eighth in the given coordinate. These results calibrate a genuine geometric ingredient of the sharp Mordell target. They do not yet bound the global disc height by its conductor.

A canonical map from functions with bounded poles to their high-order principal parts is now proved invertible at every smooth pointed curve, even at Weierstrass points. At good finite reduction it is integral. More strongly, at a proper flat model with geometrically connected reduced special fiber and a smooth marked section, it is still integral in the entire high pole band. The proof uses the fact that a holomorphic differential has only $2g-2$ zeros: its first $2g-1$ Taylor coefficients determine its entire integral norm on the residue disc. The bounded-disc condition gives local differential estimates at finite places as well as infinity. These results identify a meaningful geometric comparison rather than merely choosing a determinant map. The integral stabilization theorem also works in equal characteristic zero. It lets us extend normalized high-pole functions across complex degenerations after a proper modification of the parameter space. On compact sets in stable families this gives a uniform upper bound for disc height in terms of the usual cotangent-line metric, plus a bounded error. The reverse bound is now supplied by the intrinsic hyperbolic cusp metric at infinity and the minimal Berkovich skeleton at finite places. Chapter 13 proves a uniform two-sided comparison up to a bounded error, invariant under extension of the number field. The missing global conductor bound for the cotangent height is unchanged.

For a projective line with four marked points, an independent calculation shows that the optimal local embedded-disc radii already encode the ordinary height of the cross-ratio, up to a universal constant. Bounding their global cost by the reduced conductor is equivalent to abc. The remaining global step therefore cannot be supplied by local radius estimates alone.

These are useful constraints on the definition we seek.

## 5. What must be constructed next?

A geometric comparison between local divided-jet models and an Archimedean realization, with independently specified metrics, compatible integral descent, and a nonvanishing/positivity argument. The expected bound must be proved without assuming abc or Vojta in that proof. Separately, a genuine cohomological realization must identify a trace formula with actual arithmetic L-functions. We now have a finite Galois test model: coefficient Frobenius acts on the deformation variable while Galois Frobenius acts on a separate local system. It reproduces the Artin Euler factors, including noncommuting examples, but the infinite product has no supplied global cohomological interpretation.

**Reading order:** [cyclotomic foundations](manuscript/01-cyclotomic.md) → [logarithmic geometry](manuscript/02-logarithmic.md) → [global comparison](manuscript/03-global-comparison.md). For geometric examples, see [pointed elliptic discs](manuscript/05-pointed-elliptic-discs.md) and [general marked discs](manuscript/06-marked-discs.md), [principal parts and Gauss comparison](manuscript/07-principal-parts.md), and [four-pointed radius benchmark](manuscript/08-radius-benchmark.md), and [integral stabilization](manuscript/09-integral-stabilization.md), and [uniform family comparison](manuscript/10-family-comparison.md). For the effective genus-zero benchmark and the analytic test, see [weak conductor bounds](manuscript/11-effective-benchmark.md) and [finite Galois realization](manuscript/12-finite-realization.md). For applications, see [consequences](consequences/README.md). For the exact open tasks, see [MASTER_PLAN.md](MASTER_PLAN.md).

**Intrinsic metric update:** [Chapter 13](manuscript/13-intrinsic-disc-metric.md) reconstructs the smooth proper model from the formal affine definition of good reduction and identifies its local disc radii. The central target is now a bound for an actual stable cotangent-line degree, not a freely assigned metric.

**Controlled descent update:** [Chapter 14](manuscript/14-controlled-descent.md) gives an explicit bounded-degree field on which the marked curve has stable reduction everywhere. Its conductor-plus-discriminant budget increases by at most a constant depending on genus and number of marks. Thus passing to stable models does not weaken the sought sharp leading coefficient. [Chapter 15](manuscript/15-effective-charts.md) gives a terminating exact procedure for uniform analytic radii when the algebraic atlas and metric are supplied.

## The cornerstone after the metric construction

[Chapter 16](manuscript/16-global-cornerstone.md) isolates a global upper bound for the intrinsic stable cotangent degree by $(1+\epsilon)$ times the normalized reduced conductor plus discriminant, with a uniform additive constant. This is still open. It includes abc on the four-pointed line and implies fixed-curve Vojta through the moving-mark cotangent line. A new obstruction proves that a fixed rational algebraic comparison to a smaller-degree target cannot control its finite-place distortion by reduced support; the direct Frobenius and cyclotomic deformations also fail the required size tests. The remaining proof must therefore use genuinely arithmetic global information. A separate spectral positivity theorem is required for the analytic branch.

**Analytic update:** [Chapter 17](manuscript/17-ramified-spectral.md) recovers the exact ramified inertia-invariant Artin local factors and includes the classical gamma factors in the global explicit formula. A signed positivity criterion is proved, as is a lower bound that gives positivity on a finite test-support range for specified representations. The unrestricted inequality and a geometric explanation of the trace are still missing.

**Arithmetic differential update:** [Chapter 18](manuscript/18-arithmetic-differential-lattice.md) replaces ordinary rank-zero Kähler differentials by a Leibniz module additive on one equation. The associated quotient has a computable degree whose negative part measures the gap between height and reduced conductor. It clarifies why an independent global positivity principle remains essential.

**Explicit metric update:** [Chapter 19](manuscript/19-effective-elliptic-metrics.md) removes the qualitative compactness constant in genus one, using explicit bounds for the Weierstrass elliptic functions. The result is uniform even as the lattice degenerates or marked points approach one another.

**Prime-dependent jets:** [Chapter 20](manuscript/20-prime-dependent-jets.md) shows that the first cyclotomic Taylor coefficient detecting $p$ has order $p-1$ and denominator $p$. Combining these directions cancels full contact depth down to the reduced conductor, but the minimal nonzero global comparison is still $c/\operatorname{rad}(abc)$. This is precisely where new arithmetic positivity is needed.

**Integral ramification update:** [Chapter 21](manuscript/21-integral-inertia.md) explains the failure of averaging at wild inertia and computes the exact correction by group cohomology. It distinguishes finite quotient cochains from intrinsic continuous inertia cochains; neither distinction may be skipped in a genuine absolute realization.

**Spectral operator update:** [Chapter 22](manuscript/22-effective-spectral-reduction.md) shows that on each bounded test-support interval only finitely many independent negative directions are possible. A uniform positive bound holds after imposing enough moment conditions. This narrows the analytic question but does not establish that the remaining spectrum is nonnegative.
