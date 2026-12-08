# 07 — Intrinsic principal parts and all-place local comparison

**Status:** exact algebraic comparison and local estimates, independent of the announced conjectures. Tracks F0.5b–d. We use the definitions of Chapter 6, the normalization of Chapter 0, and standard one-variable Tate algebra facts from the [references](../references.md#disc-and-comparison-geometry).

**Sources.** The principal-parts exact sequence, Serre duality and the determinant of a filtered line-bundle construction are standard algebraic geometry (Hartshorne, Chs. III–IV; [references](../references.md#standard-algebraic-and-analytic-tools)). For J2, the PID/unit and Gauss-norm facts are Tate algebra theory, as exposited by Bosch and Chenevier ([references](../references.md#disc-and-comparison-geometry)). The use of these facts to transfer the specific marked-disc scale to the logarithmic pluriform coefficient is our calibration of the released definitions.

## J1. The high-pole comparison is canonical and never singular on the generic curve

Let $C/K$ be a smooth projective geometrically connected curve of genus $g\ge1$, and $P$ a rational point. For integers $2g\le a\le b$, write

```math
V_{a,b}=H^0(C,\mathcal O(bP))/H^0(C,\mathcal O((a-1)P)).
```

Let

```math
\mathcal P_{a,b}=\mathcal O(bP)/\mathcal O((a-1)P),\qquad
J_{a,b}=H^0(C,\mathcal P_{a,b}).
```

The latter is the space of high principal parts, supported at $P$, with coordinate basis $t^{-a},\ldots,t^{-b}$ modulo lower pole orders. This description uses a coordinate; the sheaf quotient does not.

**Theorem J1.** The natural restriction map

```math
\alpha_{a,b}: V_{a,b}\ \xrightarrow{\ \sim\ }\ J_{a,b}
```

is an isomorphism, and the canonical filtered determinant identification is

```math
\det J_{a,b}\simeq (T_PC)^{\otimes S},\qquad S=\sum_{k=a}^b k.
```

There is no exceptional set of points, including Weierstrass points.

**Proof.** By Serre duality, $H^1(C,\mathcal O((a-1)P))=0$, since the dual line bundle has degree $`2g-2-(a-1)<0`$. The exact sequence defining $`\mathcal P_{a,b}`$ gives the isomorphism. Its pole filtration has one-dimensional quotient at each $k$ equal to $`\mathcal O(kP)|_P`$. The ideal of $P$ modulo its square is $`T_P^*C`$, so $`\mathcal O(P)|_P=T_PC`$. Multiplicativity of determinants in filtered vector spaces gives the asserted tensor power, with no choice of splitting. ∎

For $a=2g,b=4g$, the rank is $2g+1$ and $S=3g(2g+1)$. The sign is important: these are **polar** jets, so the determinant is a power of the tangent line; its dual is the corresponding power of the cotangent line.

### Integral comparison and a computable cohomological defect

Let $R$ be a DVR, and let $\mathcal C/R$ be a proper flat relative curve extending $C$, with $P$ extending to a section in the smooth locus. Use the same definitions over $R$; the section is a relative Cartier divisor, the sheaf quotient is supported on its finite thickening, and its global sections $`J_{a,b,R}`$ are free of rank $b-a+1$. The modules $H^0$ are torsion-free; their quotient embeds in $`J_{a,b,R}`$ and is consequently free. The relative principal-part map is injective and is an isomorphism on the generic fiber. The same long exact sequence gives the precise cokernel

```math
\mathop{\mathrm{coker}}\alpha_{a,b,R}
\simeq \ker\big(H^1(\mathcal C,\mathcal O((a-1)P))
 \longrightarrow H^1(\mathcal C,\mathcal O(bP))\big).
```

Both cohomology modules on the right are finite torsion $R$-modules: their generic fibers vanish. Thus the index exponent is exactly the length of this kernel. This is the finite defect of the particular integral model, and can be determined from presentations of the integral modules or the Smith invariants of the principal-part matrix.

For smooth proper geometrically connected reduction, Chapter 6 proves $H^1(\mathcal C,\mathcal O((a-1)P))=0$, so the comparison is an isomorphism over $R$. At singular reduction no such vanishing is asserted. The defect is bounded by the length of the first cohomology module. **Stronger result:** Chapter 9 proves that the difference of these lengths is actually zero when the special fiber is geometrically connected and reduced and the section is smooth, even if the individual modules are nonzero. The general formula remains useful outside those hypotheses. This is a concrete integral problem, not an appeal to freely chosen adelic maps.

## J2. Non-Archimedean analytic embedding and logarithmic differential bound

Let $K$ now be a field with a non-Archimedean absolute value, obtained from a number field and completed for the analytic arguments as needed. Suppose a normalized marked disc of Chapter 6 has been given, possibly with coefficients in a finite valued extension. Its absolute value is taken to extend the original one for the local argument; changing its normalization by a positive power does not affect the integral conclusions.

**Theorem J2.** The formal disc induces an analytic map of the open unit disc into $C$, embedded and disjoint from the marks. If a nonzero meromorphic $m$-differential $\eta$, $m\ge1$, is holomorphic away from the marks and is logarithmically integral in the following sense,

```math
\text{for every valuation ring }W\subset K(C)
\text{ extending the given valuation of }K,\quad
\eta=c(du/u)^{\otimes m}
\quad(c\in W,\ u\in K(C)^\times),
```

then its value $b$ in the reference formal cotangent frame at $P$ satisfies

```math
|b\mu^m|\le1.
```

Here and below the assertion about the image is for the base-changed analytic curve over the disc's coefficient field. The integrality condition can be imposed on the original field and rational differential before extension.

**Proof: the map.** As in M3 choose normalized pole functions $f,h$ of consecutive orders $k=2g$ and $k+1$. They generate the function field after scalar extension, by the relatively prime degrees argument. Write

```math
f(X)=X^{-k}U(X),\qquad h(X)=X^{-k-1}V(X),\quad U,V\in1+X\mathcal O[[X]].
```

On any closed disc of radius $`0<r<1`$ in the value group of a finite extension, both series are in the one-variable Tate algebra $`T_r`$ and have constant term strictly dominating the other terms. They are units there. Express projective coordinates of $C$ rationally in $f,h$; their pullbacks are fractions in $`T_r`$. Clear denominators and cancel a greatest common divisor of the coordinates, possible because $`T_r`$ is a PID by Weierstrass division. The resulting coordinates generate the unit ideal and define a morphism to projective space from $`\mathop{\mathrm{Spec}}T_r`$. The polynomial equations of $C$ hold because they hold in the formal fraction field, which contains $`T_r`$. The construction restricts compatibly to smaller discs, as the maps agree at the generic point and the target is separated.

At $X=0$ the map is centered at $P$ and has the prescribed leading scale by the formal embedding. On every nonzero point with $`|X|<1`$, the normalized function has $`|f(X)|=|X|^{-k}>1`$. Hence its image is not any mark, since their normalized values have absolute value at most one. This remains true over finite extensions of the coefficient field. It also excludes all points of the closed-disc spectrum lying above a mark: a nonempty closed subscheme of that affine spectrum has a maximal ideal, whose residue is a finite extension by the affinoid Nullstellensatz.

The ratio $f/h$ pulls back to $`F(X)=XU(X)/V(X)\in X+X^2\mathcal O[[X]]`$. Its inverse for formal composition also has integral coefficients, by recursive inversion of a series with linear coefficient one. Both converge on the open unit disc. Thus $F$ is an analytic automorphism of that disc. The ratio is regular on the image (at $P$ it has a simple zero, and away from zero the denominator has neither pole nor zero). The automorphism proves that the constructed disc is an embedding, with inverse furnished by the analytic ratio and its inverse series.

**Proof: the coefficient estimate.** At radius $r$ the Gauss norm on $`T_r`$ is multiplicative and extends to its fraction field, so its restriction to $K(C)$ defines a valuation ring extending the original valuation. For any fraction $w$ in this field,

```math
\|w'\|_r\le r^{-1}\|w\|_r.
```

For series this follows coefficient by coefficient from $|j|\le1$ for integers $j$, and for fractions from the quotient rule and multiplicativity. Apply the logarithmic integrality hypothesis to the restricted valuation. The chosen representation $\eta=c(du/u)^{\otimes m}$, after pullback and the chain rule, bounds the Gauss norm of its coefficient in $(dX)^{\otimes m}$ by $r^{-m}$, since $`\|c\|_r\le1`$.

The coefficient belongs to $`T_r`$: the map avoids all poles of the differential, and the algebraic differential pulls back to a regular differential on $`\mathop{\mathrm{Spec}}T_r`$; applying the derivation $d/dX$ on this ring gives the analytic coefficient. Its constant coefficient is $b\mu^m$. Thus $|b\mu^m|\le r^{-m}$ for every such $r$. Radii in value groups of finite extensions can approach one from below. Let $r$ tend to one. ∎

**Relation to the statement release.** The hypothesis of J2 is the geometric IsLogarithmic condition of SharpMordellConjecture.lean. For the Laurent-series IsIntegralForm condition there is also a direct reduction: for a rational differential written in the reference formal parameter, the quotient of its coefficient by $(u'/u)^m$ is a rational function on $C$. Every valuation of $K(C)$ extending the ground valuation extends to a valuation of the ambient Laurent-series field (the valuation extension theorem). Applying IsIntegralForm there and restricting this quotient back to $K(C)$ gives the logarithmic integrality condition. This uses the rational-differential interpretation of IsPluriform or IsPolarForm, and the chain rule. It does not assert that every arbitrary Laurent series is a rational differential.

## J3. Uniform determinant comparison for disc-induced norms

Fix a normalized disc and the pole interval $`[a,b]=[2g,4g]`$, of rank $d=b-a+1$. At an infinite place fix $`0<r\le1/8`$ and give Laurent expansions of pole order at most $b$ the Hilbert norm of their values on the circle $|X|=r$, with normalized angular measure. Give $`V_{a,b}`$ its quotient Hilbert norm by lower pole functions, and give $`J_{a,b}`$ the Hilbert norm of its high principal parts on the same circle.

**Proposition J3a.** In these norms the determinant operator norm of $`\alpha_{a,b}`$ lies between $(1-r^2)^{d/2}$ and $1$.

**Proof.** Orthogonality of Fourier modes identifies the principal-part map with projection onto the modes $-b,\ldots,-a$, so it is a contraction for the quotient norm. The normalized functions $`f_k`$ have triangular high-principal-part coefficient matrix with diagonal one. The norm of their target wedge is consequently $r^{-S}$. Each source function has norm at most $r^{-k}(1-r^2)^{-1/2}$ by the square-summability of the bounded coefficients after multiplication by $r^j$. The quotient norms are no larger. Hadamard's inequality bounds the source wedge by $r^{-S}(1-r^2)^{-d/2}$. The ratio of wedge norms proves the lower bound. ∎

At a finite place, consider instead the unit lattice of classes in the scalar-extended source admitting a representative with bounded Laurent coefficients of absolute value at most one. Its image under the comparison equals the standard integral high-principal-part lattice in coordinate $X$. Indeed projection gives one inclusion, while the triangular coefficient matrix of the normalized functions is integral with diagonal one, giving integral lifts of every standard vector. This is an exact local integral comparison in disc coordinates, including when the disc was obtained by shrinking at a bad place. It is not necessarily the lattice from a prescribed stable model in J1.

These are nontrivial uniform local estimates, but the norms used in J3a are induced by the **same disc** on both sides. A global bound for the source degree in a separately specified intrinsic geometry has not been proved. Using the source norm of J3a as though it had a conductor bound would repeat the circularity of G2.

## J4. From disc-height bounds to pluriform bounds: the local step is complete

Combine M3a at infinity and J2 at finite places. For a system of discs over a number field $E$ with scales $`\mu_w`$ (finite or infinite) of finite logarithmic support at finite places, define the unnormalized cost

```math
H_E=-\sum_w w_w\log|\mu_w|_w,
```

where $`w_w=1`$ at finite and real places and $`w_w=2`$ at complex ones, using the conventions of Chapter 0. For place-dependent rational $m$-differentials with the required regularity, mass-one condition at infinity, logarithmic integrality at finite places, and nonzero reference coefficients $`b_w`$, the local estimates give

```math
\sum_w w_w\log|b_w|_w
\le m H_E +m[E:\mathbb Q]\log(8/\sqrt\pi).
```

Finite sums here use the finite-support condition of the disc and coefficient data. If the differentials are originally chosen over $F\subset E$ per place of $F$, pull them back at the places of $E$. The finite integrality argument uses the valuation restricted to $F(C)$, and the complex masses are unchanged by extension of the embedding. With the norm convention of Chapter 0 the finite logarithms of original scalars multiply by the local degree on restriction, and the infinite place weights likewise sum over extensions. Dividing by $`[E:F]`$ therefore gives the corresponding bound for the unnormalized sum over $F$:

```math
\sum_v w_v\log|b_v|_v
\le m H_E/[E:F]+m[F:\mathbb Q]\log(8/\sqrt\pi).
```

Thus any independently established bound of the form $`H_E/[E:F]\le (1+\epsilon)(\sum_{v\in S}\log Nv+\log|\mathop{\mathrm{Disc}}F|)+B`$ would transfer to the coefficient inequalities with the same leading coefficient and only an additive degree-dependent Archimedean constant. This is a conditional implication, not a proof of the required bound on $`H_E`$.

The remaining step is global. The local estimates apply even when a disc has arbitrarily small radius, and do not produce a large disc. Chapter 8 shows why the latter issue is already as difficult as abc for the simplest four-pointed line.
