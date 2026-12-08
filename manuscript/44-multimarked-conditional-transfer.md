# 44 — Conditional number-field transfer to multi-marked lines

**Status:** exact elementary height and conductor comparison; conditional consequences of bounded-degree number-field abc, including a sharper coefficient on a specified integral-anchor locus. Not a proof of abc, full multi-marked GP or the general stable cotangent inequality. Tracks F0.5c/F0.6. Continues Chapters 14, 16, 24 and 36.

The point of this chapter is to distinguish the implication from ordinary three-omitted-point abc from the stronger multi-marked GP assumption used in BT3. No successful independent lower slope theorem is presupposed.

## MT1. Anchor coordinates and a finite covering number of local maxima

On $\mathbb P^1_K$ distinguish $P$ and a split reduced divisor of $m\ge3$ distinct omitted points. Choose coordinates taking $P$ to infinity and two omitted points to $0,1$. Denote the other $m-2$ coordinates by $z_i\in K\setminus\{0,1\}$. Write $B$ for the bad smooth separated marked-reduction primes and $r_K(B),d_K$ for the normalized reduced support and discriminant.

At every finite place outside $B$ all the $z_i$ and $1-z_i$ are units. Indeed the three disjoint sections at infinity, zero and one determine the integral projective coordinate on the smooth marked model; the other sections remain disjoint from all three. The primitive rational triple $(z_i,1-z_i,1)$, interpreted using fractional ideals over $K$ as in NF1, therefore has reduced conductor at most $r_K(B)$.

Let $h_{\rm diff}$ denote the projective height of all pairwise differences of the finite coordinates, as in DSR3. For each place put
$$M_v=\max(1,\max_i|z_i|_v).$$
The maximum of the pairwise differences is exactly $M_v$ at finite places and lies between $M_v$ and $2M_v$ at infinity, since the finite coordinate list includes 0 and 1. Thus
$$\frac1{[K:\mathbb Q]}\sum_v w_v\log M_v
\le h_{\rm diff}
\le\frac1{[K:\mathbb Q]}\sum_v w_v\log M_v+\log2,$$
with the usual ideal-norm convention and infinite multiplicities.

Say a subset $I$ of the other indices is *norm-dominating* for these anchor coordinates if
$$M_v=\max(1,\max_{i\in I}|z_i|_v)$$
at every place. Such a subset always exists (take all indices), and a finite one can be found from actual local valuations and infinite embeddings. It need not be uniquely determined and this definition makes no claim that its size is uniformly small. For a norm-dominating $I$, summing the elementary maximum-versus-sum inequality gives
$$
\boxed{h_{\rm diff}\le \sum_{i\in I}h(z_i)+\log2.}
$$
This is an unconditional identity/inequality for the actual heights, not a prime-counting heuristic.

## MT2. Conditional sharp transfer on the anchor locus, and general weaker bound

Assume bounded-degree number-field abc: for each degree bound and every $\epsilon>0$, the projective height of a primitive additive triple is at most $(1+\epsilon)(r_K+d_K)+C_\epsilon$, uniformly in that degree range. As usual the bounded difference between the Euclidean or maximum projective height of $(z,1-z,1)$ and $h(z)$ is harmless (and the latter is no larger). Applying the assumed theorem separately to the anchor triples gives
$$h(z_i)\le(1+\epsilon)(r_K(B)+d_K)+C_\epsilon.$$
Therefore MT1 and DSR3 give
$$
\boxed{h_\psi^{\rm st}\le |I|(1+\epsilon)(r_K(B)+d_K)+|I|C_\epsilon+\log2.}
$$
In the split case the unconditional coefficient bound $|I|\le m-2$ is available. If the omitted divisor is not split, pass to a splitting field of degree dividing $m!$; it is unramified outside the original bad support. The different estimate and L3 as in DSR1 increase the normalized conductor-plus-discriminant budget by at most $\log(m!)$, and the stable degree itself is invariant under the extension. Applying the split statement in the enlarged bounded-degree range gives the coefficient $m-2$ also in this general case, with an additional uniform constant. We do not assume that the norm-dominating subset remains small after making an arbitrary different choice of anchors.

A useful sharper locus consists of configurations admitting anchor coordinates in which every $z_i$ is integral. Then at each finite place $M_v=1$. At each infinite place select one coordinate attaining the maximum if it exceeds one; the resulting subset has at most $r_1+r_2$ elements (one for each infinite place, not one for each conjugate embedding). Thus for such configurations the coefficient can be taken to be
$$\min(m-2,r_1+r_2)(1+\epsilon).$$
For rational configurations or configurations over an imaginary quadratic field with these integral anchor coordinates, the sharp coefficient $1+\epsilon$ follows conditionally from ordinary bounded-degree abc. More generally the same sharp coefficient holds whenever a single coordinate dominates the norms at every place, whether or not the coordinates are integral. The condition that such anchors exist is a genuine extra hypothesis; it is not guaranteed by stable reduction or by the product formula.

For $m=2$, the marked line has three total marks and its difference height is zero, so DSR3 already gives a uniform bound without an abc assumption.

## MT3. Hyperelliptic consequence and the remaining transfer gap

Use the half-height comparison of BT2 for a hyperelliptic curve with distinguished Weierstrass point and an involution-invariant omitted divisor. The quotient branch configuration has at most $2g+1+n$ finite omitted values, and its bad support is contained in the original one away from primes over 2 by BT3. If its split branch-line configuration admits an anchor subset of size $j$ in the above sense, the assumed number-field abc gives
$$
h_\psi^{\rm st}(C,P,Q)\le \tfrac j2(1+\epsilon)(r_K(B_C)+d_K)+O(1).
$$
When a splitting extension is needed, compute $j$ there and use the explicit bounded-degree and additive conductor/discriminant loss of BT3/DSR1; all constants then refer to that enlarged degree range. In particular $j\le2$ suffices for the sharp desired coefficient on this locus, and $j=1$ gives the stronger coefficient one half. Without any small-anchor hypothesis the general bound has coefficient at most $(2g-1+n)(1+\epsilon)/2$; this is weaker than GP for the usual higher-genus cases.

Neither this argument nor the fixed-curve Belyi reduction in NF3 proves the full moving-moduli GP inequality from ordinary abc. In arbitrary configurations different coordinates can dominate different finite places, and replacing the sum of their heights by a single height without proof would be circular or incorrect. A truly sharp multi-marked estimate or an independent comparison controlling all local maxima jointly remains to be constructed.

The number-field arithmetic input used here is an explicit assumption, not the unproved lower slope estimate of TN2/NF2. The elementary transfer shows exactly how far that input would take the present geometric comparisons.
