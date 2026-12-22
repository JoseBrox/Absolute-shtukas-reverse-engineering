# Verifier for the sharp three-block comparison

Run `node computations/three-original-pattern-blocks/verify.js`. No dependencies are required. The checked output is in [output.json](output.json).

The verifier uses the original named coefficients and triangular bases. It checks integral containment and determinant +1 in each of the three target blocks; it also checks each price comparison by exact BigInt products, before displaying digit counts. It never uses an approximate logarithm to decide an inequality. See the [mathematical proof](../../research/foundations-rebuild/three-whole-original-pattern-blocks.md) for the upper bound.
