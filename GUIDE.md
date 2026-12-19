# A short guide to the absolute shtukas project

A shtuka over a finite field relates a geometric object to its
Frobenius transform. Here the aim is an arithmetic analogue over the
integers: one geometry that retains compatible information at every
prime and a real size at infinity. We work backwards from released
proofs and proposed comparisons, isolating the operations that a
common theory would have to provide.

This is not a completed theory. The [main manuscript](manuscript/README.md)
contains the technical work, and the [proof status ledger](manuscript/STATUS.md)
distinguishes proved results, conditional deductions and open targets.
The [longer background notes](GUIDE_BACKGROUND.md) give the older
examples and reading paths.

## One picture: sixteen words, three frames

Write down the sixteen words made from four bits. You can group
their positions as $12|34$, $13|24$ or $14|23$. For instance
`0101` reads `01|01` in the first pairing and `00|11` in the second.
Each grouping provides a frame for the same words. But a cut, a weight or an
evaluation can depend on the grouping. Matching the words or the
dimensions of two models does not prove that the *same operations*
work in both.

Two charts can agree in different ways. **Fixed matching** compares
the entries on the same words. **Ordered transport** carries each slot
and its reading rule with the site move. On [one marked loop](research/intrinsic-comparison/two-views-on-the-marked-return.md),
two charts read the fixed pair `0101`, `1010` at different weights.
Following the full ordered lap instead carries that pair to `0110`,
`1001` with its reading rules intact. Requiring omitted coordinates
to vanish is a third test. A [real best fit](research/intrinsic-comparison/real-quotients-on-literal-cuts.md) can also require values outside the integral model, even when an ordinary integral fill exists.

There is a separate question: should one smaller record still work after relabelling the sites? On a [specific middle test](research/intrinsic-comparison/middle-free-record-symmetry-subgroups.md), yes if one site stays put. Keeping a four-cycle instead forces one more coordinate. Simply counting the visible words would miss the difference.

For the [pure pair rules](research/intrinsic-comparison/four-site-parity-graph-receiver.md), draw an edge for each pair being compared. Three pairs in a chain admit one shared basis for the pure rules; keeping the original low, middle and high grades breaks this. Three pairs with one common center can keep the grades as well. This does not yet include every marked operation.

In one [worked four-step example](research/intrinsic-comparison/common-active-filtered-comparison.md), any two of the three matching charts can share a basis, but no basis works for all three at once. We can still record their different cuts in one integral model. Sharing a model does not require making every cut look the same.

## Three concrete tests

1. **Can one integral object work at every prime?** Yes for a
   [fixed rational grid and the named tests](research/intrinsic-comparison/finite-grid-joint-witness.md).
   One finite model supplies all prime and depth readings. What is
   missing is a uniform construction as the grid and the prescribed
   mixed operations change.
2. **Do compatible local readings paste?** Sometimes, with an
   extra condition. On the [marked atlas](research/intrinsic-comparison/all-pointwise-marked-compression.md)
   even passing every small square test does not guarantee agreement
   around larger loops. For [actual bit cuts](research/intrinsic-comparison/literal-bit-pasting-on-setwise-cover.md),
   agreeing on shared words and lifting within every chart can still
   leave one precise missing parameter. For example, keeping words
   with first bit 1 and keeping words with last bit 1 both keep
   `1001` and both miss `0110`. Two neighboring charts can each lift
   the same patches, yet force different values for the missing word.
   Even when the readings paste, the [best fills under a chosen size rule](research/intrinsic-comparison/two-mask-optimizer-gluing.md) can disagree with the union: both cuts can choose the same missing value while the visible pairs force another.
   Keeping [separate copies of a shared word](research/intrinsic-comparison/multiphase-active-atlas.md) can let different charts read it correctly without making their intersections agree.
   Keeping [only the three pair words on a triangle](research/intrinsic-comparison/global-projected-word-metric.md) can leave a real solution that cannot be filled integrally at 3. Keeping the singleton source sums makes this a different test. On another cutoff, [two pair words that share a site](research/intrinsic-comparison/upper-two-word-joint-record.md) can each pass their own arithmetic test while failing the test together.
3. **Can we multiply without losing that agreement?** On the
   [named scalar slots](research/intrinsic-comparison/slot-product-and-marked-pasting.md),
   taking the span of products of a fixed degree commutes with gluing
   the full marked sections. Mixing degrees changes the answer: generating the algebra from
   already glued readings is more restrictive than generating it in
   each chart and then gluing. A pair with values $(u,-u)$, for example,
   has sum zero but its slotwise square has sum $2u^2$. The mismatch is
   first visible at depth two at 2 and 3 without adjoining the unit.
   Adjoining a unit is a separate test, with a dyadic class already at depth one.
   This tells us what a common multiplication would need to retain;
   it does not identify the slot operation with any external tensor product.

## How this touches the arithmetic goals

The goal is to rederive results in the common geometry. A result can
enter in parts: recover a source quantity exactly, find the hypotheses
under which it transfers, and only then reproduce the inequality or
theorem. The notes state which step is proved.

- In the [Alpöge comparison](research/intrinsic-comparison/many-term-clipped-radical-baseline.md),
  the capped prime term can be read exactly when the fold keeps one
  missing baseline. The [Gaussian example](research/intrinsic-comparison/gaussian-same-fibre-capped-height.md)
  goes further: on a genuinely nonrational family, [choosing any finite set of primes and its readings](research/intrinsic-comparison/gaussian-all-frame-proximity.md) gives exactly the capped quantity after optimization. A height inequality follows on a larger restricted class without invoking the source theorem. It does not prove general many-term abc.
- In the [OpenAI comparison](research/intrinsic-comparison/varying-divided-pivot.md),
  a varying divided Schanuel read is computed from supplied data
  on a named finite chart. An old additive fold cannot simply carry the nonlinear
  operation unchanged. The [weighted check](research/intrinsic-comparison/weighted-star-walsh-divided-pivot.md)
  shows the correction on an actual instance of the old integral fold,
  not a proof of general Schanuel.
- The [Glazer finite-jet comparison](research/intrinsic-comparison/glazer-projected-jet-cutoff-and-compression.md)
  measures what the marked finite readings retain. It is not a
  rederivation of the full primitive-recursive result. The
  [Ulam.ai audit](research/intrinsic-comparison/ulam-second-audit.md)
  separately tests which types of completion can work.

## Where to go next

- For the coefficient and Frobenius side, read [Chapter 65](manuscript/65-witt-frobenius.md).
- For the common marked geometry and the current barriers, read [Chapter 66](manuscript/66-adelic-bodies.md).
- For sources and prior work, see the [detailed index](RESEARCH_INDEX.md), [references](references.md) and [credits](README.md#research-contributions).
- To contribute, choose one concrete missing check in the [master plan](MASTER_PLAN.md) and follow [the workflow](WORKFLOW.md). A small exact counterexample to a proposed comparison is useful even when it does not complete the theory.
