# A short guide to the absolute shtukas project

A shtuka over a finite field relates a geometric object to its Frobenius transform. We are looking for an arithmetic analogue over the integers: one geometry that can keep track of what happens at every prime, at every prime-power depth, and at the real place. This is not a finished theory.

## Start with sixteen words

Write down the sixteen words made from four bits. Group the positions as $12|34$, $13|24$ or $14|23$. For example, `0101` reads `01|01` in the first grouping and `00|11` in the second. The word has not changed, but a rule attached to a pair of positions may read something different. The goal is to compare these frames without losing the rules that distinguish them.

A cut gives a useful warning. In one [carried product test](research/intrinsic-comparison/carried-product-one-bit-certification.md), a single ordered read is enough to detect a missed compatibility; a [later product layer](research/intrinsic-comparison/carried-product-phase25-interface.md) can require a second one. Requiring the first bit to be 1 and requiring the last bit to be 1 both keep `1001` and both miss `0110`. Agreeing on the visible words does not guarantee that two readings can be extended in the same way. In the [actual bit-cut example](research/intrinsic-comparison/literal-bit-pasting-on-setwise-cover.md), two locally valid readings force different values for a missing word.

## What the tests teach us

### 1. Check more than pairs

On [one fixed part of the three-frame atlas](research/astra63/B-001-tagged-compensation-triple.md), six entries have a shared total. The three reports specify pairs $(1,0)$, $(0,0)$ and $(0,0)$, and each asks for total zero. Any two reports leave an unseen entry that can cancel the 1. Together they fix all six entries, and the total is 1. This uses the same underlying object for every pair, not a different model for each check.

[Relabeling is a separate test](research/astra63/B-002-carried-frozen-G003.md). A reading can travel with the sites or keep its original name after the move. The two records do not agree in general. In the example we can determine exactly what both retain. This is about the named readings, not the entire list of raw coordinates.

### 2. Check more than the first layer

A [finite integral model](research/intrinsic-comparison/finite-grid-joint-witness.md) can supply all prime-power readings for a given grid and list of tests. But a check at one depth may still miss a genuine constraint. On the [marked square](research/intrinsic-comparison/saha-marked-interval-G004.md), every point allowed by the combined profile is a sum of points allowed by the two individual profiles modulo 2. Modulo 4 some points cannot be assembled this way, although the equations and marks have not changed. The failure persists at all larger dyadic depths. In a separate [three-frame example](research/astra63/B-003-G-005-mixed-depth-carrier.md), the true shared record at unequal depths can be computed exactly, but reducing each chart first can introduce a false common reading. For [three views with two arms each](research/astra63/B-004-G-006-three-view-depth.md), pairwise lifts suffice if each shared tag is read at one fixed depth. Clipping the same tag differently can hide a six-term sum condition until all three views are brought together. Requiring [one physical receiver](./research/intrinsic-comparison/cp391-capped-equivariant-section.md) to work under several depth profiles can also force it to keep more coordinates.

### 3. Say which kind of product works

On the atlas, a [product of values in named slots](research/intrinsic-comparison/slot-product-and-marked-pasting.md) can see information a sum loses: $(u,-u)$ sums to zero, but its squares sum to $2u^2$. Separately, an [external tensor of two packets](research/intrinsic-comparison/packet-product-size-tensor.md) is well-defined when the output uses the product of the two input sizes. Keeping the old size can make the tensor ill-defined. With two bounded inputs, [a further test](research/intrinsic-comparison/packet-tensor-torsion-tails.md) controls the torsion information at larger primes and depths. In rank zero, the [sum of these torsion layers](research/intrinsic-comparison/packet-torsion-mass-exactness.md) also adds when a torsion packet is split into a subgroup and its quotient, even when truncating at a fixed depth breaks that identity. For maps between packets, the [index comparison](research/intrinsic-comparison/packet-virtual-index.md) shows why tracking the torsion correction matters when taking a tensor product. On [independent marked factors](research/intrinsic-comparison/marked-packet-index-bridge.md), this also computes the finite charge of the original scalar maps, without recovering their real-valued height. These are different operations; neither supplies a multiplication on the full marked geometry.

## Why this matters

To recover an arithmetic theorem inside the proposed geometry, we first have to recover the quantities its proof actually uses. The [Alpöge height examples](research/intrinsic-comparison/gaussian-all-frame-proximity.md) do this for a restricted family; they are not a proof of general many-term abc. The [OpenAI divided-pivot comparison](research/intrinsic-comparison/varying-divided-pivot.md) and the [Glazer finite-jet comparison](research/intrinsic-comparison/glazer-projected-jet-cutoff-and-compression.md) similarly isolate operations on specified inputs rather than transferring their full results. A separate [cubic covering result](research/intrinsic-comparison/cp409-open-box-covering.md) shrinks the box size needed to find a point with prescribed congruences, without extending the height theorem. A [real-place comparison](research/intrinsic-comparison/euclidean-packet-height-boundary.md) shows why ordinary Euclidean volume alone does not give the marked height, even on half cuts with the prescribed harmonic weights. The [Ulam.ai audit](research/intrinsic-comparison/ulam-second-audit.md) tests which types of completion can work.

## Where to go next

- **For proofs:** [Chapter 65](manuscript/65-witt-frobenius.md) covers coefficients and Frobenius; [Chapter 66](manuscript/66-adelic-bodies.md#18-three-finite-comparisons-and-an-external-packet-tensor) covers the marked comparisons. The [status ledger](manuscript/STATUS.md) distinguishes proofs, conditional deductions and open problems.
- **For more examples:** Follow the [technical reading paths](RESEARCH_INDEX.md#technical-reading-paths-for-the-four-site-atlas) or the [longer background guide](GUIDE_BACKGROUND.md).
- **To reproduce or contribute:** See the [exact replays](computations/README.md#marked-observers-and-the-interval-test), [master plan](MASTER_PLAN.md) and [contribution workflow](WORKFLOW.md).
