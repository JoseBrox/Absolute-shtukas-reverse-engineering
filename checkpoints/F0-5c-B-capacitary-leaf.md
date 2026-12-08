# F0.5c-B / S021 — A genuinely transcendental adelic leaf and the capacity barrier

**Status:** explicit nonalgebraic A-analytic formal leaf, exact capacity formula, and two obstructions proved below, subject to independent review. Global positivity (GP/abc) OPEN. This investigation is independent of the Kummer-character track. **Base:** main 09cb7ae659c6ad88d974ffc07d400de20099dd1d. Task [#5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/5). It does not change the intrinsic cotangent definition or the main plan. The four-pointed benchmark of Chapter 8 and the target GP of Chapter 16 remain our tests.

## B1. The actual algebraicity theorem, and the correct tangent sign

We checked the original text of J.-B. Bost and A. Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, arXiv:math/0702593v3, https://arxiv.org/abs/math/0702593, in particular Definition 3.7, Proposition 3.5, Proposition 3.8, Example 5.12, Definition 5.16, Theorems 6.1 and 7.9 (pages 11–14, 31, 35, 38, 48–49 in the printed pagination). The formal curve must be analytic at all places, and its finite-place sizes relative to a fixed integral model must have positive infinite product (A-analyticity). Analytic convergence at every place is not sufficient.

Theorem 6.1 concerns a smooth A-analytic formal curve in an algebraic variety with the canonical tangent seminorm defined by jet evaluations; positive degree of that tangent implies algebraicity. Theorem 7.9 gives a more concrete sufficient criterion for a formal function $\varphi$ at a rational point $P$ of a smooth projective geometrically connected curve $X$: its graph must be A-analytic, the same formal function must extend meromorphically on an adapted adelic tube $(\Omega_v)$ about $P$, and the capacitary tangent degree must be strictly positive. Under these assumptions the formal function is rational on $X$. An adapted tube has nonempty affinoid complement at finite places and nonpolar complement at infinity, and agrees with a model residue tube at almost all finite places. Real tubes are invariant under conjugation. We use strict positivity, not the equality-case rationality theorem (which has additional hypotheses). In particular a nonalgebraic function satisfying the first two conditions must have nonpositive capacitary tangent degree.

For the four-pointed moduli line, the model cotangent line is $\psi\simeq\mathcal O(1)$ and its maximum-metric height for $\lambda=a/c$, $a+b=c$, $a,b>0$, $\gcd(a,b)=1$, is $h=\log c$. This differs from the intrinsic metric by a bounded constant (Chapters 13–14). The ordinary tangent of the original pointed curve has degree *minus* its cotangent degree; using that tangent directly gives the wrong sign. Instead form the projective compactification of the *fiber of the cotangent line* $V=\psi_\lambda$, with distinguished origin. Its tangent at the origin identifies with $V$. Over $\mathbb Q$ choose an integral generator $e$ of this line, so $\|e\|_p=1$ for every finite prime and $\|e\|_\infty=1/c$ for the maximum metric. Identify a rational parameter $t$ at the origin with this tangent frame, $\partial_t=e$. The projective line with $t=0$ can also be written using $z=1/t$ and $P=\infty$.

For an adapted tube let $\rho_v=1/\|e\|_v^{\rm cap}$ denote its capacitary radius in the chosen frame (not necessarily an embedded-disc radius). A sufficient *independent* construction for abc would be a nonalgebraic A-analytic formal graph on this projective line and actual analytic meromorphic extensions on tubes with

$$
\sum_{p<\infty}\log\|e\|_p^{\rm cap}\le r+C_\delta,\qquad
\log\|e\|_\infty^{\rm cap}\le -(1-\delta)h+C_\delta,
\qquad r=\log\operatorname{rad}(abc),
$$

for every $\delta>0$. Nonalgebraicity and Theorem 7.9 would force

$$0\ge \widehat{\deg}(\bar V_{\rm cap})\ge(1-\delta)h-r-2C_\delta.$$

Equivalently, one can require $\rho_p\ge1/p$ at the bad primes and $\rho_p\ge1$ elsewhere (up to a fixed finite error), and $\rho_\infty\gg_\delta c^{1-\delta}$. This is a specification, not a proof: constructing the germ and its domains independently of the desired inequality is the hard part. For comparison, the elementary lacunary series $G(t/R)$, $R=\operatorname{rad}(abc)$, already has exactly these finite disc radii and archimedean radius $R$, with total degree zero. Proving that this archimedean radius is at least $c^{1-\delta}$ would merely assume abc.

## B2. A six-root construction adapted to all three boundary components

Let $a,b,c$ be as above; put $A=qa$, $B=qb$, $C=qc$ for a nonzero rational scale $q$. Define the monic cubics

$$D(z)=(z+A)(z+B)(z-C),\qquad N(z)=(z-A)(z-B)(z+C).$$

By $A+B=C$,

$$D(z)=z^3-(A^2+AB+B^2)z-ABC,\qquad N(z)=D(z)+2ABC.$$

The six signed points $\pm A,\pm B,\pm C$ have different pairings at the three bad boundaries. With $q=1$, if $p$ is odd and $k=v_p(abc)>0$, the roots of $D$ are three distinct residue classes modulo $p$:
- If $p\mid a$: the three pairs (one root of $D$, one of $N$) are $(-a,a)$, $(-b,-c)$, $(c,b)$.
- If $p\mid b$: they are $(-b,b)$, $(-a,-c)$, $(c,a)$.
- If $p\mid c$: they are $(c,-c)$, $(-a,b)$, $(-b,a)$.

Each distance inside a pair has valuation exactly $k$; distinct pairs have unit separation. This uses $p\ne2$ and coprimality. It is an actual arithmetic dependence on which prime divides which summand, not a choice of unrelated germs at each place.

Set

$$T(z)=\frac{N(z)}{D(z)}-1=\frac{2ABC}{D(z)}.$$

This has a unique zero, at $P=\infty$, of order three. In the formal parameter $t=1/z$,

$$T(t)=\frac{2ABC\,t^3}{1-(A^2+AB+B^2)t^2-ABCt^3}.$$

At every place define the open domain and its complement by

$$\Omega_v=\{\infty\}\cup\{|D(z)|_v>|2ABC|_v\},\qquad
U_v=\{|D(z)|_v\le|2ABC|_v\}.$$

These are actual rigid analytic/complex domains. At a finite prime $U_v$ is a nonempty affinoid (the polynomial is monic and the inequality bounds $z$); at infinity it is a compact nonpolar set, invariant under conjugation. At all but finitely many finite primes $D$ is integral monic and $2ABC$ a unit, so $U_p$ is exactly the closed unit disk in the $z$ coordinate. The domains contain $P$, and the collection is an adapted adelic tube as in Definition 5.16.

For $q=1$ at any odd bad prime as above,

$$U_p=\bigcup_{\alpha:\ D(\alpha)=0}
\{|z-\alpha|_p\le p^{-k}\}.$$

Proof: if $|z|>1$, monicity and integrality give $|D(z)|=|z|^3>1$. If $|z|\le1$ and the reduction of $z$ equals none of the three distinct roots of $D$, then $|D(z)|=1$. If it equals one root $\alpha$, the other two factors are units and $|D(z)|=|z-\alpha|$. Thus the displayed identity holds also on geometric points after extension to an algebraically closed complete field. Each of the three excluded discs contains the paired root of $N$. The clusters genuinely shrink with the full depth at all three boundaries, with different pairings at different primes. The place 2 and arbitrary rational rescalings are handled by the polynomial inequalities themselves below; no unjustified disjointness claim is made there.

## B3. An explicit nonalgebraic A-analytic formal graph (proved)

Choose the single global lacunary series

$$G(s)=\sum_{n\ge1}s^{n!},\qquad
\varphi(t)=G(T(t)).$$

It is well defined formally over $\mathbb Q$, since $T$ vanishes to order three. On each $\Omega_v$ the rational function $T$ is analytic and $|T|_v<1$, hence the indicated sum converges uniformly on compact complex subsets or on rigid affinoids on which $|T|$ has supremum strictly less than 1. More explicitly, the open disk is covered by the smaller closed disks, and pulling back their analytic sums along $T$ gives compatible analytic functions. Thus the same formal germ has genuine analytic extensions at **all** places, not just independent germs with a common tangent.

For $q=1$, $T(t)$ has integer Taylor coefficients by the displayed denominator with constant term one, so $\varphi(t)\in\mathbb Z[[t]]$. For any fixed rational $q$, the coefficients lie in $\mathbb Z[1/M][[t]]$ with $M$ divisible by the denominators of $A,B,C$. The graph in the formal completion of $\mathbb P^1\times\mathbb A^1$ at $(\infty,0)$ is smooth (projection to $t$ is an isomorphism) and extends as a smooth formal graph over $\mathbb Z[1/M]$. It is analytic also at the finitely many omitted primes by B2. Bost–Chambert-Loir Proposition 3.8 therefore proves A-analyticity.

**Nonalgebraicity.** For any complex root of unity $\zeta$, the terms $(s\zeta)^{n!}$ equal $s^{n!}$ for all sufficiently large $n$. As real $s$ increases to 1 from below, that tail tends to $+\infty$ (the partial sums of arbitrary length approach their lengths). The finitely many early terms stay bounded. Thus $G$ is singular at every root of unity. An algebraic function over $\mathbb C(s)$ can have only finitely many singularities, from the leading coefficient and discriminant of a defining separable polynomial and infinity. Hence $G$ is transcendental over $\mathbb C(s)$, and in particular over $\mathbb Q(s)$. If $G(T(t))$ were algebraic over $\mathbb Q(t)$, it would be algebraic over $\mathbb Q(T)$ because $\mathbb Q(t)$ is finite over $\mathbb Q(T)$ (nonconstant rational substitution). The substitution of $T(t)$ into $\mathbb Q((s))$ is injective, since $T$ has nonzero positive order. This would make $G(s)$ algebraic over $\mathbb Q(s)$, a contradiction.

We have thus constructed the sought type of *genuinely nonalgebraic* formal leaf, satisfying the full adelic analyticity condition and with explicit domains which use all three bad boundaries. It remains to calculate its tangent degree; nonalgebraicity alone cannot give a positive degree.

## B4. Exact capacity and why the attempted proof stops (proved)

The capacitary tangent norm at $P=\infty$ for the coordinate vector $\partial_t$ on the tube B2 is

$$\boxed{\|\partial_t\|_v^{\rm cap}=|2ABC|_v^{1/3}.}$$

At infinity, the Green function of the exterior of a polynomial lemniscate with pole at infinity is $(1/3)\log(|D(z)|/|2ABC|)$ on $\Omega_\infty$ (and zero on $U_\infty$). It is harmonic off infinity on the exterior, vanishes on the boundary, and behaves like $\log|z|-(1/3)\log|2ABC|$ at infinity because $D$ is monic. This gives logarithmic capacity $|2ABC|^{1/3}$ and the displayed tangent norm. The exterior is connected by the maximum modulus principle: a bounded component of $|D|>|2ABC|$ would violate it. At finite places this is precisely Bost–Chambert-Loir Example 5.12: the rational function $D/(2ABC)$ has sole pole at infinity, of degree 3, and leading coefficient $1/(2ABC)$ in the local parameter $t$. Their formula for the capacitary tangent norm is the reciprocal cube root of the absolute leading coefficient. This also handles $p=2$, all cluster configurations, and the rational rescaling. No approximation to a capacity is used.

The product formula now gives

$$\widehat{\deg}(T_P\mathbb P^1,\|\cdot\|^{\rm cap})=-\frac13\sum_v\log|2ABC|_v=0.$$

This is the borderline, not the strictly positive case of Theorem 7.9. In fact no adapted tube with all local capacitary norms no larger than these and at least one strictly smaller can support meromorphic extensions of this same germ: its degree would then be positive, contradicting B3 via that theorem. This conclusion is conditional only on the tube remaining adapted and supporting the extensions; it does not assert that every topological enlargement strictly decreases capacity.

To see the obstruction in the dual-cotangent normalization explicitly, take $q=c^{-2}$ and identify $\partial_t$ with the integral frame $e$ from B1. Then

$$\log\|e\|_\infty^{\rm cap}=\tfrac13\log(2abc)-2\log c\le-\log c-\tfrac13\log2.$$

Thus the archimedean estimate has the **correct positive-degree sign** and even the full height coefficient. But at finite primes

$$\log\|e\|_p^{\rm cap}
=\left(2v_p(c)-\tfrac13 v_p(2abc)\right)\log p.$$

At a prime $p\ne2$ dividing $c$ with depth $k$ the norm is $p^{5k/3}$, not bounded by $p$. At primes dividing $a$ or $b$ there are gains $p^{-k/3}$ (and the factor of 2 is explicit). The finite sum is exactly $2\log c-\frac13\log(2abc)$, which cancels the archimedean gain. Choosing another rational scale redistributes the contributions and cannot change their sum. For balanced triples the finite sum is approximately $h$, not a proved reduced-conductor bound. Choosing different rational scales at different primes would define different formal functions, which does not meet the common-germ hypothesis of Theorem 7.9.

This is a nontrivial test of S021: it produces correct local clustering and the right archimedean sign, but pays the entire multiplicity in the global potential identity. It does not show that a more sophisticated leaf cannot do better.

## B5. General obstruction for single rational lemniscate pullbacks (proved)

Let $D(z)$ be any polynomial over a number field of degree $d\ge1$, leading coefficient $D_d\ne0$, and $T(z)=\alpha/D(z)$ for $\alpha\ne0$. Let positive local radii $r_v$ equal 1 almost everywhere, with the finite thresholds in the allowed rational powers of the value group so the complements are affinoid; use the standard product-formula normalization of absolute values (or include the usual local weights). Consider the tubes $\Omega_v=\{|T|_v<r_v\}$ containing infinity. The same polynomial lemniscate calculation yields

$$\|\partial_t\|_v^{\rm cap}=\left(\frac{|\alpha/D_d|_v}{r_v}\right)^{1/d}.$$

Consequently the normalized tangent degree is exactly

$$\frac{1}{d[K:\mathbb Q]}\sum_v w_v\log r_v,$$

where $w_v$ are the weights for the selected absolute values (for ideal-norm finite places and all complex embeddings counted separately the weights are one). It has **no dependence on the coefficients of the polynomial or on the scale** once the outer radii are fixed. In particular with all $r_v=1$, arbitrarily clever rational polynomial clusterings in a single pullback give degree zero. More generally, if an outer nonalgebraic A-analytic germ itself admits analytic meromorphic continuation to the adelic disks of radii $r_v$, then by Theorem 7.9 its radius product cannot exceed one in the product-formula normalization. Pullback on these lemniscates cannot change that.

This statement concerns the specific tubes arising from a single rational function with sole zero at the marked point. It does not exclude domains obtained by analytic continuation beyond the preimage disks, multiple interacting rational coordinates, or genuinely different arithmetic-dependent formal leaves.

## B6. Why the natural logarithmic leaf fails even before positivity (proved)

The six-root identity suggests the simpler logarithmic function

$$\varphi_{\log}(t)=\log(N/D)=\log(1+T(t)).$$

It has analytic extensions on the same tubes, using the power series on $|T|<1$. The first two Taylor coefficients vanish because $a+b=c$. One might hope this cancellation removes the usual obstruction to using a logarithmic formal leaf in Bost's criterion.

It does not. Work at $q=1$ and write $R(z)=N(z)/D(z)$. Expanding the six linear factors in $t$, the coefficient of $t^n$ in $\log R(1/t)$ for odd $n$ is

$$\frac{2(c^n-a^n-b^n)}{n},$$

and for even $n$ it is zero. In particular the first nonzero coefficient at $n=3$ is $2abc$. For any prime $p\ge5$ not dividing $abc$, the coefficient at $n=3p$ has valuation exactly $-1$: modulo $p$, its numerator is $2(c^3-a^3-b^3)=6abc$, a unit, by Fermat and $a+b=c$.

To apply the precise graph-size formula of Proposition 3.5(2), use the integral shear $(t,y)\mapsto(t,y+t)$, which preserves the size by Theorem 3.1(a) and makes the derivative at 0 a unit. The coefficient at degree $3p$ is unchanged. The Newton-polygon formula for the size $S_p$ of the resulting graph gives

$$S_p\le p^{-1/(3p-1)}.$$

Thus $\sum_p-\log S_p$ diverges over all but finitely many primes, since $\sum_p(\log p)/p$ diverges (already $\sum_p1/p$ diverges). The graph is not A-analytic. The cancellation at the first two orders does not remove the good-prime obstruction. This is distinct from B4: the logarithm fails a hypothesis of the algebraicity theorem, while the lacunary germ satisfies it and has neutral degree. Rational rescaling of the six roots or multiplying the logarithm by a nonzero rational number changes only finitely many of the good-prime coefficient tests.

## B7. Research programme after this attempt

A viable new S021 construction must achieve a strict quantitative capacity gain relative to B4, with no compensating loss in another place, while preserving a single global nonalgebraic A-analytic germ. The exact numerical target is B1. We now have a complete reproducible *neutral* example against which to check each candidate.

1. Seek a common formal function with genuine analytic continuation using **several local rational coordinates**, related by exact global functional identities, so that one can use different small-coordinate descriptions at different primes without changing the formal germ. Using independent scales or a single polynomial lemniscate does not work (B4–B5). A candidate is a globally integral diagonal/hypergeometric series with nontrivial algebraic transformations; this is exploratory, not a claimed continuation theorem. A first experiment should use the six signed roots above, two distinct rational correspondences, and prove that the formal functions agree rather than merely their first jets.
2. Require the actual A-analyticity condition (summable graph-size losses); the B6 good-prime logarithm obstruction is an immediate falsification test. An integral formal graph suffices for the size condition away from a fixed finite set. Do not use radius of convergence alone.
3. Prove the Archimedean/finite capacity estimates on the true adapted tubes. In the dual cotangent frame they must leave a total gain at least $(1-\delta)h-r-O_\delta(1)$; positive capacity cannot simply be postulated. Do not replace a single scalar by independent local scales.
4. Only after an independently verified gain, apply Bost–Chambert-Loir Theorem 7.9 (or the more general Theorem 6.1 if the new object is not a graph over a fixed algebraic curve). Extend to higher genus and effectivity separately. This route remains independent of the Kummer-character comparison.

## Verification and references

Exact finite checks were run locally using Python 3 standard-library integers and fractions: 978 primitive ordered triples with $1\le a,b\le40$, excluding $(1,1)$, 3,102 odd bad-prime cluster tests, 2,934 scaled product-formula checks, and 10,454 good-prime logarithm coefficient tests at primes $5\le p<50$. All passed. See [check_capacitary_leaf.py](../computations/check_capacitary_leaf.py). These are tests of polynomial and valuation identities, not of analytic continuation, capacity theory or the conjectural global gain.

The external theorem used here is Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, https://arxiv.org/abs/math/0702593v3; the precise statements and the finite capacity normalization were checked in the PDF, including the graph-size proof and equality-case limitations. The elementary nonalgebraicity argument, six-root identities, and complex Green function calculation are given above. No novelty claim for lacunary series or polynomial lemniscate capacity. No Lean verification, independent proof review, or effective positive capacity gain is obtained.
