# Absolute shtukas: reverse engineering

**An attempt to reverse-engineer the absolute shtukas theory**

An independent research programme in arithmetic geometry. We work backwards from strong announced arithmetic inequalities and ask what geometric structures could explain them together. The objective is a theory with independently provable foundations, not a relabelling of its desired consequences.

![Research architecture: cyclotomic deformations and local logarithmic geometry feed a proposed global comparison; applications depend on its proof.](assets/architecture.svg)

## Why this problem?

Over a finite field, a shtuka is, roughly, a vector bundle together with a Frobenius identification away from specified modifications. Such objects encode powerful links between local arithmetic, geometry and global arithmetic. What could play a comparable role over the integers, incorporating all primes and the Archimedean place?

A December 2026 [announcement and statement-only release](references.md#motivation-and-statement-release) reports a candidate notion of absolute shtukas together with major arithmetic results. The release gives Lean formulations, not complete proofs. It is an important source of targets, not evidence that the present construction is the announced one. We assume intended statements only in explicitly conditional investigations. We neither assert that the announcement has been verified nor claim to reconstruct its unpublished definition.

## A small example

The integer $n$ has a cyclotomic deformation

$$[n]_q=1+q+\cdots+q^{n-1},\qquad [n]_1=n.$$

The identities

$$[mn]_q=[m]_q[n]_{q^m},\qquad [n]_q=\prod_{d\mid n,\ d>1}\Phi_d(q)$$

encode divisibility by means of divisors in a characteristic-zero polynomial ring. Prime powers correspond to successive cyclotomic layers. Local logarithmic geometry, in contrast, charges a prime only once. Reconciling those two viewpoints, while controlling the Archimedean metric, is a central question.

~~~mermaid
flowchart TD
    A["Integers and number fields"] --> B["Cyclotomic / Frobenius deformations"]
    A --> C["Adelic logarithmic geometry"]
    B --> D["Integral layer gluing and divided jets"]
    C --> E["Conductor, discriminant, metrics"]
    D --> F["Global comparison: OPEN"]
    E --> F
    F -. "arithmetic route" .-> G["abc, Vojta, effective heights"]
    F -. "additional cohomology needed" .-> H["Trace formulas and L-functions"]
    G -. "separate derivations needed" .-> I["Effective arithmetic and applications"]
~~~

The dashed arrows are research goals, not established implications of our construction.

## Start here

| Reader | Route |
| --- | --- |
| Curious mathematician | [Short guide](GUIDE.md) |
| Researcher | [Manuscript index](manuscript/README.md), then [the P0 comparison problem](manuscript/03-global-comparison.md) |
| Looking for applications | [Consequences and target catalogue](consequences/README.md) |
| Contributor | [Master plan](MASTER_PLAN.md), [workflow](WORKFLOW.md), [agent instructions](AGENTS.md), [checkpoints](checkpoints/README.md) |
| Reproducing computations | [Exact checks](computations/README.md) |
| Checking a claim or citation | [Status ledger](manuscript/STATUS.md), [references](references.md) |

## Current mathematical status

- **Proved in the notes:** a cyclotomic modification category and Tate examples; exact divided-jet identities; an integral gluing theorem for thickened prime-power cyclotomic layers; the logarithmic different identity in towers; explicit normalized local discs on smooth pointed and marked curves of arbitrary positive genus; an intrinsic principal-part comparison, with no exceptional points in the high pole band and exact integral descent even on reduced nodal models; complex and non-Archimedean local pluriform estimates; a uniform one-sided disc-to-cotangent metric comparison over compact sets in stable families; exact determinant minimization for rational adelic lattices.
- **A limitation proved, not merely suspected:** the initial bare adelic interpolation criterion for abc is equivalent to abc, as is a reduced-conductor bound for the optimal embedded-disc height of four-pointed projective lines. A genuine proof needs geometric constraints on the comparison, not just determinant identities or arbitrary metrics.
- **Conditional:** consequences of the announced intended inequalities, including effective height bounds, an application to greedy prime assignments, and a fixed-sextic height argument relevant to explicit Diophantine definitions.
- **Open:** the intrinsic global comparison/positivity theorem, an absolute descent category realizing nonabelian Galois representations, and a cohomological trace formula. A finite Galois descent test now realizes noncommuting Artin Frobenius separately from coefficient Frobenius, and gives the local Euler factors and a regularized determinant on the half-plane of absolute convergence of the higher-power terms. A global trace/positivity theorem is still absent. No major announced conjecture has been independently proved here.

See the [master plan](MASTER_PLAN.md) for proof priorities and acceptance tests. The notes are written to be audited; elementary results may be classical or consequences of known techniques, and no priority claim is made.

## Collaboration and license

We welcome rigorous corrections, counterexamples and independently checked proofs. Read [WORKFLOW.md](WORKFLOW.md) before opening a pull request. Original repository material is licensed under [Creative Commons Attribution 4.0 International](LICENSE). Third-party works and linked statement files retain their own licenses; they are not redistributed here.

**Latest foundation:** [Chapter 13](manuscript/13-intrinsic-disc-metric.md) proves the qualitative two-sided comparison with the stable cotangent metric, including potential stable descent. The sharp global cotangent-degree estimate and the independent analytic trace theorem remain open.

[Controlled stable reduction](manuscript/14-controlled-descent.md) now gives a bounded-degree extension and an explicit additive bound for its conductor/discriminant cost. [Effective charts](manuscript/15-effective-charts.md) gives a terminating scale-bound algorithm given finite algebraic presentations. Neither supplies the missing global positivity theorem.
