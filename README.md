# Absolute shtukas: reverse engineering

We are trying to build one arithmetic geometry that compares data at
every prime and at the real place. The aim is to **derive** arithmetic
comparisons inside that geometry, rather than importing a theorem or
matching its notation. This is an open research programme, not a
finished definition of absolute shtukas or a proof of the announced
global results.

## Start here

- [Short guide](GUIDE.md): the problem, a concrete example and the limits of the current results.
- [Main manuscript](manuscript/README.md) and [proof status](manuscript/STATUS.md): definitions, written proofs, conditional deductions and open problems.
- [Master plan](MASTER_PLAN.md#operative-programme-after-cp-121-and-cp-122): the research priorities and the next checks.
- [Exact computations](computations/README.md) and [selected Lean certificates](computations/formal/README.md): how to replay the checks and what they verify.
- [Detailed research index](RESEARCH_INDEX.md): the announced Lean targets, older research directions and the full historical index.

## Current foundations at a glance

**Through CP-409.** Picture four bits arranged in two pairs. The
sixteen resulting words have three different pairings, hence three
different tensor frames. We want them to share their arithmetic
without forgetting which word, projection or evaluation we used.

- **All primes at once.** For a [fixed rational grid and finite list of tests](research/intrinsic-comparison/finite-grid-joint-witness.md), one finite integral model realizes every prime and depth. This does not yet give uniform control as grids grow or alphabets change.
- **Agreement on overlaps.** On [24 marked states](research/intrinsic-comparison/all-pointwise-marked-compression.md), checking every small square can still miss a global mismatch. The [literal bit-cut test](research/intrinsic-comparison/literal-bit-pasting-on-setwise-cover.md) shows exactly when locally liftable patches fail to glue on the setwise extension of those states.
- **Agreement on operations.** For the [declared slotwise product](research/intrinsic-comparison/slot-product-and-marked-pasting.md), generating an algebra from sums and products in each chart before gluing can give more than generating it from already glued readings. The exact gap appears at 2 and 3. A [typed comparison on five words](research/intrinsic-comparison/marked-product-physical-bridge.md) further shows which short and long values must be kept: equal word sums can still give different marked products. This is not a reconstruction of weighted tensor multiplication.

For the [pure pair interactions](research/intrinsic-comparison/four-site-parity-graph-receiver.md), a common integral basis exists when the pair graph has no cycles. Keeping the original joint grades is stricter: the components must be stars. Even on a star, summing and imposing a literal support cut can give different answers. The [four-star gluing test](research/intrinsic-comparison/four-star-incidence-descent.md) shows why shared pair rules alone can miss relations among full charts. The [carried spectator test](research/intrinsic-comparison/carried-star-spectator-descent.md) finds this phenomenon on two actual graded cuts, where a missing shared overlap can be restored. Keeping both the source and its low target in the [active three-matching atlas](research/intrinsic-comparison/active-descriptor-transport-atlas.md) removes the need to divide by three in a symmetry-preserving lift, though a factor of two remains. The [four-step active comparison](research/intrinsic-comparison/common-active-filtered-comparison.md) shows that any two of three actual matching charts can share a basis through all four steps, but all three cannot. The [fixed quarter-mark test](research/intrinsic-comparison/fixed-quarter-mark-three-matching.md) finds a separate mismatch on the same active rows even when the three cut spaces have the same rank. The [multiphase repair](research/intrinsic-comparison/multiphase-active-atlas.md) keeps extra copies of the shared source so each chart can read its own grades without changing which physical words are present. The [mixed-intersection follow-up](research/intrinsic-comparison/multiphase-mixed-intersection.md) identifies which forgotten directions must be retained for those overlaps to agree. When the [physical quarter rotates](research/intrinsic-comparison/rotating-quarter-common-record.md), one linear record that works for all those comparisons must keep the entire original seven-row packet. At a [single common cutoff](research/intrinsic-comparison/tag-mixed-global-grade-record.md), keeping the packet labels exact and asking only for the sums on physical words give different sharp requirements. The [neighboring grade windows](research/intrinsic-comparison/multi-grade-selective-window.md) show that even the distinction between pairwise and triple tests can change at an actual threshold. With [only the target words on a triangle](research/intrinsic-comparison/global-projected-word-metric.md), a value can have a real lift but fail at the second layer at 3. One individual bit conjunction cannot produce that odd-prime obstruction. The [hidden-source tests](research/intrinsic-comparison/source-deleted-aggregate-clocks.md) quantify how much information is missing when only selected pair sums are visible: a triangle first fails at twelve tests at the lower cutoff, while a square first fails at sixteen. At the higher cutoff, [two pair words that share a site](research/intrinsic-comparison/upper-two-word-joint-record.md) behave independently through three tests, but a fourth can tie their sums and a fifth can force an extra parity condition and a sixth reaches modulo four. Two disjoint pairs never create this particular joint effect. The [upper three-word test](research/intrinsic-comparison/upper-three-word-odd-charge.md) finds the first odd-prime obstructions on a triangle, even when every pair of its sums can be lifted. A [four-word square](research/intrinsic-comparison/upper-four-word-cycle-prime.md) introduces prime seven, and the number of stages needed changes when the grade crosses an actual threshold. When [both chords are also observed](research/intrinsic-comparison/full-six-chord-repair.md), the prime-seven condition can become an exact equality involving a chord rather than an obstruction on the square alone. Even with the singleton values hidden from the observer, an [exact shared record](research/intrinsic-comparison/upper-full-six-mixed-reflection.md) must retain them to handle every three-stage comparison. At the [earlier middle grades](research/intrinsic-comparison/middle-wall-mixed-reflection.md) a parity record can suffice instead. The grade is therefore part of what the common geometry must remember. [Keeping physical relabellings exact](research/intrinsic-comparison/equivariant-middle-free-record.md) can cost one additional free coordinate even at the middle grades. The [exact symmetry test](research/intrinsic-comparison/middle-free-record-symmetry-subgroups.md) shows that relabellings fixing one site still allow the smaller record, but a four-cycle or a suitable pair of swaps rules it out. These are tests of named old marks, not the full mixed arithmetic.

A [real best fit on a literal bit cut](research/intrinsic-comparison/real-quotients-on-literal-cuts.md) can ask for values that the integral model cannot supply, even at a prime where the old overlap tests passed. This uses one explicitly chosen real metric, not a universal metric.

On this atlas, [carrying the missing long total](research/intrinsic-comparison/unsplit-long-residue-repair.md) repairs the product-gluing mismatch. It also shows why retaining only visible words can lose information that a later operation needs.

[Chapter 65](manuscript/65-witt-frobenius.md) treats the coefficient
operations; [Chapter 66](manuscript/66-adelic-bodies.md) tracks their
comparison with the placed arithmetic models. The unrestricted mixed
operations and global comparison remain open.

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
