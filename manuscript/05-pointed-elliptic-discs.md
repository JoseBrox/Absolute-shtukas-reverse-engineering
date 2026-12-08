# 05 — Pointed elliptic discs: a concrete geometric calibration

**Status:** explicit local constructions and a global coefficient-dependent bound, proved without an announced inequality. These calibrate the Laurent-series disc requirements in the sharp Mordell target. They do not prove a conductor-dependent height bound. Track F0.5a.

**Sources.** The formal Weierstrass coordinates and Laurent expansions at the identity are classical; see J. H. Silverman, *The Arithmetic of Elliptic Curves*, Ch. IV §1 and Ch. VII ([reference](../references.md#standard-algebraic-and-analytic-tools)). The pole-band normalization comes from Alpöge's [SharpMordell statement](../references.md#motivation-and-statement-release). The explicit disc radii and pluriform calibration here are elementary estimates in that normalization, not new elliptic uniformization theory.

## E1. Normalized formal discs on a Weierstrass curve

Let $K$ be a number field and let $E/K$ be a nonsingular Weierstrass curve

```math
y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6.
```

Let $O$ be its identity, $t=-x/y$ its parameter at $O$, and $`\mathcal A=K[E\setminus\{O\}]\subset K((t))`$. The latter notation means the coordinate ring of the affine curve embedded by Laurent expansion. Smoothness and the gap theorem (or Riemann–Roch in genus one) give the genus-one pointed-curve condition: the only positive pole-order gap at $O$ is 1. In particular $x,y,x^2$ have pole orders $2,3,4$.

We seek, at each place, a scale $\mu\in K^\times$ such that substitution $t=\mu X$ preserves all Laurent orders, rescales leading coefficients by $`\mu^{\mathop{\mathrm{ord}}_t}`$, and the pole-order band $2,3,4$ admits normalized functions with every Laurent coefficient of absolute value at most one. These are the classical mathematical conditions appearing in the genus-one specialization of IsDisc in the statement release. We do not assert formal Lean verification.

### A formal equation

Put $w=-1/y$, so that $x=t/w$, $y=-1/w$. Substituting into the Weierstrass equation gives

```math
w=t^3+a_1tw+a_2t^2w+a_3w^2+a_4tw^2+a_6w^3.
```

Writing $w=t^3 U(t)$, the unique formal solution with $U(0)=1$ satisfies

```math
U=1+a_1tU+a_2t^2U+a_3t^3U^2+a_4t^4U^2+a_6t^6U^3.
```

Existence and uniqueness in $`K[[t]]`$ follow by recursion on degree: each nonconstant term on the right contains a positive power of $t$, and hence its coefficient at degree $n$ depends only on coefficients of $U$ at lower degrees. In particular, if all $`a_i`$ lie in a subring $A\subset K$, so does every coefficient of $U$. The affine functions have expansions

```math
x=t^{-2}U^{-1},\qquad -y=t^{-3}U^{-1},\qquad x^2=t^{-4}U^{-2}.
```

### Finite places

Let $v$ be a finite place. Choose $\mu$ with $`a_i\mu^i\in\mathcal O_v`$ for each $`i\in\{1,2,3,4,6\}`$. Such a scale exists by choosing sufficiently large valuation. The formal equation gives $`U(\mu X)\in1+X\mathcal O_v[[X]]`$, and its inverse and inverse square also have integral coefficients.

Under substitution $t=\mu X$, the images of $\mu^2x,-\mu^3y,\mu^4x^2$ therefore have leading coefficient one at orders $-2,-3,-4$, and all their coefficients are integral. The leading-coefficient identity for every nonzero $f\in\mathcal A$ is immediate from substitution.

In fact the coefficient-integral subalgebra is exactly

```math
\mathcal B=\mathcal O_v[\mu^2x,\mu^3y].
```

To see this, write $`x_\mu=\mu^2x,y_\mu=\mu^3y`$. The monic quadratic equation in $`y_\mu`$ gives the basis $`x_\mu^n,x_\mu^ny_\mu`$ ($n\ge0$) over $K$ and over $`\mathcal O_v`$ for the corresponding coordinate rings. Their leading coefficients in $X$ are $1,-1$ respectively and their pole orders are distinct. If a finite $K$-linear combination has integral Laurent coefficients, its coefficient at the largest pole order is integral; subtract that basis element and repeat. Conversely all these basis elements have integral Laurent coefficients. This proves equality and that $\mathcal B$ spans $\mathcal A$.

The scaled Weierstrass equation has coefficients $`a_i\mu^i`$ and discriminant $\mu^{12}\Delta$. If this discriminant is a unit, the model is smooth, so $\mathcal B$ also realizes the usual smooth-good-reduction condition. In particular, an integral Weierstrass equation with unit discriminant works with $\mu=1$.

### Archimedean places: an explicit radius

For a fixed complex embedding (including real ones), put

```math
M=\max(1,|a_1|,|a_2|^{1/2},|a_3|^{1/3},|a_4|^{1/4},|a_6|^{1/6}).
```

Choose a positive rational $\mu=1/(32\lceil M\rceil)$. We prove that the formal solution $U(\mu X)$ is analytic for $`|X|<2`$ and has $|U(\mu X)-1|\le1/4$ there.

For $|X|\le2$, write $s=\mu X$ and let $`\mathcal F_s`$ be the polynomial in $U$ on the right of the formal equation. Then $`|a_i s^i|\le16^{-i}`$. For $|U-1|\le1/4$, we have $|U|\le5/4$ and

```math
|\mathcal F_s(U)-1|
\le \frac54(16^{-1}+16^{-2})
+\frac{25}{16}(16^{-3}+16^{-4})
+\frac{125}{64}16^{-6}<\frac14.
```

Similarly its derivative is bounded there by

```math
16^{-1}+16^{-2}
+\frac52(16^{-3}+16^{-4})
+\frac{75}{16}16^{-6}<\frac12.
```

The disc is convex, so the derivative bound implies a contraction. Iteration starting at one converges uniformly for $|X|\le2$ to a holomorphic solution in the open disc, continuous on its closure, with the required bound. Its Taylor expansion is the unique formal solution previously constructed.

The inverse and inverse square have sup norms at most $4/3$ and $16/9$, respectively. Cauchy's estimate on the radius-two disc gives, for degree $n\ge1$, Taylor coefficients bounded by $`(16/9)2^{-n}\le8/9<1`$ for both functions. The constant coefficient is exactly one. This proves the normalized pole-band conditions at infinity, using the same functions as at finite places.

This local disc is not merely formal: the projective coordinates $`[t:-1:w(t)]`$ give a holomorphic map of $`|X|<2`$ into $E(\mathbb C)$, with $O$ at zero. The parameter $t=\mu X$ is recovered from those coordinates, so the map is injective and its local derivative does not vanish. It is an embedded analytic disc.

### Global coefficient-dependent bound

Suppose the given equation has all $`a_i`$ integral over $`\mathcal O_K`$. Choose $`\mu_v=1`$ at every finite place and the preceding rational scales separately at the infinite places. Define the normalized scale cost

```math
H_{\mathrm{disc}}=-\frac1{[K:\mathbb Q]}\sum_v w_v\log|\mu_v|_v.
```

Here finite absolute values and Archimedean weights are those of Chapter 0. Since $\lceil M\rceil\le2M$ and the Archimedean weights sum to $`[K:\mathbb Q]`$,

```math
H_{\mathrm{disc}}\le\log64+
\frac1{[K:\mathbb Q]}\sum_{v\mid\infty}w_v\log M_v.
```

This supplies a completely specified system of local normalized discs and an upper bound for its scale cost, using only coefficients of the equation. The unnormalized sum for $K$ is obtained by multiplying by the degree.

**Limitation.** The coefficient size of a Weierstrass model is not its reduced conductor. No estimate bounding the right-hand side by the conductor with optimal leading coefficient is proved. A choice of a nonminimal equation can artificially enlarge the coefficient bound. The actual sharp Mordell target requires an intrinsic metric comparison, descent and global control, not just this explicit local construction.

## E2. A local Archimedean pluriform bound

Let $m\ge1$, and let $\eta$ be a holomorphic $m$-differential on an embedded disc $`|z|<r`$ in a complex curve, written $\eta=f(z)(dz)^m$. Suppose its mass on that disc is at most one, with mass convention

```math
\int_{|z|<r}|f(z)|^{2/m}\,dA(z)\le1.
```

Then

```math
|f(0)|\le(\pi r^2)^{-m/2}.
```

Indeed $|f|^{2/m}$ is subharmonic, including at zeros. Its value at the center is bounded by the disk average on every radius $`r'<r`$; let $r'\uparrow r$. The result follows. If the total global mass on the curve is at most one, injectivity of the chart ensures the same local mass bound.

If $t$ is a reference parameter with $dt/dz=\mu$ at zero and the coefficient of $\eta$ in that reference parameter is $b$, then $f(0)=b\mu^m$, so

```math
\log|b|\le-m\log|\mu|-\frac m2\log(\pi r^2)
```

for $b\ne0$. At a finite place a pullback with integral series gives the analogous coefficient inequality $`|b\mu^m|_v\le1`$. These estimates are independent local facts. To apply them to the abstract IsDisc and IsIntegralForm conditions on general pointed curves, one must show the required embedded analytic chart and finite integral pullback exist; that identification is not automatic and is an open comparison task.

## Next step for P0.5a

Extend this construction from the explicit Weierstrass equation to higher-genus pointed and marked curves: build the normalized pole-order band, prove that analytic embeddings and algebraic disc norms agree, track metric changes under degeneration, and then seek a global bound in terms of reduced bad-reduction support rather than equation coefficients. The local estimates are a test case and a starting point for the intrinsic comparison, not a proof of its global positivity.
