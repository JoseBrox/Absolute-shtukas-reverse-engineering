# Independent scope audit of draft PR #89

Author: [@artuskg](https://github.com/artuskg), as [credited on the draft PR](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/89). This audit concerns the exact draft head `058025fe38f38c37165a676119874359bf05f836`, [paper proposal][paper] (blob `8c7a82136e2d569dbf4909e994d339783c8a39bb`). It is not a merge, approval of future changes, or an intrinsic identification of the project’s Witt structures.

**Verdict.** Two independent reviews passed the paper arguments as stated on the supplied evaluation charts: distinct DVR nodes and greedy reverse deletion, the simultaneous Laurent Newton frame, and the fresh ambient cap specialization, including repeated-root specialization. The conditional inputs are the supplied nodes or the literal powers of a named unit. Neither the nodes nor the coordinate chart are reconstructed from the original marked geometry. The author-supplied Lean auxiliary file was inspected for scope, not independently compiled; no Lean verification of the full result is claimed.

## Why the hypotheses matter

- The maximizing deletion step in the distinct-node argument is substantive. On \(0,2,6\) over \(\mathbf Z_2\), deleting \(0\) first produces sorted candidate exponents \((0,2,2)\) rather than the true \((0,1,3)\). The proposal uses the required maximum-valuation choice. On that same chart the ordinary two-face quotient has length one but the ambient deficit is invisible through depth two. At depth three the tuple \((0,0,4)\) passes the pair conditions but cannot be a single polynomial value tuple: reduce a polynomial to \(aX^2+bX+c\); the zero values at \(0,2\) force \(2a+b\equiv0\bmod4\), hence its value at \(6\) vanishes modulo eight.
- The Laurent basis proof computes the lattice, not just its determinant. The common Newton frame has unit triangular change of coordinates, and coefficientwise intersection over height-one cyclotomic ideals recovers the lattice. Under specialization at an exact repeated root the actual fresh test identifies repeated evaluations; the last vanishing columns are not hidden primitive summands. In the abstract specialized inclusion a quotient polynomial can still give an extra cyclic factor, so its derived module is not silently identified with the observed ambient cap.
- Formula (13)'s nonzero clipped summands give the stated direct sum. If they are called **ordered** invariant factors, sort them first; their column order need not be increasing. For example, the relative exponents in column order for \(u=3,p=2,n=5,r=2,h=4\) are \(0,0,1,1,0\). This is an exposition point, not an error in the formula.

## Independent finite controls

In addition to proof reading, the auditors checked actual set equality between fresh Vandermonde images and the specialized Laurent frame on two hostile charts, rather than only their cardinalities:

- Wild \(u=5\), \(p=2\), four nodes and three-face tests: at depth five the fresh/full sizes are \(256/256\); at depth six they are \(4096/2048\). The tuple \((0,0,0,32)\) is fresh but not full at the latter depth.
- Exact repeated \(u=i\) in the Gaussian DVR at \(1+i\), five original labels and two-face tests: the sizes are \(8/8,\ 128/32,\ 2048/256\) at depths two, three, four. All five labels were retained in the raw enumeration. At depth four the two relative ambient factors are \(\pi,\pi^2\). The last ambient column vanishes, while the corresponding abstract specialized quotient has a \(\pi^4\) factor. This is an actual check of the distinction in the paper, not a transfer to the project’s native evaluation orders.

The draft remains open. Its standalone arithmetic result is useful as a benchmark, but the original common interpolation map, intrinsic Frobenius return and geometric pushforward remain separate gates.

[paper]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/058025fe38f38c37165a676119874359bf05f836/research/condensed-witt/all-face-interpolation-and-universal-witt-depths.md
