# Exact original restriction checks after the paid three-block section

Run `node computations/original-restrictions-after-paid-section/verify-reading.js` and `node computations/original-restrictions-after-paid-section/verify-scored-row.js`. No dependencies are required; checked outputs sit beside each script.

The first script verifies the literal coefficient changes of the second reading and the sharp rank and depth bounds on the enlarged span of independently scaled offers. That span is not a named section. The second verifies an actual score cut and existing marked coordinate reading on the fixed paid allocation. Its index bound does not apply to a different allocation. See the [reading](../../research/foundations-rebuild/additional-delay-preserving-original-reading.md) and [score-cut](../../research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md) proofs.
