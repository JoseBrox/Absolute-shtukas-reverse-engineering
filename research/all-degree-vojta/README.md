# Vojta-type inequalities over number fields of arbitrary degree

**15 December 2026 · [Released formulas and Main's refinements](released-additive-field-errors.md).** CP099-V derives additive field errors from the project-06 intermediate theorems, including one exceptional set independent of the extension, point-field descent, explicit projective data and an exceptional equation. The proof distinguishes the source's local truncation from geometric contact counting. The historical IR results below are a separate route with different dependencies. [Provenance](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md).

**Research results IR77–79 · 13 December 2026**

We extend the intermediate methods of OpenAI's December Vojta manuscript to number fields of unrestricted degree. The key advance is a **single exceptional algebraic locus for all degrees**, with a subpower error in the field degree. An effective version computes the locus and constants by proof search.

> **Scope.** These results assume specified intermediate tensor-comparison, Witt-packet and geometric-witness theorems from the December manuscripts, not their final Diophantine inequalities. The new deductions have received scoped independent review; the complete external proofs have not been independently certified here.

**Foundation boundary (CP-086):** This is an external conditional tensor-method transfer programme with independent new deductions, not an asserted proof of the intrinsic absolute-shtuka foundation. [F0.7b](../intrinsic-comparison/README.md) seeks a genuine native realization that could make the relevant tensor theorems apply to original arithmetic objects; until such a realization is proved, this dossier remains distinct. No external general comparison is adopted as a P0 axiom.

## How the results compare

The cited OpenAI Vojta theorem fixes a degree ceiling. IR77–79 remove that ceiling with a conditional subpower loss. The separate released all-degree bound has polylogarithmic degree dependence. Compare each formula with its own normalization, hypotheses and exceptional set.

| Result | Degree range | Exceptional locus | Error allowance | Effectivity |
| --- | --- | --- | --- | --- |
| [OpenAI, Theorem A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L245-L295) | Bounded | May depend on the ceiling | Discriminant + constant | Proof search |
| [This work](../independent/81-effective-degree.md) (conditional) | All degrees | One common locus | Subpower degree loss | Proof search |
| [Alpöge, Anonymous and Claude, project-06](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements) | All degrees | One common locus | Polylogarithmic times one plus log root discriminant | Explicit relative to data and modulus |
| [CP099-V from the intermediate bounds](released-additive-field-errors.md) | All degrees | One common locus | Additive polylogarithm and discriminant, with descent | Explicit equation and modulus for the stated projective inputs |

Why is a common exceptional locus important? Separate exceptional subsets for each degree ceiling may have a Zariski-dense union. The bounded-degree theorem therefore does not automatically give the same geometric exclusion for all fields.

## The mathematical statements

Fix a smooth proper integral variety X of positive dimension n over a number field K, a reduced divisor D with geometric normal crossings, a big line bundle A, an omitted set of places S, and a positive tolerance ε. Fix the height and model presentations. For each finite extension F of K, define the absolute field degree and logarithmic root discriminant:

```math
d=[F:\mathbb{Q}],\qquad \delta_F=\frac{\log|\mathrm{disc} F|}{d}.
```

The inequality takes the form

```math
h_{K_X+D}(x)\le N_S^{(1)}(D,x;F)+\varepsilon h_A(x)+\mathcal{E}(F).
```

Here the left-hand side is the logarithmic canonical height. The truncated counting function charges each finite prime of contact with D once. All heights and counts are absolutely normalized. The field error is the additional allowance, beyond the truncated count and the height tolerance.

Each result below supplies a single proper closed K-subset Z containing D, independent of F. The inequality holds outside Z for every finite extension F of K, including nonminimal point fields.

### IR77 — Uniform qualitative estimate

Put

```math
R=1+\log(2d),\qquad E_F=R+\delta_F.
```

There are fixed positive constants C and C′ and an integer s ≥ 2 for which the field error is

```math
\mathcal{E}_{77}(F)=C'E_F\exp\left(\frac{CR}{(1+\log(2+R))^{1/(2s-2)}}\right).
```

[Read the proof of IR77](../independent/79-growing-degree.md) · [Uniform transport lemma](../independent/79a-uniform-transport.md)

### IR79 — Effective estimate

For positive rational ε and the finite input conventions of the theorem, a proof-search algorithm computes the exceptional locus and positive integers b and C. Its field error is

```math
\mathcal{E}_{79}(F)=CE_F\exp\left(\frac{R}{L_{2n-1}(R)^{1/b}}\right),
```

where

```math
L_0(R)=R,\qquad L_{j+1}(R)=1+\log(2+L_j(R)).
```

[Read the proof of IR79](../independent/81-effective-degree.md)

### What these errors mean

In both cases the degree-dependent loss, after removing the factor one plus the logarithmic root discriminant, grows more slowly than every positive power of d:

```math
\frac{\mathcal{E}(F)}{1+\delta_F}=o(d^\eta)\qquad(\eta>0,\ d\to\infty).
```

This is uniform in the discriminant. For comparison, OpenAI's bounded-degree error and Alpöge's all-degree target are respectively

```math
\delta_F+C_r,\qquad C(1+\delta_F)(\log(2d))^B.
```

The constant Cᵣ in the first estimate may depend on the prescribed relative degree ceiling r. Alpöge's polylogarithmic target is stronger than our subpower estimate and requires further uniformity and explicit quantitative control. In particular his all-degree statement fixes the locus and exponent before the choices of omitted places and heights. See the [comparison with the announced statements](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/53-december-audit.md).

## What is new in the proof?

1. **IR77 — Uniform transport and convexity.** Small polynomial alphabets are transported into the full ring of integers with controlled heights and ranks. A new convexity argument on the decoded error tensor removes a dimension-dependent cost, permitting the number of short generators to grow with the field degree.

2. **IR78 — One-point Witt correction.** A trace-dual short-row construction produces a nonvanishing certificate even when the tested derivatives of the original Witt section all vanish at the point. Small integral combinations of both coordinate blocks preserve the height saving.

3. **IR79 — Two height scales.** Separating the field of chart coefficients from the field used for short-row transference makes it possible to run a proof-search termination argument uniformly over arbitrary fields.

## What does effectivity mean here?

Proof-search effectivity establishes that an algorithm enumerating exceptional equations, constants and proofs will terminate with a valid answer. This is stronger than existence alone, but does not give a numerical complexity bound. As in OpenAI's Vojta theorem, no practical running-time bound is supplied. Our proof search has not been implemented on an input variety, and effectivity of IR77's stronger qualitative rate is not established.

## Proofs, reviews and sources

- [IR77: qualitative estimate](../independent/79-growing-degree.md) · [Standalone transport proof](../independent/79a-uniform-transport.md) · [IR77 audit](../independent/79b-transport-review.md)
- [IR78: one-point correction](../independent/80-single-point.md)
- [IR79: effective estimate](../independent/81-effective-degree.md) · [Numerical witness and proof-search hypotheses](../independent/81a-transfer-models.md) · [Variable-tolerance transport](../independent/81b-simulation-scales.md)
- [Independent mathematical review and refinements](../independent/81c-review-and-refinements.md) · [Integration checkpoint and reproducibility](../../checkpoints/CP-S05-IR77-79-reviewed-transfer.md)

The direct external inputs are OpenAI's pinned manuscripts [The abc conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex), [Vojta’s conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex) and [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex). The proof files specify the individual lemmas used, classical geometric inputs and remaining verification requirements.

**Next mathematical goals.** Improve the discriminant coefficient at the point field and convert general IR79 input to a certified released presentation. On the independent route, seek a proof of polylogarithmic field dependence using only its stated inputs.

**CP-083 restricted field advance:** [Normal-filtration subfield specialization](CP083-normal-filtration-towers.md), on the conditional IR60 inputs, gives a polylogarithmic field cost for arbitrary intermediate fields of fixed-prime bounded-rank division-field composita, measured in the intermediate field itself. [External foundation inference audit](CP083-external-foundation-audit.md) checks the W residue/convexity interface on ACH A.1; the full external proof chain remains under review. No unconditional or general polylogarithmic claim.

**CP-084 generator refinement:** [short-house relative generators](CP084-short-relative-generators.md) improve the conditional IR60 tower cost for growing relative degree bounds, using elementary Minkowski house-ball minima. Fixed-prime cubic-log cost and conditional scope unchanged; general polylogarithmic transport remains open.

**CP-085 controlled-tower advance:** [Support S07-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/controlled-towers.md) and [Main's intermediate-field adaptive refinement](CP085-local-adaptive-tower-cost.md) give conditional proof-search effective supplied-tower costs, including polylogarithmic costs on the fixed-prime bounded-rank division subfield class. They retain the additional uniform finite Fourier and geometric/encoding hypotheses of S07. [Multivariate horizontal sampler and corner obstruction](CP085-multivariate-horizontal-transport.md) isolates a new transport step and its limitation for general primitive fields. No unrestricted polylogarithmic claim, actual implemented search or complete external proof-chain verification.

**CP-S11 fixed-cut progress (adopted in CP-087):** [C1–C4](CP-S11-fixed-cut-approximation.md) replace two actual IR79a A1 arithmetic estimates by elementary common-minor product-formula inequalities on each fixed flattening, with simultaneous local approximation and actual size hypotheses. The final selector requires both a strict surplus and rank saving on the same array; the horizontal cut lacks the surplus, the vertical cut lacks the established saving, and weighted log cut ranks fail the needed sum rule. No complete A1, line reduction or unrestricted polylogarithmic estimate is inferred. This remains the separate external conditional transfer.

**CP-088 / S12-C:** [Actual local decoder counterexample](CP-S12-selector-counterexample.md) rules out deducing a selector-cut rank saving from only the local discrepancy/decoder tests. It has arbitrarily small horizontal discrepancy fraction while retaining full selector-block error rank. The example does not satisfy the global arithmetic simulation/negative signed-height conditions; it does not refute IR79a. Additional arithmetic packet structure or the actual verified planar comparison is required. Native joint pressure is a different restricted local comparison and does not supply the missing global selector. No change to conditional all-degree status.

**CP-090 scope:** new native conductor/evaluation comparison theorems on actual finite Tate/root-group multiplication tensors do not yet realize the actual external IR79a polynomial/placed tensor packet, solve the S12-C selector obstruction, or improve unrestricted conditional field transport. Keep the existing IR77–79 hypotheses and conditional status. No uncharged application of the native restriction theorem.
