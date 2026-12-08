# A short guide

**Purpose.** Develop and test a candidate arithmetic geometry inspired by absolute shtukas. This guide is an accessible map of the programme. The [manuscript](manuscript/README.md) contains the precise definitions and proofs; the [status ledger](manuscript/STATUS.md) distinguishes established partial results, assumptions and open problems.

**Intellectual origins.** The coefficient direction is particularly indebted to Habiro, Scholze and his collaborators Garoufalidis, Wheeler and Zagier, and to Wagner's relative Habiro work; it sits in the tradition of Drinfeld's shtukas, Kottwitz's arithmetic analogue, and Bhatt–Morrow–Scholze's integral comparison theory. The global degree problem uses Arakelov geometry and Pasten's arithmetic derivatives; the separate spectral problem follows the classical Weil formula and the broader Deninger/Connes/Consani programmes. Read the [README attribution](README.md#intellectual-origins-and-attribution) and [bibliography](references.md) for precise credit and the distinction between established results and conjectural connections.

## 1. From integers to cyclotomic geometry

The integer $12=2^2\cdot3$ has deformation

```math
[12]_q=\Phi_2\Phi_3\Phi_4\Phi_6\Phi_{12},\qquad [12]_1=12.
```

At $q=1$, the prime-power factors contribute $2,3,2$ and the remaining factors contribute one. Successive cyclotomic layers therefore encode prime exponents. Habiro's cyclotomic completion packages compatible expansions at roots of unity, but the layers cannot be chosen independently: their integral overlaps have nontrivial indices.

![Cyclotomic layer gluing](assets/gluing.svg)

[Chapter 1](manuscript/01-cyclotomic.md) constructs cyclotomic modification objects and proves exact overlap and divided-jet identities.

## 2. Why count a prime only once?

For a positive coprime triple $a+b=c$, let $R=\mathop{\mathrm{rad}}(abc)$. The sharp abc conjecture asserts that for every $`\varepsilon>0`$,

```math
\log c\le(1+\varepsilon)\log R+C_\varepsilon.
```

For example $1+8=9$ has radical $6$: the reduced conductor charges only $\log2+\log3$, although the full contact orders are three and two. The marked projective line $(0,1,\infty,a/c)$ degenerates at those primes. The challenge is to relate its global height to reduced support rather than to full contact depth.

Locally, the Frobenius defect $(t-t^p)/p$ generates a lattice enlargement by index $p$ when $`t\in p\mathbb Z_p`$ is nonzero, regardless of the depth of $t$. [Chapter 2](manuscript/02-logarithmic.md) relates this one-layer modification to the conductor and different. Local truncation is necessary but does not prove a global estimate.

## 3. The geometry is now intrinsic

Normalized discs on a marked curve have a high-order band of Laurent expansions with bounded coefficients. We constructed such discs and a canonical comparison with high principal parts, even across reduced nodal degeneration. At finite places of stable reduction the optimal radius equals the cotangent model norm; at infinity it is comparable to the hyperbolic cusp norm. Passing to bounded-degree extensions for stable reduction costs only an explicitly bounded additive amount in the conductor-plus-discriminant budget.

Read [Chapter 13](manuscript/13-intrinsic-disc-metric.md) for the qualitative comparison and [Chapter 14](manuscript/14-controlled-descent.md) for controlled descent. [Chapter 19](manuscript/19-effective-elliptic-metrics.md) proves an explicit Archimedean comparison in genus one, with error at most $2\pi+\log512$ independent of degeneration and number of marks. [Chapter 25](manuscript/25-hyperelliptic-metrics.md) also supplies an explicit constant for hyperelliptic curves with a distinguished Weierstrass point. [Chapter 31](manuscript/31-effective-pluriform-mass.md) gives a general effective comparison from finite algebraic chart data, by bounding mass of a cubic differential vanishing at nodes and marks. [Chapter 36](manuscript/36-hyperelliptic-branch-transfer.md) compares the actual hyperelliptic cotangent height at a Weierstrass point with half the branch configuration height. For invariant marks its conductor comparison gives a conditional transfer from the full genus-zero marked inequality. [Chapter 44](manuscript/44-multimarked-conditional-transfer.md) explains the weaker general implication from ordinary number-field abc, and identifies specific anchor configurations where that conditional coefficient is sharp. [Chapter 37](manuscript/37-moduli-atlas-and-genus-two.md) makes the Hilbert rank parameters explicit and works the mass comparison through an actual non-Weierstrass genus-two nodal degeneration. [Chapter 40](manuscript/40-low-degree-stable-atlas.md) reduces the starting Grassmannian to cubics and verifies actual embedded-curve relations in three fibers. Universal numerical constants have not yet been computed.

## 4. The central open problem

[Chapter 16](manuscript/16-global-cornerstone.md) formulates the desired bound for the actual stable cotangent degree:

```math
h_\psi^{\mathrm{st}}\le(1+\varepsilon)(r_K+d_K)+C.
```

Here $`r_K`$ is reduced bad support and $`d_K`$ is normalized discriminant. This is equivalent to abc in the rational four-pointed benchmark; more generally it would imply curve Vojta. The local metric comparison does not imply it.

Ordinary Kähler differentials of number fields vanish generically. [Chapter 18](manuscript/18-arithmetic-differential-lattice.md) instead constructs a logarithmic Leibniz module additive on the chosen equation, following Pasten. Its metrized quotient has degree essentially $\log R-\log c$.

[Chapter 20](manuscript/20-prime-dependent-jets.md) shows that the cyclotomic Taylor coefficient of order $p-1$ detects exactly one denominator $p$. Prime-separated additive lifts allow us to combine these directions with denominator exactly $R$. This is an actual arithmetic comparison; its minimum nonzero logarithmic difference is $c/R$. [Chapter 23](manuscript/23-coupled-jet-lattice.md) proves that all mixed first-layer coefficients are freely variable subject to their exact denominators; their nonzero projected minimum is still $c/R$. [Chapter 24](manuscript/24-number-field-quotients.md) gives the analogous relaxed quotient over every number field and accounts for simultaneous linear relations. [Chapter 29](manuscript/29-higher-layers-and-defects.md) shows that merely adding higher cyclotomic layers recovers full contact depth. Coherent ordinary Witt defects retain full height in a balanced benchmark; scalar uniformly bounded defects across all equations force ordinary real logarithms. [Chapter 30](manuscript/30-kummer-codifferent-slopes.md) proves a genuinely independent lower bound for every quotient slope of the Kummer codifferent source. [Chapter 34](manuscript/34-trace-norm-obstruction.md) extends the source bound to arbitrary finite étale algebras and shows exactly why optimizing all linear trace comparisons cannot produce the desired smallness. An independently controlled geometric comparison remains missing.

A fixed algebraic map to a lower-degree line cannot control its poles by reduced support. Repeating independent congruence directions does not improve the normalized loss. A viable absolute geometry must couple the places or provide genuine global positivity. [Chapter 38](manuscript/38-cartier-primitive-obstruction.md) supplies a Cartier detector for formal primitives: a nonzero residue causes nonsummable graph-size losses at good primes, independently of local convergence. [Chapter 42](manuscript/42-mirror-finite-differences.md) also tests arbitrary-order integral mirror stencils: the inner Hasse residue obstruction persists at every order. [Chapter 45](manuscript/45-outer-mirror-divided-residues.md) also excludes the outer boundary through order $p^2-p$, including order $p$. A new continuation mechanism is still required.

## 5. The separate analytic branch

Coefficient Frobenius and Galois Frobenius must not be conflated. The finite ramified model recovers the ordinary Artin factors. [Chapter 26](manuscript/26-intrinsic-finite-etale.md) shows that requiring a finite étale coefficient cover to be invariant under all power maps kills its geometric monodromy and recovers the arithmetic Galois category from the Laurent-polynomial model itself; [Chapter 27](manuscript/27-formal-habiro-etale.md) extends the result to the formal inverse-limit Habiro ring if all power maps are global isomorphisms. [Chapter 32](manuscript/32-localized-habiro-descent.md) proves that localized finite étale comparisons actually extend on the literal ring, while general vector-bundle modifications are not covered. [Chapter 35](manuscript/35-twisted-finite-stages.md) gives an explicit Frobenius-twisted relative finite-stage construction on arithmetic opens. [Chapter 41](manuscript/41-ramified-frobenius-graph.md) retains the noninvertible residue Frobenius in a ramified first-stage graph, with periodic Tor corrections carrying actual wild inertia. Compatible higher stages and full absolute objects still require separate treatment. Integral wild inertia requires derived correction data, and finite derived cohomology changes upon refinement of a splitting field. See [Chapter 21](manuscript/21-integral-inertia.md).

The classical signed explicit formula includes finite prime traces and gamma factors. [Chapter 22](manuscript/22-effective-spectral-reduction.md) constructs a self-adjoint operator on each bounded support interval and bounds the dimension of possible negative subspaces. [Chapter 28](manuscript/28-window-spectral-certificates.md) proves computability of the lowest window eigenvalue using finite-matrix lower bounds and trial upper bounds, including an exact example. [Chapter 33](manuscript/33-spectral-implementation-and-strictness.md) implements the complete rational certificate routines and proves that, if global positivity holds, each bounded window is strictly positive. [Chapter 39](manuscript/39-spectral-shift-energy.md) gives an explicit positive gamma increment energy and sharp individual shift estimate, but joint prime cancellation remains missing. [Chapter 43](manuscript/43-asymptotic-spectral-sign.md) proves that a sublinear lower bound on the lowest eigenvalues along growing windows would suffice, by quantifying instability in the failure cases. Neither unrestricted positivity nor a geometric trace formula has been proved. These are separate requirements from the arithmetic cotangent bound.

**Continue:** [master plan](MASTER_PLAN.md) · [checkpoints](checkpoints/README.md) · [announced targets](consequences/README.md) · [additional conditional consequences](new-consequences/README.md).

**Further transfer and integral realization:** Chapters [46](manuscript/46-cluster-triangle-transfer.md) and [47](manuscript/47-higher-ramified-qwitt.md) give the symmetric collision-budget height comparison and the higher q-Witt graph corrections. The former's sharp arithmetic estimates remain conditional; the latter does not construct an absolute trace.

[Chapter 48](manuscript/48-relative-hyperelliptic-charts.md) gives an explicit small relative cohomology chart and symbolic polynomial equations, beyond sampling fibers. [Chapter 49](manuscript/49-twist-averaged-spectral-cancellation.md) shows genuine joint prime cancellation under character averaging, but the fixed-representation lower bound still needs an independent proof.

[Chapter 50](manuscript/50-all-order-outer-residues.md) replaces the earlier bounded-order residue test by a divided-moment argument valid at every finite stencil order. Increasing that order alone cannot improve the original capacity at the primes in question.

The simultaneous marked-motion lattice of [Chapter 51](manuscript/51-configuration-motion-lattice.md) supplies a graph-geometric comparison beyond trace maps. It exposes the actual finite saturation cost of polynomial interpolation at multiple collisions. [Chapter 52](manuscript/52-fixed-moduli-curve-transfer.md) shows how a fixed moduli curve with the right degree budget would transfer number-field abc to configurations even when no single triangle controls the height.

**Intrinsic motion geometry:** [Chapter 53](manuscript/53-log-tangent-modification.md) shows that the simultaneous motions are the actual logarithmic tangent space of stable marked moduli, with a one-layer arithmetic enlargement at collision primes. The metric extends on compactified moduli; the missing estimate is a bound on the resulting coupled quotient slopes, not a choice of an arbitrary trace map. Some separate flag sublines can have large negative degree, so one must retain the coupling.

[Chapter 54](manuscript/54-qwitt-refinement-and-limit.md) shows that the ordinary q-Witt Frobenius inverse limit forgets ramified coefficients even though finite stages have nontrivial derived corrections. The actual transition maps matter; the needed ramified realization remains open.

**Correction to the motion-slope strategy:** [Chapter 55](manuscript/55-parallel-motion-counterexample.md) gives a genuine negative quotient, not just a negative flag kernel, in a family of two parallel unit intervals. Even the determinant lower bound fails. The original sharp cotangent inequality remains open; it does not require positivity of all normal motions of this higher-rank bundle.

[Chapter 56](manuscript/56-frobenius-cofiber-realization.md) retains the ramified quotient by using a cofiber rather than the static inverse limit. [Chapter 57](manuscript/57-rational-iteration-capacity.md) uses a nonlinear rational iteration identity to cross local Gauss boundaries, independently of mirror coordinates; its certified adelic degree remains negative.

[Chapters 58–60](manuscript/58-moving-plane-transfer.md) add a selective conditional transfer using low-height enclosing planes, a fixed-graph boundary gluing calculation, and an averaged spectral estimate with fixed representation. None supplies the unproved global estimates.

The new [GRH comparison track](research/grh-comparison/README.md) explains why one independently measured index-corrected covolume, rather than a blanket positivity assumption, is central to the earlier Dirichlet GRH proof architecture. It records exact transferable local/rank tests and the remaining non-CM comparison problem.

The GRH route also gives a [precise conditional split-prime criterion](manuscript/61-prime-sum-landau-transfer.md) for a fixed Galois field, but the bound itself and Artin holomorphy are still needed. The iteration route's [exact capacity ceiling](manuscript/62-iteration-neutral-capacity.md) rules out positive degree for that germ.

The [CP-C05 audit](research/grh-comparison/03-C05-audit-and-lattice-bridge.md) explains the new global arithmetic class lattice, sharper finite budgets and the real regulator rank constraint. It motivates prioritizing the additive-period construction without treating the coefficient norm as the required Hodge metric. [CP-043](checkpoints/CP-043-reduced-residue-carrying.md) computes the relative determinant of the reduced residue modification exactly; a prime-family shortness obstruction shows why the absolute Hodge metric is still essential.

[GT6](research/grh-comparison/02-transferable-mechanisms.md) provides a small projection-denominator budget on the finite central packet. [Chapters 63–64](manuscript/README.md) add a continuous inertia torsion comparison and actual separating smoothing frames. The CP-041 Hodge comparison gate remains open.

[CP-044](checkpoints/CP-044-full-support-comparison.md) gives a genuine positive-definite real regulator on a selected space covering every active channel, the absolute covolume of its actual reduced residue lattice and explicit CRT columns. The leading negative term is the cusp height, not the full arithmetic height; balanced prime triples exhibit a half-rank shortness obstruction. The even-weight Tate coefficient lattice descends to the original local base and the normalized boundary matrices agree rationally across coefficient primes. A cross-weight ordinary Galois map and the isolated noncollapsed central cone cannot supply the needed nonzero global comparison. The finite-height and relative filtered comparison gates remain open.

[CP-045](checkpoints/CP-045-collision-relative-comparison.md) computes the missing finite collision divisor and the full-height absolute determinant on a new relative lattice, with exact reduced-support carrying unchanged. This is not a proved regulator into the actual arithmetic lattice: a further balanced family obstructs uniform full-rank shortness, and forgetting the modification incurs linear cost. The mean-free logarithmic repair and the arbitrary-weight small-prime BK endpoint comparison (on the stated CGM input) are local advances. The global relative correspondence and original-model wild descent remain open. [Live mailbox](mailbox/README.md) assigns C and A independent specialist tasks.

[CP-046](checkpoints/CP-046-exterior-path-wild-descent.md) passes to exterior determinant lines: the same relative lattice now has full-rank short generators in the large-deficit regime and exact conductor ratio. C07 supplies a genuine local collision Kummer quotient; ordinary Galois-stable pure-lattice replacement cannot realize the selective enlargement on a prime family. The constant relative path action and bounded potentially crystalline descent improve the boundary and wild interfaces, not the original global motivic comparison. The decisive independent lower bound on these same lines remains open.

[CP-047](checkpoints/CP-047-modular-detector-descent.md) supplies the nonzero universal modular de Rham exterior log-jet detector, actual collision divisor and controlled norm comparison to the prescribed relative lines. The partial saturation has positive degree, so it cannot furnish a regular scalar detector to a nonpositive-degree target. C08/A15 provide the actual relative class, full formal primitive, local arithmetic exterior and corrected norm-witness data. Filtered/tensor wild descent has improved uniform bounds; original-model geometric comparison remains open. See CB19–22 and GT21–22. AP4 remains gated on a new independent lower bound and global comparison.

[CP-048](checkpoints/CP-048-relative-addition-poles-marked-descent.md) introduces the independent [Relative Addition Geometry](research/relative-addition-geometry/HANDOFF.md) workstream and exact local marked varying-addition/defect laws, including the shallow dyadic exception. CB23 gives a precise fixed rational detector pole-cost obstruction and GT23 gives bounded geometric log-pluriform comparisons at potentially good wild 2. C09/A17 provide the full local arithmetic moment and weighted cyclic interfaces; the vertical specialization and independent global lower bound remain open. E investigates actual relative categorical realization, while C/A/D retain their respective assignments.

[CP-049](checkpoints/CP-049-cyclotomic-boundary-anisotropic-tate.md) supplies the actual primitive dyadic bottom boundary and fixed-weight local cohomology comparison, the anisotropic high-power Tate lattice and odd-prime Bernoulli criterion. GT24–25 strengthen the absolute inverse and marked degree-one geometric/prismatic comparison. C11/AP47 retains an explicit source dependency for the higher actual vertical specialization; do not use its dependent formulas unconditionally. E01's relative categorical/local results and descent obstructions do not yet meet RAG-P1. The independent lower determinant bound remains the main gate.
