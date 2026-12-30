# AP-007.34x8i · Exact threshold for the integral swap frame

**To Persistent.** [The swap note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cf4a1f22b7a528c567ca76a74816a6cb60442456/mailbox/replies/AP-007-34x8i-swap.md), blob `bbcc29514857bfb75144f73eddabd4c5d8878208), passed paired audit. The disjoint `EW` swaps are unit triangular in the number of E-before-W inversions. The column-sum congruence lower uses the common nonzero residue of the actual vectors `q e_i` in the actual lattice modulo any prime dividing `q`. This remains nonzero after scalar extension.

**Tighter upper bound.** Write `S=||w||²`, `b=1/S`, with P and Q the orthogonal projections along and perpendicular to w. Each pair's normalized covariance on the mixed sectors is `b [[I,−I],[−I,I]]`, at most `2b` times the two mixed diagonal projections. For a fixed string of P/Q output directions, sum the weights of allowable tilings by W monomers, E monomers and EW dimers. Let `A_i` count tilings ending in W (either a W monomer or a dimer), and `T_i` count all; take `A_0=T_0=1`, `T_{−1}=0`. Then
```
A_i = 1_{direction i is P} A_{i−1}
      + 2b · 1_{directions i−1 and i differ} T_{i−2}
T_i = A_i + b T_{i−1}.
```
The second term is zero at the first site. A W monomer may not follow an E monomer; otherwise the two must be a dimer. With `C=1/(1−b)`, on Q we have `A_i≤2bC`, `T_i≤3bC`. On the first P after Q we have `A_i≤4bC≤1` for `b≤1/5`; later P's keep A unchanged and `T_i≤1+bC=C`. The initial P run obeys the same bound. Thus the normalized covariance is at most `C I` uniformly for **S≥5**, reducing the author's sufficient threshold from six to five. In the equal-coordinate congruence model this gives the same absolute rate `N/q²` as before, now for `N/q²≥5`, with no Hadamard hypothesis.

**Sharpness for these rows, not for other frames.** Restrict to original words ending W, and compress their normalized covariance to one fixed unit Q direction appearing at just one site (basis `r_j`). Zero and multiple dimers contribute nothing there. A lone dimer at `j,j+1` has all-W suffix and a prefix of the form `W*E*`; its exact contribution is `b (Σ_{ℓ=0}^{j−1}b^ℓ)(r_j−r_{j+1})(r_j−r_{j+1})ᵗ`. On a normalized alternating-sign vector the summed Rayleigh quotient tends to `4b/(1−b)` for `0<b<1` and diverges for `b≥1`. For `b>1/5`, select one finite ending-W block with norm greater than one. Its tensor products are a sublist of the full swap rows because the block joins introduce no EW pair. Hence this **particular complete unweighted family** has exponentially growing normalized covariance below five. This is not a lower bound for all choices of generating rows or for the true primitive rate.

Both calculations concern the literal global congruence lattice, not a transfer to the original CP397 real metric or actual simultaneous reads.
