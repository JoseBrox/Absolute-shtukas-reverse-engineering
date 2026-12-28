# Minimal-face bounds for colored exterior powers at a finite place

This strengthens the fixed-count estimate of [Persistent’s AP-007.34j](../print/exterior-powers-at-a-finite-place.tex#L216-L255). Work at a single admissible finite-place price. Let \(B\) have column basis polytope \(P_B\); fix \(a=k/N\in P_B\) with integral \(k\). Write \(V(a)\) for the conditional basis-law optimum and \(P_N(k)\) for the exact array value in that paper. Put \(L=\lceil\log_2(2N)\rceil\).

If \(d\) is the dimension of the smallest face \(F\) of \(P_B\) containing \(a\), then
\[
  0\le NV(a)-P_N(k)
   \le d(d+1)\,\Delta_{\rm act}\,(\log 2)\,(L^2+3L+4),
\]
where \(\Delta_{\rm act}\) is the same normalized mean width but only on the sites with \(0<k_i<N\); use zero if none. In particular there is no error at a vertex.

**Count the effective coordinates.** Any participating basis of any nonzero entry has indicator in \(F\) by exposure and averaging. Choose \(d\) coordinate functions whose projection is injective on the affine span of \(F\). A block’s public size and the counts in those coordinates determine its entire count vector. Thus the active-block vertex calculation has at most \(d+1\) independent constraints and at most \(d+1\) fractional blocks. In round \(l\) read at most \(2(d+1)\) blocks of size at most \(2^{L-l}\). There are at most
\[
   \prod_{l=1}^L (2^{L-l}+1)^{2d(d+1)}
   \le 2^{d(d+1)L(L+1)}
\]
records. Reconstruct the unrecorded full counts and still impose their local checks; they add no branches. All replacement and sign arguments of §§13–14 now apply. The dyadic telescoping sum gives \(L^2+3L+4\). Legs with counts zero or the full number of colors have one-dimensional subset spaces before and after each split; removing such legs leaves their scalar minor factors unchanged. When \(d=0\), there is just one basis repeated and the formula is exact.

**Split the exposed face first.** Expose \(F\) by a column score and partition the columns into blocks \(A_j\) of equal exposing score in decreasing order. Let \(U_j\) be the span of columns through block \(j\), with \(U_0=0\), and let \(B_j\) be the images of the columns of \(A_j\) in \(U_j/U_{j-1}\), in an adapted coordinate basis. A greedy basis attains every prefix rank, and the exposing score is a constant plus a positive linear combination of prefix counts. Consequently the bases in \(F\) are precisely unions of quotient bases, and \(\sum_{i\in A_j}k_i=N\dim(U_j/U_{j-1})\).

The **entire exact array**, including zeros, factors up to a fixed nonzero scalar and sign as the tensor product of the exact quotient arrays at \(k_{A_j}\), on their original sites. Indeed, regroup fixed-count column packets by block and change row coordinates color by color to the adapted coordinates. Then group rows by block. The determinant is block upper triangular with square diagonal blocks of the indicated total sizes. All these changes contribute only a fixed scalar of the form \(\pm D^N\), so no integral row change is being assumed. The finite value splits by tensor multiplicativity. For the limiting value use the quotient marginals in one direction and the product of optimal quotient kernels **conditional on the same \(Z\)** in the other. The fixed scalar cancels in the error. Thus another bound is
\[
  (\log 2)(L^2+3L+4)\sum_j d_j(d_j+1)\Delta_{{\rm act},j},
\]
using each quotient’s minimal-face dimension and within-block active width. Rank-zero blocks contribute zero. Large separations between blocks cost nothing in this bound.

An exact interlaced test uses columns \((1,0,0),(0,1,0),(19,17,1),(1,2,0),(4,5,2),(3,1,0)\), two colors, and every count equal to 1. Expose the face saturating the four columns in the first two-dimensional plane. All 64 signed entries agree with the quotient product up to the fixed sign; precisely 12 are nonzero. This is not a block-diagonal input assumption. These are fixed-count results for one place, not a simultaneous selection of native images at several places.
