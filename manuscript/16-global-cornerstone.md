# 16 — The global cornerstone and an obstruction to algebraic comparison

**Status:** GP is open. The function-field model, algebraic obstruction and local Frobenius calculations are proved independently of it. The Vojta deduction is conditional. Track F0.5c.

**Attribution.** The stable cotangent/height setting belongs to Arakelov geometry and the moduli theory of Deligne–Mumford and Knudsen; see Knudsen and Kock on the universal curve and psi classes ([global comparison references](../references.md#global-comparison-target)). The reduced counting, discriminant and height terms are those of Vojta's Diophantine–Nevanlinna framework and Masser–Oesterlé abc. Bost's slope method and the capacity approach of Bost–Chambert-Loir are major precedents for the proposed comparison; no existing result cited here establishes GP.

## GP. The precise target

Let $(C,P,Q)$ be a smooth projective geometrically connected curve of genus $g$ over a number field $K$, with distinguished rational point $P$ and disjoint reduced divisor $Q$ of degree $n$; assume $`2g+n>2`$. Let $B$ be the primes without smooth proper reduction in which the full marking has finite étale closure, and put

```math
r_K=\frac{\sum_{v\in B}\log Nv}{[K:\mathbb Q]},\qquad
d_K=\frac{\log|\mathop{\mathrm{Disc}}K|}{[K:\mathbb Q]}.
```

Write $`h_\psi`$ for the stable arithmetic degree of the distinguished cotangent line with the finite model metric and Archimedean Wolpert metric (S5). Consider the assertion

```math
\qquad\bigl(\mathrm{GP}(g,n,D,\epsilon)\bigr)
h_\psi(C,P,Q)\le (1+\epsilon)(r_K+d_K)+C_{g,n,D,\epsilon}
```

for all such objects with $`[K:\mathbb Q]\le D`$. The constant is independent of the curve and field in that range.

This is the classical stable-cotangent form of the sharp Mordell target. The corresponding definitions in SharpMordellConjecture.lean are Pair.IsGoodAt and Pair.conductor. Chapters 13–14 identify the disc quantities up to bounded errors with $`h_\psi`$ in the classical interpretation. The release also requires statements about its particular height presentations, other degree ranges and explicit Ackermann bounds; those assertions are not automatically proved by qualitative GP. By DSR1–2 it suffices to prove GP on split everywhere-stable models, with larger bounded degree and a known additive loss. For $g=0,n=3,K=\mathbb Q$, GP for all $`\epsilon>0`$ is equivalent to abc by R1 and DSR3.

The missing statement is an **upper bound for an intrinsic global degree**, not mere existence of normalized discs or a nonzero principal-part comparison. Both latter objects have already been constructed in their stated geometric settings.

## GP1. Conditional transfer to the curve case of Vojta

Fix a smooth projective geometrically connected curve $X$ over a number field $`K_0`$, and reduced divisor $Q$ with $`2g(X)-2+\deg Q>0`$. Let $P$ vary in $`X(\overline{K_0})\setminus Q`$, with $`[K_0(P):\mathbb Q]\le D`$. Set $`K=K_0(P)`$.

**Proposition.** If GP holds for these $g,n$ and bounded field degree, then for every $`\eta>0`$ and ample divisor $A$,

```math
h_{K_X+Q}(P)\le d_K+N_Q^{(1)}(P)+\eta h_A(P)+O_{X,Q,A,D,\eta}(1).
```

Heights and truncated counting functions are absolute normalized, with a fixed finite set of base primes omitted from the counting function. This is the smooth projective curve form of Vojta's inequality, with absolute discriminant.

**Proof.** After a fixed finite extension splitting $Q$, consider the classifying map from $X$ to the proper moduli stack of stable curves with the additional mark. On $X\setminus Q$ the family is constant with moving extra mark. Over $Q$ it is stabilized by attaching rational tails. The pullback of the cotangent line of the moving mark is $`\omega_X(Q)`$. Indeed before stabilization the line is $`\omega_X`$, obtained by restricting the relative differential to the diagonal in $X\times X$. Locally at a collision use a fiber coordinate $u$ centered at the fixed mark and base coordinate $t$ for the moving mark. The blowup separating $u=0$ from $u=t$ has coordinate $v=u/t$ at the moving section. The old relative differential is $`du=t\,dv`$ there. Thus the original line maps into the stabilized cotangent line with one zero along that collision, giving precisely the twist by each reduced point of $Q$.

The classifying map is the pullback of the universal stable curve along the fixed moduli point of $(X,Q)$. Over a fixed extension on which $(X,Q)$ admits a stable model, this gives a proper integral model of $X$ and the cotangent line on it. Finite model metrics and the continuous Wolpert metric on the proper complex base define a Weil height of that line. Stable uniqueness and normalized extension invariance (S5) show that

```math
h_\psi(X_K,P,Q_K)=h_{K_X+Q}(P)+O(1).
```

The fixed extension used for this height comparison does not replace $K$ in the application of GP.

Outside a fixed finite set $S$ of primes of $`K_0`$, the curve and $Q$ admit smooth proper separated finite étale reduction. This persists after extension. At a prime of $K$ outside $S$, the extra mark can fail to have such reduction only if its section meets $Q$. Consequently $`r_K(B)\le N_Q^{(1)}(P)+O_{X,Q}(1)`$: the normalized sum over all primes over $S$ is bounded independently of $K$, using $`\sum_{w\mid v}f(w/v)\le[K:K_0]`$.

Write $`R=d_K+N_Q^{(1)}(P)\ge0`$. GP gives $`h_{K_X+Q}(P)\le(1+\epsilon)R+O(1)`$. Choose $m$ such that $`mA-(K_X+Q)`$ is ample; then $`h_{K_X+Q}\le m h_A+O(1)`$, with $`h_A`$ translated to be nonnegative. If $`R\ge h_{K_X+Q}`$ the required bound already holds. Otherwise $`\epsilon R\le \epsilon h_{K_X+Q}\le\epsilon m h_A+O(1)`$. Take $\epsilon\le \eta/m$. ∎

For a fixed curve of genus at least two and empty $Q$, computable GP and computable height comparison constants would give effective bounded-degree point-height estimates when the root discriminant is bounded. None of those global constants is supplied by the preceding local work.

## GP2. The function-field analogue explains the missing degree estimate

This is the classical logarithmic Riemann–Hurwitz argument behind function-field abc and the Mason–Stothers inequality; compare Mason, *Diophantine equations over function fields*, Ch. I, and Silverman, *The S-unit equation over function fields* (1984), who gives a geometric proof using Riemann–Hurwitz. See [references](../references.md#arakelov-slopes-and-diophantine-geometry). The suggested arithmetic target line, in contrast, is an open construction.

Let $Y$ be a smooth projective connected curve over an algebraically closed characteristic-zero field, and let $\lambda:Y\to\mathbb P^1$ be nonconstant. Set $`D_0=\{0,1,\infty\}`$ and $`T=(\lambda^{-1}D_0)_{\mathrm{red}}`$. There is a nonzero map

```math
\lambda^*\Omega^1_{\mathbb P^1}(\log D_0)\longrightarrow
\Omega^1_Y(\log T).
```

At a point above the boundary the pullback of $dx/x$ has leading coefficient the ramification index in a logarithmic parameter. This coefficient is nonzero; away from the boundary the ordinary differential vanishes with ramification multiplicity minus one. Its zero divisor is the effective ramification divisor restricted away from $T$. Since the source line has degree $\deg\lambda$, one obtains

```math
\deg\lambda\le 2g(Y)-2+|T|.
```

This logarithmic Riemann–Hurwitz argument supplies both a rank-one differential line of independently controlled degree and a nonzero natural map into it. By contrast, for a number field $K$ the vector space $`\Omega^1_{K/\mathbb Q}`$ vanishes (finite separability), and $`\Omega^1_{\mathcal O_K/\mathbb Z}`$ has generic rank zero. Its torsion records ramification but cannot serve as the generic target of such a map.

A sufficient genuinely arithmetic replacement would be a naturally constructed metrized target line $`T_K`$, or controlled tensor powers, with $`h(T_K)\le d_K+O(1)`$ and a nonzero comparison $`\varphi:\psi\to T_K`$ such that

```math
\frac1{[K:\mathbb Q]}\sum_{v<\infty}\log\|\varphi\|_v\le r_K+O(1),\qquad
\frac1{[K:\mathbb Q]}\sum_{v\mid\infty} n_v\log\|\varphi\|_v
\le \delta\max(h_\psi,0)+O_\delta(1).
```

Finite norms use $`Nv^{-\mathop{\mathrm{ord}}_v}`$; $`n_v=1,2`$ at real and complex places with their ordinary absolute values. The nonzero-map degree identity gives $`h_\psi-h(T_K)`$ as the sum of these local log norms. For $`h_\psi\ge0`$, moving $`\delta h_\psi`$ to the left gives GP with coefficient $(1-\delta)^{-1}$; negative height already satisfies the upper bound after increasing the constant. This is a specification of missing input, not a deduction from an arbitrary map. The target and local estimates must be constructed independently of the height inequality (G2).

## GP3. A fixed algebraic family comparison cannot have bounded local pole distortion

On the moduli line of four ordered points, let $`\lambda\in\mathbb P^1\setminus\{0,1,\infty\}`$ be the parameter of $(0,1,\infty,\lambda)$, with distinguished mark $0$. The stable cotangent line $\psi$ on the compactification $\mathbb P^1$ has degree one. Indeed on the trivial family the relative $dx$ at $0$ has no zeros. At $\lambda=0$ the separating blowup has coordinate $u=x/\lambda$ at $0$, so $`dx=\lambda\,du`$. Stabilization at $\lambda=1,\infty$ takes place away from $0$. The divisor of the rational section is $`[0]`$.

**Theorem.** Let $m\ge1$ and let $F$ be any algebraic line bundle on this moduli line over a number field $k$ with $`\deg F<m`$. Endow the two lines with model metrics outside finitely many primes. Any nonzero rational family comparison

```math
\varphi:\psi^{\otimes m}\dashrightarrow F
```

has unbounded local logarithmic operator norm along points of the moduli line rational over $k$, at some *fixed* finite prime, even if an arbitrary fixed finite exceptional locus is excluded. In particular no such map satisfies a pointwise finite-place distortion estimate bounded by a fixed multiple of the indicator of bad reduction (plus a constant for that place). This also holds for a finite library of such rational maps if one selects a single global map from the library for each point.

**Proof.** The comparison is a rational section of $F\otimes\psi^{-m}$, of negative degree. It must have a pole at some geometric point $z$, of order $`b>0`$. Choose a finite place of $k$ splitting completely in a Galois field of definition of $z$, outside the finite set of bad model primes and primes at which distinct zeros or poles meet. Such places exist by Chebotarev. At this place $z$ is rational over the completion. Use a local parameter $\tau$ at $z$ and integral trivializations of the two lines. Near $z$ the map is $\tau^{-b}$ times a unit; the model metrics have norm one in the trivializations.

By density of $k$ in its completion, choose points $`\lambda_j\in\mathbb P^1(k)`$ approaching $z$ with $`\mathop{\mathrm{ord}}_v\tau(\lambda_j)\ge j`$, avoiding $z$ and every fixed finite excluded set. Then

```math
\log\|\varphi(\lambda_j)\|_v
=b\,\mathop{\mathrm{ord}}_v\tau(\lambda_j)\log Nv+O_v(1)
\longrightarrow+\infty .
```

At this fixed place the reduced conductor contribution is either zero or $\log Nv$. Hence neither that indicator nor any fixed additive term controls the local norm. For a finite library choose a distinct splitting prime for a pole of each map and use weak approximation simultaneously at those primes. Every map has unbounded local distortion at its designated prime along the resulting sequence. If $k=\mathbb Q$, impose also $`0<\lambda_j<1`$ by weak approximation at infinity; this applies to positive primitive abc triples. ∎

The same argument applies to the determinant of a generically invertible rational vector-bundle comparison whose determinant Hom line has negative degree. It is not a no-go theorem for arbitrary arithmetic correspondences, prime-dependent maps, growing interpolation systems, or globally compensated finite-place losses. It rules out a fixed algebraic rational map or finite fixed library with each finite-place pole cost controlled only by reduced support.

## GP4. Elementary Frobenius and cyclotomic lifts retain the wrong size

**Proposition GP4a.** For an odd prime $p$ there is an integral homogeneous polynomial of degree $p-3$,

```math
C_p(A,B)=\frac{(A+B)^p-A^p-B^p}{pAB(A+B)}.
```

If $a,b,c$ are pairwise coprime nonzero integers with $a+b=c$ and $p\mid abc$, then $`p\nmid C_p(a,b)`$ and

```math
v_p(c^p-a^p-b^p)=1+v_p(abc).
```

**Proof.** Intermediate binomial coefficients are divisible by $p$. Their sum after division by $p$ vanishes for $A=0$, $B=0$ and $A+B=0$ (odd $p$). These three primitive distinct linear factors divide the integral polynomial. At $A=0$ the quotient evaluates to $B^{p-3}$, by taking the coefficient of $A$ in the numerator divided by $p$. At $B=0$ the result is $A^{p-3}$. At $B=-A$ write $C=A+B$ and compare linear terms in $C$: they are $-pA^{p-1}C$ in the original numerator and $-pA^2 C$ in the denominator. The result is again $A^{p-3}$. Exactly one of $a,b,c$ is divisible by $p$, and the corresponding reduction of $`C_p`$ is a unit. ∎

The divided Frobenius defect is transverse to all three boundary components, but its valuation still contains the entire contact depth of the bad prime. For positive triples, writing $x=a/c\in(0,1)$ yields

```math
C_p(a,b)=c^{p-3}\frac{1-x^p-(1-x)^p}{p x(1-x)},\qquad
\frac{2}{p}c^{p-3}\le C_p(a,b)\le 2c^{p-3}.
```

The lower bound uses $x^p+(1-x)^p\le x^2+(1-x)^2$; the upper uses $1-(1-x)^p\le px$ and its symmetric version. Thus for $`p>3`$ the natural integral transverse factor grows at a positive power of $c$.

**Proposition GP4b.** The direct cyclotomic lift of the cross-ratio has a logarithmic first derivative of full height at infinity. For positive $a+b=c$, define

```math
[n]_q=1+q+\cdots+q^{n-1},\qquad x(q)=\frac{[a]_q}{[c]_q}.
```

At $q=1$ the identity $`[a]_q+q^a[b]_q=[c]_q`$ gives $`1-x(q)=q^a[b]_q/[c]_q`$. Since $`[n]'_1/[n]_1=(n-1)/2`$,

```math
\left.\frac{x'(q)}{x(q)(1-x(q))}\right|_{q=1}=-\frac c2 .
```

Indeed $x'(1)=-(ab)/(2c)$ and $x(1)(1-x(1))=ab/c^2$. The logarithmic cotangent factor has Archimedean logarithmic size $\log c-\log2$, not an arbitrarily small multiple of the height. Rescaling the deformation parameter by a rational scalar redistributes log norms but cannot remove the global contribution by the product formula.

These tests do not refute an absolute Frobenius comparison. They show that a successful one cannot be justified by the ordinary divided Fermat defect or the first derivative of the elementary $q$-integer deformation alone.

## Research direction

The normalized cotangent metric, integral realization, potential stable descent and classical disc-height comparison no longer require a new positivity theorem. What does require one is a prime-sensitive global mechanism supplying a degree budget and small Archimedean loss, without paying every contact depth. GP3 forces any approach with uniformly reduced local distortion to go beyond a fixed algebraic rational family map. GP4 exposes the failure of the simplest Frobenius lifts to do that.

An adelic capacity criterion likewise cannot be invoked just from existence of individual admissible discs: their product of radii is the quantity to be bounded. A proof must first derive a quantitative coupling among different places (or a global cancellation of depth-dependent losses), then prove nonvanishing and effectivity for that construction. We have not found that coupling.

The independent analytic target still asks for a positive global spectral realization. GP alone is not claimed to imply Artin holomorphy, extended RH, or every other announced conjecture.
