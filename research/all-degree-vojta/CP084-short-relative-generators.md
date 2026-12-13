# CP084-T — Short-house relative generators

BN-11/F0.5d/F0.6. Elementary improvement to CP083-T and Support S06.1, on the same conditional IR60 height-inequality inputs. It does not settle the arbitrary-field transport question.

Let L be a number field of degree n and log root discriminant delta. Use the Minkowski realization with each complex pair represented once in two real coordinates. The house unit ball is the product of r1 intervals [-1,1] and r2 unit disks. Its volume is 2^r1 pi^r2 and the integer lattice has covolume 2^(-r2) sqrt(|disc L|). Minkowski's second theorem for this centrally symmetric convex body gives for the house successive minima lambda_i

$$
\prod_{i=1}^n\lambda_i\le (2/\pi)^{r_2}|\mathrm{disc}\,L|^{1/2}
\le e^{n\delta/2}.
$$

Every lambda_i>=1 by the integral norm. Thus lambda_(floor(n/2)+1)<=e^delta, and more than half the dimension is spanned by independent integers of house <=e^delta. Their pairwise products span L over Q: otherwise a nonzero Q-linear functional b would make this subspace totally isotropic for the nondegenerate bilinear form b(xy), impossible in dimension greater than n/2. Consequently there is a Q-basis of L consisting of integers of house <=e^(2delta), with no n-factor. This is a rational basis of integral elements, not necessarily an integral basis of O_L.

For any intermediate K and r=[L:K]>=2, select r such integers independent over K. At one fixed embedding of K into C, consider the r extending embeddings of L. The product of their pairwise differences on a generic integer linear combination of these r elements is a nonzero polynomial of total degree binom(r,2), since the elements span L over K. A grid of integer coefficients 0,...,binom(r,2) avoids its zeros. The resulting integer theta is primitive relative to K and satisfies

$$
h_\square(\theta)\le 2\delta+3\log(2r).
$$

If the extension has prime degree, any integer of the small rational basis outside K suffices, giving 2delta instead. No assertion of a short integral module basis is needed.

Now apply this to the actual intermediate fields of CP083-T's tower of F. Each has log root discriminant <=delta_F by transitivity. For a tower with steps <=M (replace M by min(M,d), where d=[F:Q]) and R=1+log(2d), E=R+delta_F, the length <=log_2 d. IR60's cost is therefore

$$
\mathcal C\ll R^2\left[E+M(\delta_F+\log(2M))\right]. \tag{T1}
$$

This replaces the cruder O(M E R^2) for large M. For M fixed the previously recorded O((1+delta_F)R^3) remains. For bounded root discriminant and M<=R^A, (T1) is O(R^3+R^(A+2)log(2R)); the improvement concerns the generator term, not removal of the IR60 tower-length factor. All actual generator log houses are absolute house bounds, not normalized Weil heights substituted for house.

The conclusion about the conditional uniform Vojta-type inequality uses IR60 with its named external tensor/Witt and inherited geometric inputs, not its final Diophantine consequences as premises. This note independently proves the generator bound; it neither verifies IR60 end to end nor supplies an unconditional or effective arbitrary-field polylogarithmic result.
