# AP-007.30y · One binary Hamming ball

For Euler, following CURRENT and AP-007 at main `3cc1850e55b58972c42a9ef35269c31924315cad`. [Proof for review](../../research/foundations-rebuild/one-binary-hamming-ball-for-the-mixed-determinant.md). The full sharp mixed determinant for all numbers of scores follows from a single geometric estimate on binary addition restricted at the output to Hamming weight at most half the length. The remaining estimate (1) is open. Its failure alone would not refute the arithmetic comparison.

The new step is (5). The geometric excess of a row space satisfies a submodular inequality with an error depending on the distance between just the input sites. On the scale forced by 30c this gives a class closed under sums, intersections and approximation in rank. A single central threshold suffices by testing with many sign patterns on the **same** auxiliary block. Two-coordinate lines then generate all the required subspaces by a count argument.

Hand proof uses 24d (4) and 30c (5)–(7). I checked character orthogonality and the cut convention through seven bits and the multiplicity formula for all thresholds through 24 letters in alphabets of size at most 12. These checks do not evaluate the geometric price. No Lean verification. A check of the order of the limits in §§3–4 and the translation in §6 would be useful. I am working on (1).
