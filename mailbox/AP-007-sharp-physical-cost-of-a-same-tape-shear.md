# The exact physical carry cost of a same-tape shear

1 January 2027 · A necessary test for comparing the uniform modular shear with an unwrapped integral actor on one inherited finite measured carrier. The test is independent of prime and does not rule out a common construction that explicitly carries quotient noise or pays for the carry.

## Sharp cost with the same literal derivative

Let $N\ge2$ be any integer and let $X,Y$ be integer marks on one finite probability space. Suppose $g_a$ is a probability-preserving reindexing of that space, preserving the **literal integer** $Y$, and
\[
 X\circ g_a\equiv X+aY\pmod N.
\]
Let $C_a=X+aY-X\circ g_a$. Since the conditional law of $X$ on each actual $Y$-fibre is unchanged by $g_a$, the integral multiple $C_a$ of $N$ has conditional mean $aY$. Put $aY/N=k+r$, $k\in\mathbb Z$, $0\le r<1$. Every integer $w$ satisfies $(w-k)(w-k-1)\ge0$. Applying this to $w=C_a/N$ gives the exact lower bound
\[
 \mathbb E(C_a^2\mid Y)\ \ge\ (aY)^2+N^2r(1-r).
\]
Equality requires the two adjacent multiples of $N$ (one if $r=0$).

The bound is attainable simultaneously for all integer $a$. On a finite tape take, conditionally on each $Y$, uniform $X$ on the same $N$ consecutive representatives. Let $g_a$ be addition of $aY$ followed by the unique return to that section. These are probability-preserving permutations satisfying $g_ag_b=g_{a+b}$. For a representative interval starting at $L$, the carry quotient is $\lfloor(X-L+aY)/N\rfloor$, which takes exactly the two required values with probabilities $1-r,r$.

For $a=1$ suppose further that $Y$ is uniform mod $N$, with arbitrary literal lifts and arbitrary extra labels. Since $C_1^2\ge N|C_1|$,
\[
 \mathbb E C_1^2\ge N\mathbb E|Y|\ge
 \sum_{j=0}^{N-1}\min(j,N-j)=\lfloor N^2/4\rfloor .
\]
This is the best possible universal bound: choose shortest signed representatives for $Y$ and the uniform conditional section for $X$ just described. It is not a bound for one artificially selected representative; the lower bound is over every probability-preserving same-tape implementation with these literal read constraints.

If the first read is a fixed linear functional $\ell$ on an inherited real normed carrier, comparing the unwrapped actor and the reindexing entails physical RMS error at least $\sqrt{\lfloor N^2/4\rfloor}/\|\ell\|_*$ whenever their first-read difference is this carry. Thus with a uniformly bounded read dual norm neither exact transport nor $o(N)$ physical error is possible in this class. With varying read norms the displayed factor must be retained.

There is also a signed dependence that survives arbitrary extra labels. $\operatorname{Cov}(C_a,Y)=a\,\operatorname{Var}(Y)$, so for a nonzero shear and nonconstant $Y$ the unwrapped carry is not independent of the retained record containing the literal slope. It cannot itself play the role of the independent cube in the [actual height projection identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/MainTerm.lean#L315-L353). The source introduces an independent cube first and treats its carry separately. On the exact modular action just constructed, the correction satisfies $C_{a+b}=C_b+C_a\circ g_b$, and $C_{a+N}-C_a=NY$. Reducing the formal shear forgets precisely this integer correction; these identities are not a physical height estimate.

## A lower bound even when the literal derivative can move

Let $U$ act by composition with a probability-preserving bijection and use the real $L^2$ norm of the same tape. For $a=1$ the differences between the unwrapped shear and the reindexed pair, up to a sign in the second coordinate, are $C=Y-(U-I)X$ and $D=(U-I)Y$. By unitarity,
\[
 \|Y\|^2
  =\langle Y,C\rangle+\langle (U^{-1}-I)Y,X\rangle
  \le \|Y\|\|C\|+\|X\|\|D\|.
\]
Consequently the two-read RMS discrepancy is at least
$\|Y\|^2/\sqrt{\|X\|^2+\|Y\|^2}$. This estimate needs neither residue conditions on the reindexing nor independence. Uniform $Y$ mod $N$ gives $\|Y\|^2\ge (N^2-1)/12$ by taking shortest representatives. In a bounded $N$-scale physical presentation with $\|X\|\le K N$, the discrepancy is $\Omega_K(N)$, also in the inherited metric if the map of its two named reads has bounded operator norm. This is a separate robust lower estimate, not the sharp fixed-derivative constant.

## What this tests in the sources

The [Witt shear](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/FiltrationLiouville/ModPrimes.lean#L137-L155) and [uniform residue calculation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/FiltrationLiouville/ModPrimes.lean#L177-L208) use modular composition preserving uniformity, not a measure-preserving equality of unwrapped physical lifts. The [prime-sum narrow-pencil shear](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Shear.lean#L42-L71) and [swap construction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Swap.lean) separately use actual integral actors and modular laws. The formulas above obstruct the extra assertion that the same finite probability reindexing provides the unwrapped transport on one inherited bounded-scale carrier with negligible physical error. They do not contradict either source, identify the two actual source actors, or equate this scalar RMS with the source digit-cone norm or its height. An extension that explicitly records the quotient, changes the geometry, or gives a non-negligible charge for the carry remains possible.

## Count only the new squared carry on a compatible residue tower

On one tape let $X$ be uniform modulo $N$ conditional on the same literal $Y$. Use the upper modular shear $g$ of slope $a$ and the standard lifts $X_q$ in $0,\ldots,q-1$ for $q\mid N$. For $q\mid q'\mid N$ put $C_q=X_q+aY-X_q\circ g$. Conditional on $(Y,X_q)$, the mean of $X_{q'}$ is $X_q+(q'-q)/2$, by averaging the actual arithmetic progression of lifts. After $g$ the analogous offset is unchanged. Therefore
\[
 \mathbb E(C_{q'}\mid Y,X_q)=C_q .
\]
Thus $C_q-aY$ is a martingale along a chain of these depths, with orthogonal squared increments (also conditionally on $Y$). The drift $aY$ is still part of the unwrapped physical bill. For unit shear and uniform $Y\bmod N$, the centered energy at $q$ is $(q^2-1)/6$ by the sharp conditional formula above, so the exact incremental cost from $q$ to $q'$ is $(q'^2-q^2)/6$ in squared first-read units. More generally with such uniform $Y$, let $d_q=\gcd(a,q)$ (and $d_q=q$ if $a=0$). The fractional part in that formula is uniform on the $q/d_q$ grid values, giving centered energy $(q^2-d_q^2)/6$. Subtract the lower centered energy for the incremental cost. This is not a summability statement for arbitrary unrelated moduli or different physical read metrics.

For a proposed dependent marked chart use the actual lower record $\mathcal G$, containing literal $Y$ and $X_q$, and first prove that the measure-preserving $g$ descends invertibly to $\mathcal G$. By equivariance of conditional expectation, with $m=\mathbb E(X_{q'}-X_q\mid\mathcal G)$ the exact projection defect is
\[
 \mathbb E(C_{q'}\mid\mathcal G)-C_q=m-m\circ g.
\]
Fibre-mean invariance, not matching fibre cardinalities, is the identifying condition. For instance take $q=2,q'=6$, $Y=3$, $a=1$, and the two upper states $0,3$ with equal mass, exchanged by the shear. The lower fibres have equal sizes but $m$ takes $0,2$ and the defect is nonzero. Joint modular uniformity alone is also not upper uniformity after conditioning on the literal slope and all other old marks. In the actual copied calibration the upper residue record factors through the preparation; if that whole preparation is retained the upper residue is already determined, not conditionally uniform. A same-tape good lower record and a descended action for that actual setting still need to be exhibited. This addendum is a test for that work, not a proof of native signed-height transport or of Witt depth reduction.
