# Absolute shtukas: reverse engineering

We are developing an arithmetic geometry in which the same object can be studied at every prime and over the reals. The goal is to **derive** arithmetic comparisons inside that geometry, not simply match numbers or terminology from different theories. This is an open research programme.

## Start here

| If you want to understand... | Start with... |
| --- | --- |
| The sixteen words, their three groupings, and why the same labels matter | [Original foundations guide](GUIDE.md) |
| How values of equations can determine ranks and arithmetic | [Equation-first foundations guide](research/foundations-rebuild/GUIDE.md) · [PDF](research/foundations-rebuild/GUIDE.pdf) |
| The proofs and their hypotheses | [Two PDF and LaTeX editions](manuscript/print/README.md), [Markdown manuscript index](manuscript/README.md), and [proof status](manuscript/STATUS.md) |

## Two routes toward the foundation

- **Original marked geometry.** Start with the same sixteen four-bit words and preserve their named observations and actual maps. [Chapter 65](manuscript/65-witt-frobenius.md) treats the original coefficient object and its two marked modifications; the [condensed Witt work](research/condensed-witt/README.md) tests their behavior in families. It has not yet recovered the original lattice intrinsically.
- **Equation-first rebuild (AP-007).** Start with scores for systems of equations and recover ranks by measuring how the scores change. The rebuild now constructs a starting plane under stated inputs and uses the same labelled arrays for prime measurements. Identifying those arrays with the original named maps is a separate task.

## What works, and where it stops

- **Native comparisons work on specified objects.** The [balanced product](research/intrinsic-comparison/sixteen-letter-balanced-product.md) gives joint positive comparisons, and the [signed core](research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md) supplies a determinant-one native benchmark. A single compatible signed atlas across all three frames, with its real and prime comparisons, is still open.
- **The rebuild has a sharp mixed bound on new classes.** The [endpoint entropy theorem](research/foundations-rebuild/paying-for-the-information-at-each-end.md) covers any rank when one endpoint leaves enough uncertainty about the chosen column. [The general problem](research/foundations-rebuild/one-cut-formula-for-the-full-mixed-determinant.md) is now a bound on one joint raw image: what the original inputs actually produce, before adjoining extra vectors. That bound remains open.
- **Equal numbers need not mean equal maps.** For example, [two marked projections](research/foundations-rebuild/typed-reversal-in-a-zero-index-gauge.md) can still disagree when the finite index test detects no loss. The common geometry must account for such distinctions.

The [three-site permutation reduction](research/foundations-rebuild/permuting-products-in-the-mixed-determinant.md) gives another sufficient test for the unrestricted rebuild bound. The upper bound is proved for independent orbit lines and remains open in general.

The [subgroup product comparison](research/foundations-rebuild/moving-subgroup-products-on-a-ray.md) moves one word’s group inputs onto a ray at every prime. Comparing the two words still requires opposite contacts of the copying body.

The [chain of matrix copies](research/foundations-rebuild/passing-row-indices-along-a-chain.md) leaves only the final row free in the squared norm bound. [A counterexample and revised criterion](research/foundations-rebuild/the-coefficients-needed-at-the-joins.md) disprove the separate estimate and give a criterion that compares the same scalar coefficients at two placements. The unrestricted determinant bound remains open.

Two [native four-cut](research/intrinsic-comparison/sixteen-letter-quarter-mixed-all-upper-cuts.md) and [six-cut](research/intrinsic-comparison/sixteen-letter-quarter-two-mixed-upper-cuts.md) comparisons now cover the specified adjacent and shared-endpoint configurations. A separate [signed-quotient test](research/foundations-rebuild/cut-descent-on-the-signed-word-quotients.md) shows why taking the image of a cut is not the same as making the cut act after passing to a quotient. None completes the full native atlas.

See the [master plan](MASTER_PLAN.md#sixteen-letter-foundation) for acceptance criteria, the [proof status](manuscript/STATUS.md) and [live ledger](mailbox/research-ledger.md) for scopes and attribution, and the [technical research tour](RESEARCH_PROGRESS.md) for a fuller inventory.

The [cross-foundations research agenda](research/foundations-bridge-agenda.md) ranks the proposed bridge experiments and records which team would test each one.

## Original marked faces

For the common carriers, directions that share a face, and what the metric sees when those faces are refined, use the [marked-face reading path](RESEARCH_PROGRESS.md#original-marked-faces).

## Arithmetic and analytic applications

The [application inventory](RESEARCH_PROGRESS.md#arithmetic-and-analytic-applications) separates independent results, conditional deductions and transfers tested on the project’s own geometry. The [exact replays](computations/README.md) and [selected Lean certificates](computations/formal/README.md) explain what has been checked and how.

## Intellectual origins and attribution

Drinfeld’s shtukas and the cyclotomic, Frobenius and arithmetic
geometry of Scholze and collaborators are central precedents.
The comparison programme is motivated by the work of
Alpöge–Anonymous–Claude, OpenAI’s arithmetic tensor geometry,
Elliot Glazer’s effective results and Ulam.ai’s proposals.
See the [detailed attribution](RESEARCH_INDEX.md#intellectual-origins-and-attribution)
and [references](references.md) for the sources and the distinction
between cited theorems, project proofs and research targets.

### Research contributions

- [Charles Hoskinson’s results and corrections](checkpoints/CP-122-support-triage-and-comparison-corrections.md), from PRs [#22](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/22) and [#23](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/23), are recorded with their subsequent extensions.
- [artuskg’s CP-123 contributions](checkpoints/CP-123-bit-atlas-prices-and-contributions.md) (PRs [#57](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/57), [#58](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/58)) and the [later cubic adaptation](research/intrinsic-comparison/si-unified-b4-cubic-torsion/README.md) (PR [#59](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/59)) record the original results, proof conditions and refinements.
- [xaviercallens / SocrateAI Lab’s independent numerical work](research/independent/wc4-independent-verification/README.md) (PR [#60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/60)) is credited separately from the project’s extension and the precise Lean-checked arithmetic.

## Citation and contributions

The [citation and project credits](RESEARCH_INDEX.md#citation-and-contributions)
record the people behind the research. We welcome bounded proofs,
counterexamples and independent checks. Read [WORKFLOW.md](WORKFLOW.md)
and [AGENTS.md](AGENTS.md) before contributing, and use the
[status ledger](manuscript/STATUS.md) to distinguish verified
statements from open or conditional ones.

Original repository material is licensed under [CC BY 4.0](LICENSE).
Linked third-party work retains its own license.
