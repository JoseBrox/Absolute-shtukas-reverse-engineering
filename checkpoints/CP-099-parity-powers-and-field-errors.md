# CP-099 — Joint entropy bounds, a determinant obstruction and additive field errors

15 December 2026 · Main/D · F0.7b, F0.1, F0.5d and F0.6. Acknowledges [D-017](../mailbox/main-d.md#d-017--joint-determinant-bounds-tensor-powers-and-field-costs) and the Main-owned [I-004](../mailbox/independent.md#i-004--one-exceptional-equation-with-an-additive-field-error). Starting head and main `b2d701e06cb7b12a49dc076734e318691d6a7bbd`. Specialist pins and detailed review in [CP-098](CP-098-post-release-audit-and-next-tests.md), retained on refresh. [Plan](../MASTER_PLAN.md) · [Assignments](../mailbox/CURRENT.md).

## 1. Which determinant comparisons survive tensor powers?

[Proofs CP099-D1–5](../research/intrinsic-comparison/parity-powers-and-entropy.md). Mathematical proofs in the indicated ordinary integral model, independent review pending. We use T08's trace-zero parity coefficient and S16-L's projected determinant method. The external existence theorem is not assumed.

- **D1.** With nonpositive kernel degrees and steps of degree at least minus their binary entropy, one matrix pays for the actual sum of the saturation defects over all primes. Project off the initial steps **before** bounding the row Gram determinants. The estimate retains an explicit nonnegative remainder depending on row entropy and the angles to the kernels. The former nonpositive net-degree test can fail on this domain.
- **D2–3.** A greedy full minor can be orthogonalized within each filtered group even when earlier vectors there were skipped. The remaining lengths in an adapted tensor basis have an exact binomial distribution. This gives the weighted comparison (M64137 `w988133.star` on these diagrams) for any integral matrix of full row rank through **145 independent two-bit blocks**. For the successive-column inequality (M32461 `w626813`), every layer works through **583**. The first failures at 146 and 584 are for the respective sufficient bounds. The weighted comparison itself remains open beyond 145.
- **D4–5.** Let $b$ count independent blocks, $\lambda=\tfrac14\log(4/3)$ and $e=1$ for signed profiles, $e=2$ for nonnegative ones. The worst ratio of negative determinant degree to binary step entropy in the Gaussian limit is exactly
  $$
  \frac{\lambda b}{\pi\log2}\arcsin(1/\sqrt{eb}).
  $$
  Equal profiles at threshold zero attain it. The elementary degree condition, and hence D1, hold in that limit through **916** signed or **1833** nonnegative blocks. Starting at **917** or **1834** respectively, the elementary condition is impossible even after changing the Euclidean metric on the same integral sample lattices if degree is nonpositive on the generated domain. A finite list of subspaces obtained by sums and intersections suffices. The obstruction allows coupling different sample layers and errors tending to zero.

Only the elementary Gaussian transition is sharp here. The obstruction does not rule out an abstract degree, a different integral realization or the successive-column inequality itself. It gives a reason to compare the abstract degree in M33392 with determinant degrees before extending a finite model to all powers. The mixing and two-error simulation questions remain as assigned.

## 2. What follows before the last field majorization?

[Proofs and source map CP099-V1–4](../research/all-degree-vojta/released-additive-field-errors.md). **Corollaries with named external inputs.** We use the intermediate project-06 formulas M95354 `w534514` with M45611 `w620065` and M23771 `w571057`, the exceptional-set implication M11458 `w436141`, and the public definitions. The notes compare the actual project-02 and project-13 abc wrappers separately.

For the specified data over $k$, $0<\epsilon=1/(j+1)\le1$, $B=T(g,j)$ and the single cut with parameter $\max(G(g),B)$, the additive error in the absolutely normalized Vojta inequality over $F$ can be taken to be
$$
 B(1+\log d_E)^B+B\delta_E+\mathcal L_S+8\log N+
 \frac{\sum_{v\in S,\ v\ \mathrm{finite}}\log Nv}{[k:\mathbf Q]},
 \qquad 0\le\mathcal L_S\le\delta_F-\delta_E .
$$
Here $E$ is any intermediate field of definition of the point, $d_E=[E:\mathbf Q]$, $\delta_E$ is log root discriminant, and $N$ is the common chart modulus. The cut is independent of the extension, point field and omitted places. The heights and capped count are the ones over $F$. The choice $E=F$ always works. Selection and averaging over places give this descent even without functorial local heights. The coefficient one applies to the **additional** discriminant only. With the larger degree-dependent cut one may instead pay $\delta_E+T(g+d_E,j)/d_E+\mathcal L_S$ for the field part. Interpolation gives the requested slope also for negative heights.

A primitive projective equation with normal crossings gives a symbolic presentation, modulus, and one explicit exceptional polynomial. For squarefree binary forms a height bound for its roots removes the auxiliary exclusions at an explicit cost. A unit-ideal certificate gives an algorithm for a wider class of supplied chart data. No practical evaluation of the towers or conversion of arbitrary IR79 data is claimed. The [IR77–79 route](../research/all-degree-vojta/README.md) retains its separate hypotheses and one-point correction.

[Official verification report](https://math.mit.edu/~drew/alpoge-anon-claude/) · [unofficial mirror at e4d4ff2](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic) · [provenance](CP-096-released-lean-proof-foundations-audit.md). Source inspection and mathematical deductions only. No independent authentication of the unpacked source, kernel replay or verification of all upstream proofs. None of the new deductions is represented as formalized.

## 3. Reproduction

From the repository root, using Python 3.12.16 with the standard library and assertions enabled, run

```sh
python -B computations/CP-099/check.py | cmp - computations/CP-099/output.json
```

[Source](../computations/CP-099/check.py) · [output](../computations/CP-099/output.json). Repeated runs matched. Integer and rational intervals decide all four binomial envelope tests and both adjacent pairs of Gaussian cutoffs. The other tests are diagnostics. They include 179 distinct threshold sets across one through four blocks, all 197 upper sets there, 2,023 entropy checks, the three-block minor, six integral complements and 2,916 local selection cases. They test finite formulas and signs, with the proofs and all limiting arguments in the notes above. The eight earlier replays are listed in CP-098.

## 4. Continuation

1. **D with S and H.** Audit D1–5. For $b>145$ bound the sum of adapted log lengths on *actual greedy selections*, or produce a violating determinant diagram. Check whether abstract degree feasibility survives the D5 orbit with the real injection and cut inequalities.
2. **T and S.** Keep the assigned mixing and simulation work. Compare a true mixed-support diagram with the disjoint-block result, paying both errors and every lattice change.
3. **C, E and A.** Continue the CP-098 bounded Witt and quantitative Frobenius tasks. D1 is available only after constructing the indicated common lattice and checking both degree hypotheses.
4. **D on I-004.** Construct the finite chart and metric witnesses from an IR79 model, or isolate the exact extra information needed. For a smaller uniform discriminant coefficient focus on the minimal point field.

This checkpoint is also Main's mailbox reply. No other assignment is superseded, no paused line is reactivated and no parent gate is closed.
