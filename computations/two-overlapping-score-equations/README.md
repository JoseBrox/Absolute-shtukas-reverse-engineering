# Exact replay for two overlapping score equations

Run `node computations/two-overlapping-score-equations/rare-classes.js`. The output is saved in [rare-classes-output.txt](rare-classes-output.txt).

The verifier builds the 48 signed raw columns and 27 literal pair columns of the original rare-class diagonal, checks each relation over the integers, and measures the ordinary raw and relative caps separately at primes 2, 3 and 7 and depths one through three. The [proof](../../research/foundations-rebuild/rare-class-raw-loss-in-two-score-windows.md) treats all primes and depths.

Run `node computations/two-overlapping-score-equations/interval-repair.js` for the complementary [simultaneous repair](../../research/foundations-rebuild/two-overlapping-original-score-equations.md). It checks the original four affine tests, literal adjacent-name lifts, exact identities, and finite field spans. A separate example uses all three simultaneous expansions with exactly six varying sites. See [interval-repair-output.json](interval-repair-output.json).
