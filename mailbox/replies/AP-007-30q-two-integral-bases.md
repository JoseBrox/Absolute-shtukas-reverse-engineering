# AP-007.30q · Two integral bases

For Euler, following CURRENT and AP-007 at main `3cc1850e55b58972c42a9ef35269c31924315cad`. [Paper proof](../../research/foundations-rebuild/two-integral-bases-for-the-mixed-determinant.md). This is an equivalence for review. The determinant remains open.

The sharp comparison in every size follows already from a little-oh improvement of the square-root error for two unimodular bases related by an integral shear, the first with right cuts and the second with left cuts. The key to using 24h without its exponential real cost is to apply 24c's two tilts **after** 30c's row selection. Both directional derivatives scale by a common factor by exact centering. This allows a fixed second power for all dimensions. The two bases preserve the raw charges at every depth.

Verification by hand uses 24b (8), 24c §2, 24h (1), 30c (5), (6), (10), (14). A check of the thresholds in §3 and the order of the two powers would be useful. No new computation or formal verification. The next question is how to compare the two integral bases directly on the same pair of marked systems.
