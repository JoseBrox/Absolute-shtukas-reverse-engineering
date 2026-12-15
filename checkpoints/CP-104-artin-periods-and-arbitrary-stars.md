# CP-104. Artin orders, periods and arbitrary tensors on stars

15 December 2026 · Main/D · F0.7a and F0.7b · [Master plan](../MASTER_PLAN.md) · [Current assignments](../mailbox/CURRENT.md) · [Previous checkpoint](CP-103-witt-frobenius-and-tree-comparison.md)

Acknowledging D-019 at starting main [a74bb5d](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a74bb5d03edefc8110ef6c223865313533be3dcb). Main only. Specialist dependencies remain at [CP-098](CP-098-post-release-audit-and-next-tests.md), with S-020 on demand. No approval or merge. Proofs presented for review, no independent review or kernel check here.

## The principal result to audit

The proposed [CP104-S/H proof](../research/intrinsic-comparison/arbitrary-star-laws.md) gives the product and block laws for **every** tensor on a fixed star and a simultaneous height bound without correction. It includes any fixed Euclidean triangle, with all its subsets. This strengthens the internal scope of CP103-C and CP103-T. It does not improve the spatial generality of OpenAI's result.

In detail, for arm lengths $c_i$, scale $\lambda>0$, finite places with $v(p)=\log p$ and geometric value $H$ obtained by trivial valuation, the proposal is
$$
 \begin{aligned}
 P_v(T)&=\inf_{g\ \mathrm{integrally\ reversible}}
       \max_{\mu\ \mathrm{on\ supp}(gT)}
       \left(\sum_i c_i h(\mu_i)-\lambda\mathbb E_\mu v((gT)_x)\right),\\
 P_v(T\boxtimes U)&=P_v(T)+P_v(U),\\
 P_v(\oplus_{b,S}T_b)&=\operatorname{soft}_{W(S)}(P_v(T_b)),\\
 0&\le\sum_{v\ {\rm finite}} n_v(H(T)-P_v(T))\le\lambda h_\infty(T).
 \end{aligned}
$$
Use algebraic-closure bases. The last line requires a nonzero integral number-field tensor. The soft parameter is the sum of the active arm lengths on a set of at least two sites, zero for a singleton. For three sites take half the sum of the incident distances minus half the opposite distance. The regularized cost of finite Witt laws equals this optimization at a discrete local place. The valuation-independent support theorem has substantial precedents. See [references](../references.md#cp-104). The proof uses Barez's method and standard invariant theory, not either external adelic comparison theorem.

The distinction between two steps in the proof is essential. The local certificate uses balanced initial tensors and tensor powers. The simultaneous estimate uses integral minors in the **original** coordinates and permutations retaining nonzero evaluation. For a maximal-entropy witness of a given coefficient, all one-box transfers vanish. On one leg with row lengths $\ell_i$ and column heights $b_j$ the fraction of surviving permutations is at least $\prod_i\ell_i!\prod_j b_j!/N!$. Exactly that factor occurs in the mean-square upper bound up to polynomial losses. Conditioning on survival leaves a subexponential cost simultaneously on all conjugates. Sections 9–10 give the full argument including the place law. Review the proof before relying on this as an established foundational theorem.

## Two different application tests

[CP104-A](../research/intrinsic-comparison/artin-and-periods.md) traces the Artin wrapper through the prime estimate, logarithmic derivative, packet approximation and positivity contradiction. It compares with the pinned OpenAI ERH, Schanuel, Hodge and monodromy arguments. MIT reports passing checks on the released Artin target. The preprint proof chains were not independently verified here.

- **Artin.** Assuming ERH for the top field and the classical explicit formula as in OpenAI, the centered four-phase statistic of Section 3a satisfies $E_T/T^2\to-|G|n_\chi/(4\chi(1)^3)$ for each nontrivial irreducible. A strict liminf bound below $|G|/(4\chi(1)^3)$ would suffice. The missing geometric input is a one-sided estimate with that accuracy. The four-phase average reduces to two, or to one for a non-self-dual character. Removing prime powers requires a Frobenius–Schur correction at zero. An exact example on $A_5$ defeats even proper-subgroup positivity as an abstract deduction. It is not a realizable pole construction.
- **Schanuel.** Marked relative paths, conjugate Hodge transport, rational orbit spans after base change and mean transverse order over moving sheets are distinct demands. The dyadic simplex gives exact saturation data for an open orbit chart. No passage to the requisite analytic family is proved here. Neither direction of nontransfer is an impossibility theorem about the two research programmes.

## Other advances and boundaries

- [CP104-P](../research/intrinsic-comparison/planar-and-completed-tests.md) recovers all planar widths, treats crossing products by integrated Smith profiles and characterizes exactly when that comparison respects a block sum. A separate proof gives the CP103-C diagonal formula. The two-wire example refutes the old tree lower certificate on the square, with normalized rank budget tending to zero. The universal square law stays open.
- [CP104-R/D](../research/intrinsic-comparison/planar-and-completed-tests.md) realizes all chains within finite alphabets and products, countable completion, compatible Gaussian readings, powered joint ranks, a weighted comparison and a degree with tail control. The same scalar events work in every characteristic. Factor-mixing permutations break the commuting realization. The prime and depth estimates apply to integrable rational fibers and uniformly integrable families. No unrestricted released system is asserted.
- [CP104-N/J](../research/intrinsic-comparison/newton-jets-and-vanishing.md) gives Gauss coefficient recovery and the nested height estimate without tightness on stars, using CP104-S/H. Identification of the full-period small-slab analytic label with one residue coefficient uses the external analytic theorem. It does not construct the window probes.
- [CP104-V](../research/intrinsic-comparison/newton-jets-and-vanishing.md) gives the complete integer and norm-factor null recursion at every fixed depth on rational charts satisfying an explicit denominator and height budget. All sufficiently large primes work. This uses the chart identities, actual point and Witt operations. It does not assume the release's general vanishing theorem. Unrestricted vanishing and the ensuing Diophantine applications remain open here.

**Removal test.** The Witt tower realizes the labels, integral changes, finite losses and arithmetic substitutions. One can rewrite the star proof in valuation-ring language after reconstruction. The placement data, support optimization, determinant selection, Gaussian realization and the period comparison are not forced by a bare cyclotomic modification. CP104-V needs neither CP104-S nor the Gaussian system. A common realization of several operations is useful, but a derivation of the two full theories has yet to be constructed.

## Reproduction and limits

From the repository root with Python 3.12.16 and the standard library,
```sh
python computations/CP-104/check.py | diff -u computations/CP-104/output.json -
```
[Code](../computations/CP-104/check.py) and [recorded output](../computations/CP-104/output.json). All 59 subgroups of $A_5$ were enumerated, with a negative convolution eigenvalue and all 58 proper restrictions checked exactly. The square was checked modulo 2, 3, 5 and 7. Other checks cover 36 dyadic determinants, 120 shear systems in characteristics 2, 3, 5 and 101, 3,001 signed vectors for the nonzero count across eight diagrams, and eight rational chart budgets. On the largest diagram test only vectors with up to three nonzero ballot coordinates. No numerical estimate enters a proof. Tests cannot certify the invariant theory, the arithmetic limit, the full release or the preprints.

## Ordered continuation

1. **Verify the arbitrary-star proof.** Check the modular lifting argument, tied probabilities, finite-precision lower bound, then the nonzero witness count and simultaneous selection. Test whether the strict entropy saving of the tight case persists for any larger class.
2. **Solve the remaining square problem.** Prove or disprove the regularized lower bound for two diagonal wires first. The tree certificate fails even with a fixed positive replacement constant. Then treat arbitrary four-site tensors and coherent placement extensions.
3. **Construct the missing entropy action.** Retain the joint rank and power identities but allow a permutation mixing two bits and their parity. The commuting model fails by a three-vector inequality. Use a genuinely noncommuting realization with controlled change of integral lattices.
4. **Control degree through that change.** Prove uniform integrability of the actual local index losses or a substitute on the required powered families. Rank convergence and bounded mean height alone fail.
5. **Recover analytic jets internally.** Construct the small-slab probe and its cost before using the finite label bijection. Then treat short windows, multiple windows and cancellations across different specializations.
6. **Finish the arithmetic application.** Close project-11 vanishing for the residual divisors in M41697, then test the field estimates. In parallel at the level of definitions, keep both the centered Artin correlation with its numerical threshold and the moving-sheet period comparison as acceptance tests. No additional standing agents.
