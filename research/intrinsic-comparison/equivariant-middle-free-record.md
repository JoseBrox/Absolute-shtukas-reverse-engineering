# The six-word middle record needs 28 free coordinates to carry equivariantly

On the actual [CP406 middle windows](middle-wall-mixed-reflection.md) $\mathrm M_1$ and $\mathrm M_2$, observe all six pair words and hide singleton outputs. For lists of at most three marks there is a nonequivariant free integral record of rank 27. The canonical parity quotient itself is equivariant, but has torsion. We prove that **every** $S_4$-equivariant free integral record exact for those same observations needs rank at least **28**, even when a record may mix any of the original 168 coordinates and does not factor through the source aggregates. Thus the full aggregate provides the sharp free equivariant minimum.

## Why reducing a hypothetical record modulo two is legitimate

Let $V$ be the original free tag space, and $A$ the free rank-28 aggregate lattice with four ordered source coordinates $X_s$ and both residual coordinates on each of the twelve ordered source--arm incidences. The residuals are $z_H=H$ and $z_L=L-X_s$. The actual physical sums are
$$
          Y_{st}=X_s+X_t+z_{H,st}+z_{L,st}+z_{H,ts}+z_{L,ts}.
$$
The aggregate map $V\to A$ is a surjection and respects physical site carriage. By CP406 the universal least exact record is $C=A/D$, where $D$ consists of vectors with $Y=0$ and all residuals even. Hence an arbitrary equivariant exact linear record on $V$ has image $P$ with a surjection $P\to C$ commuting with carriage. We may replace its free target by its image; over the integers this image is free and injection into the original target does not increase its rank. The argument does not assume that $P$ receives a map from $A$.

Modulo two the space $C/2C$ is $(A/2A)/\langle\eta\rangle$: $\eta$ has all four source entries one and all residuals zero. Indeed vectors in $D$ reduce to that line by the complete signless incidence, and the vector with all four sources one and $-2$ in one residual per word gives an integral vector of $D$ on that line. Therefore it has dimension 27. If $P$ had rank 27, the surjection would identify $P/2P$ with this exact module and preserve the physical output maps modulo two.

## Contradiction on the genuine double-transposition subgroup

Take a nontrivial $g=(ab)(cd)$ in the physical Klein four subgroup. On $A/2A$ it exchanges the four source positions in two pairs and the twenty-four residual positions in twelve pairs. Hence the image of $1+g$ has dimension fourteen and contains $\eta$. On $P/2P$ its dimension is exactly thirteen. The same holds for $1-g$ modulo two. In characteristic zero let $P^+$ and $P^-$ be the invariant and anti-invariant sublattices. Each has rank at least thirteen from these image dimensions, and their ranks sum to 27.

The literal fixed edge $ab$ defines an invariant integral functional $Y_{ab}$ on $P$. The class of $X_a+X_c$ in $C/2C$ is $g$-invariant because its $(1+g)$ image in $A/2A$ is $\eta$, and its value on $Y_{ab}$ is one modulo two. Lift this class to $v\in P$. As $gv-v\in2P$, the average $(v+gv)/2$ is an **integral** vector of $P^+$, with the same odd value of $Y_{ab}$.

If $P^+$ had rank thirteen, its image modulo two, of dimension thirteen since it is saturated, would coincide with the already thirteen-dimensional image of $1+g$. But $Y_{ab}$ is zero modulo two on every norm image by invariance. The integral average above contradicts this. Thus the invariant rank is fourteen, the anti-invariant rank thirteen, and the trace of $g$ is one. The same conclusion holds for all three nontrivial double transpositions. The dimension of the characteristic-zero space invariant under their subgroup would then be
$$
                         \frac{27+1+1+1}{4}=\frac{15}{2},
$$
which is impossible. No average in the proof is taken inside an integral module without first proving divisibility by two.

This obstruction uses the actual fixed edge and the permutation on marked residuals. It does not result from assuming that the raw record factors through the aggregate quotient or from a dimension count over a field alone. The proof also works over any characteristic-zero unramified dyadic discrete valuation ring with 2 as uniformizer and the same carried observations; the reduction and integral half-sum are then legitimate in that ring. We do not infer it over general ramified coefficient rings.

## Sharp carrier controls

Already a single physical four-cycle $h$ is enough: $g=h^2$ is a double transposition with a thirteen-dimensional negative eigenspace by the calculation above. On that rational space $h^2=-1$, which makes the dimension even. The same argument applies over the fraction field of an unramified dyadic DVR: a square root $i$ of $-1$ would have $(i-1)^2=-2i$, of valuation one, which is impossible for a square. Thus $X^2+1$ is irreducible there. In contrast a single half-turn $g=(01)(23)$ permits a rank-27 quotient. Take a primitive vector in $D$ with sources $(1,-1,1,-1)$, $z_{H,02}=-2$, $z_{H,13}=2$ and the other residuals zero. This is $g$-anti-invariant, and quotienting by its line is free and still exact for the middle triples. Over a field of characteristic two the canonical quotient itself is an equivariant vector space of dimension 27; the extra coordinate proved here is an integral lifting obstruction, not a finite field rank obstruction.

## One common free record across the upper wall

The equivariant aggregate $A$ already works on each named middle window and on the upper window, under actual carriage. On the upper window [CP405](upper-full-six-mixed-reflection.md) separately forces rank 28 even without equivariance. The same section putting each source aggregate in a designated one of its six tags preserves every named stage at once, since each stage imposes the same constraints on those tags. Thus $A$ also reflects lists mixing the middle and upper stage windows, not only lists confined to one window. The section certifies existence of a joint lift; it need not itself commute with carriage. Consequently $A$ is a sharp common free equivariant record for this specified middle and upper arity-three comparison: same physical labels, distinct actual stage windows, no retiming of stage parameters. The middle canonical torsion quotient or a rank-27 choice based on a root site is not such a common free equivariant record. This does not claim that all chart-dependent operators or arbitrary changes of alphabet are covered by this one quotient.

[Exact controls](../../computations/check_equivariant_middle_free_record.py).
