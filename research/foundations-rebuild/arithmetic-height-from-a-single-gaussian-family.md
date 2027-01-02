# Arithmetic height from a single Gaussian family

**AP-007.34x8j36, 2 January 2027.** [Paper, 24 pages](print/arithmetic-height-from-a-single-gaussian-family.pdf) · [TeX](print/arithmetic-height-from-a-single-gaussian-family.tex) · [Finite checks](../../computations/support/height_transfer_from_gaussian_samples.py). Submitted for review.

## Every digit on the original cut

Write $P_V(g)$ for the arithmetic digit filtration of the readings of an integer letter $V$, with weights $g_{\alpha j}(\mu)$ on sheet $\alpha$ and digit $j\ge0$. Put $D(g)=\sum_{\alpha,j}\int g_{\alpha j}(\mu)\,d\mu$. The integrated arithmetic height is $\Phi$ and $H_\Lambda$ is the infimum of $\Phi(y)+\Lambda d(x,y)$ over approximating flags $y$ for a given $x$.

[Theorem 1](print/arithmetic-height-from-a-single-gaussian-family.pdf#page=2) applies to a whole vector uniform in its coefficients modulo $Q^{b+h}$ at an eligible unramified prime $Q$. For weights on the first $h$ digits in one interval $(t/Q,t]$, with $b\ge h$, keep the first $b$ digits of each coefficient. The $h$ reserved digits make the generic product of the profile with the information of this low word zero. At each place over $Q$ the ordered lattice pairing recovers weights $(b-j)\mu$ on the same positions. Their difference gives a lower bound for the arithmetic height at an explicit finite penalty, even for dependent higher lifts.

On the [unchanged CP397 post-cut point](print/arithmetic-height-from-a-single-gaussian-family.pdf#page=9), use its existing calibration prime and reserve $n$ digits. At the comparison penalty this proves

$$
 H_{\Lambda_*}(\xi)\ \ge\
    \left(\frac{817}{3}\log(2)-o(1)\right)2^{16n} S^2 n^2 z .
$$

This improves the [first-digit estimate](which-digit-filtrations-have-arithmetic-height-zero.md) by a factor of order $n$. It concerns the height of the positive operand. The [obstruction for the old signed pair](ordered-prime-costs-and-a-compensator-for-the-cut.md) remains.

## A sufficient upper estimate

[Theorem 2](print/arithmetic-height-from-a-single-gaussian-family.pdf#page=3) reduces the absolute estimate for every full letter to one discrete Gaussian family. Use the fixed basis of a rank-$e$ order with its $e$ labelled readings. For a profile on $h$ digits supported in $(t/Q,t]$, bounded by $a$, suppose a finite rational approximation $F_\sigma$ of a Gaussian of width $\sigma$ in those coordinates satisfies

$$
 H_{(\log\sigma)^2}(P_{F_\sigma}(g))\le D(g)\log\sigma+B_g+o(1)
$$

along a sequence of powers of $Q$ tending to infinity. Then, on the original sample of any full $V$ of house $H\ge 2$,

$$
 \Phi(P_V(g))\le D(g)\log H+2B_g+O(a t h^2).
$$

The result allows several periods with a power bound near zero. [Theorem 3](print/arithmetic-height-from-a-single-gaussian-family.pdf#page=3) shows the necessity of the Gaussian coefficient and allows the entire leading charge of an independent Gaussian component to be subtracted in a joint estimate.

The proof [changes the reading on a short list](print/arithmetic-height-from-a-single-gaussian-family.pdf#page=11) even when the multiplier of a digit weight exceeds the number of uniform digits. On [two coupled Gaussians](print/arithmetic-height-from-a-single-gaussian-family.pdf#page=20), correcting weights around triangles preserves all signed differences. One right filtration recovers the first sample's full scale and the second's shared low digits. [Averaging conditional on the target difference](print/arithmetic-height-from-a-single-gaussian-family.pdf#page=22) gives the bound at every fixed penalty, then at their supremum.

For a matching upper bound on the cut it would suffice to prove the Gaussian estimate on each original mask $w_k$ over the Gaussian integers with $B_k=O(S^2 k^2)$. Section 5 gives the precise weaker sufficient condition as well. This Gaussian input remains open here. The proofs use the specified simultaneous model and its metric. No new Lean certification.
