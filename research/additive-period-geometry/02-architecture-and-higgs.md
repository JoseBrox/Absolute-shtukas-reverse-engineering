# AP4–AP5 — An exploratory arithmetic Milnor–Wood and period-geometry architecture

**Status:** speculative synthesis and explicit conditional proof target. The Legendre benchmark and the line-degree calculation below are rigorous. Neither a new geometry nor the required arithmetic positivity/weight-changing maps are constructed. No identification with Scholze's or Alpöge's constructions is asserted.

## Source fingerprints and intellectual debts

The 7 December 2026 [statement announcement](../../references.md#motivation-and-statement-release) reports a candidate absolute-shtuka definition, sharp effective Diophantine inequalities and a new Stepanov-style analytic proof, while acknowledging possible priority of Scholze and collaborators. Its author explicitly says that he has not studied the relevant work. The phrasing is **not evidence** that a different definition exists, nor does it determine the mechanism.

The statement-only archive was inspected again in this investigation (41 Lean files; SHA256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`; no redistribution). In `SharpMordellConjecture.lean`, the namespace `Arithmetic.MilnorWood` occurs at lines 20, 40, 70, 84, 119, 140, 174 and 214 within the enclosing module namespace. It defines the pointed-curve, disc, height and pluriform specifications, including `PointHeightAt` (62), `MarkedHeightAt` (160), `DivisorHeightAt` (195) and `PairHeightWith` (200); `Rings` (779–780) incorporates the point/pair diagonal assertions into the full `Statement` at 782–783. The terminal theorem (785) has an unproved placeholder. Not every later sharp inequality belongs to this namespace. The name is a potentially informative clue, not a proof or a declaration of the hidden definition.

Milnor and Wood's classical inequalities constrain Euler classes of flat bundles. In weight-one variations of Hodge structures over a smooth complex curve $Y$ with logarithmic boundary $D_Y$ and suitable unipotent monodromy, the rank-one nonflat Hodge summand $L$ has a nonzero Higgs component

```math
\theta:L\longrightarrow L^{-1}\otimes\Omega^1_Y(\log D_Y).
```

Polarization supplies the dual Hodge line; the nonzero line morphism implies $2\deg L\le\deg\Omega^1_Y(\log D_Y)$ by effectivity of its zero divisor. See the precise assumptions in Viehweg–Zuo, §0, equation (0.0.2) ([sources](../../references.md#additive-period-geometry-exploratory-route-c)). This is the classical Arakelov inequality, related to but not literally identical with Milnor–Wood's topological Euler-class theorem. Pulling that Higgs morphism back along an arithmetic point does not produce a nonzero differential in the base direction: the ordinary relative cotangent space of a number field over Q is zero. The proposed arithmetic operation must specify a different base differential or a higher comparison class and prove its functoriality and estimates. Its sharp cases have a deep relationship with uniformization and Shimura curves. The arithmetic inequality of this branch is a proposed analogue, not a known transfer of the classical result.

Scholze's `Gestalten` lecture notes (joint work with Germán Stefanich), Lecture XIII, pp.117–118, especially Conjecture 13.7, already investigate metrized multiplicative monoids with roots of unity and the existence of compatible addition after suitable coverings of the non-Archimedean base Gestalt. The notes explicitly point to Lahoti–Manam and joint work with Aoki. Scholze's February 2026 [MathOverflow explanation](https://mathoverflow.net/questions/508398/how-far-is-scholzes-vision-for-shtuka-over-operatornamespec-mathbbz-f) describes a desired analogue of tilting with varying addition. That direction is existing work. Lecture XIII, p.118, also explicitly notes the rational vanishing of maps between different Tate twists on the special locus $d(1,\zeta_p)=0$; this is a constraint on candidate operations there, not a global no-go theorem. Conjecture 13.7 does not provide an Archimedean norm comparison. Lorscheid's blueprints, Borger's Lambda geometry and Connes–Consani's arithmetic site/absolute geometry are additional precedents; see the bibliography. The particular quantitative period-norm mechanism is the hypothesis explored here.

Alpöge's November [note on RH](https://alpo.ge/remark.pdf), p.1, describes chaining theta lifts to mimic multiplicity, with length on the order of the square root of the von Mangoldt sum parameter. This motivates investigating operators on arithmetic geometric objects rather than differentiating integers as scalar functions. The note is source evidence for the motivation, not an imported proof of any December claim or a demonstration that the same operations yield abc. See [Rubinstein's public reading notes](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) for the earlier analytic argument. No attempt is made here to reproduce or verify the full earlier formal development.

A possible deeper layer is a geometry of the additive relation in which logarithmic period extensions are coupled by global transport and a quantitative weight-changing comparison. Habiro objects could then realize parts of it. One must construct the operations, not infer them from the analogy.

## AP4a. The Legendre height benchmark

For a primitive positive triple $a+b=c$, set $x=a/c$, and take the elliptic curve over $\mathbb Q$

```math
E_x:y^2=z(z-1)(z-x).
```

Its classical j-invariant is

```math
j(E_x)=256\frac{(1-x+x^2)^3}{x^2(1-x)^2}
=\frac{256(a^2+ab+b^2)^3}{a^2b^2c^2}.
```

Put $q=a^2+ab+b^2=c^2-ab$. Since $\gcd(a,b)=1$, the integer $q$ is coprime to $abc$: reducing modulo a prime dividing one member leaves the square of a unit. Thus cancellation in the reduced j-fraction is at most 256. Also $3c^2/4\le q\le c^2$ and $a^2b^2c^2\le c^6$. Consequently its ordinary multiplicative height $H(j)$ satisfies

```math
(27/64)c^6\le H(j(E_x))\le256c^6.
```

In particular $h(j(E_x))=6h(x)+O(1)$ uniformly, where $h(x)=\log c$. Over number fields the same $O(1)$ comparison follows from the degree-six morphism of projective lines defined by the relatively prime homogeneous numerator and denominator.

The standard stable Faltings height comparison (Silverman, *Heights and elliptic curves*, Proposition 2.1; see [sources](../../references.md#additive-period-geometry-exploratory-route-c)) gives

```math
12h_F^{\mathrm{st}}(E)=h(j(E))+O(\log(2+h(j(E)))).
```

For clarity, the usual argument is as follows. Work over an extension over which $E$ has semistable reduction; stable height and j-height are normalized by the degree of that extension and do not change under further extension. At a finite place the semistable minimal discriminant exponent is the pole order of $j$, using the Tate curve formula at multiplicative reduction and integrality at good reduction. The Faltings height discriminant formula adds the infinite terms $-\log(|\Delta(\tau)|(\Im\tau)^6)$, up to a universal convention constant, with $\tau$ in the modular fundamental domain and $\Delta$ the usual normalized modular cusp form. Its convergent product and the q-expansion of $j$ give, writing $y=\Im\tau$,

```math
-\log|\Delta(\tau)|=2\pi y+O(1),
\qquad
\log^+|j(\tau)|=2\pi y+O(1)
```

uniformly: at the cusp the leading terms are uniform and away from the cusp use compactness, with $\Delta$ nonzero. Since $y\ge\sqrt3/2$, the remaining $6\log y$ is bounded in absolute value by $O(\log(2+\log^+|j|))$. Averaging using concavity of log proves the comparison. The discriminant formula, semistable reduction and the modular expansions are classical inputs, not new theorems of this branch.

It follows that

```math
\boxed{2h_F^{\mathrm{st}}(E_x)=h(x)+O(\log(2+h(x))).}
```

The curve has good reduction away from primes dividing $2abc$, directly from the displayed equation and its discriminant $16x^2(1-x)^2$ over the localized integers. No claim about its minimal discriminant or semistable model at the other primes is needed.

## AP4b. A precise conditional arithmetic Hodge-slope test

Let $K$ be a number field of degree $d$, and $S$ a finite set of finite places. Define a benchmark metrized line

```math
\mathcal B_{K,S}
=\mathfrak D_{K/\mathbb Q}^{-1}\prod_{v\in S}\mathfrak p_v^{-1}
```

with its indicated fractional ideal at the finite places and ordinary absolute value at infinity. Use normalized Arakelov degrees, ordinary absolute values at complex embeddings with multiplicity two, and $|z|_v=(Nv)^{-\mathrm{ord}_v(z)}$ at finite primes. Then

```math
\widehat{\deg}_{\mathrm{norm}}\mathcal B_{K,S}
=\frac{\log|\mathrm{Disc}K|+\sum_{v\in S}\log Nv}{d}
=d_K+r_K(S).
```

This is a specified degree benchmark, **not an absolute cotangent sheaf** or a constructed nonzero generic differential of the integers. Ordinary Kähler differentials of a number field over Q vanish. Earlier arithmetic Kodaira–Spencer approaches, including Faltings's obstruction for certain axioms, Buium's arithmetic differential geometry, Mochizuki's Hodge–Arakelov comparison and Dupuy–Zureick-Brown's modified Deligne–Illusie classes, must be taken into account; none is identified with the missing absolute comparison.

For an elliptic curve $E/K$, let $\overline L$ denote its one-dimensional Hodge space of invariant differentials with stable metrics. This means the finite local Néron differential norms after potential semistable reduction, restricted to the original rational line with the original absolute values, and the Faltings Archimedean norm. When passing from a semistable extension $E_w/K_v$ to the norm on the original line, take the power $1/[E_w:K_v]$ of the norm using the ideal-normalized absolute value of $E_w$; it then extends the original absolute value of $K_v$. The finite norms may have fractional ideal exponents, not be norms from integral rank-one lattices over $K$ itself. Semistable base change and uniqueness give stable compatible norms; the normalized degree is $h_F^{\mathrm{st}}(E)$ up to a fixed convention constant. We choose the convention giving equality. Degree and operator-norm identities for such a line are simply the weighted sum of logs in a rational frame, hence still follow from the product formula. Equivalently a suitable tensor power clears its finitely many local denominators; one must not claim effectivity or a uniform tensor exponent without proof.

It is important that the conductor and discriminant on the target below are those of the **original** base $K$. Merely passing to a potentially ramified extension and using its larger $r+d$ budget could spoil the sharp leading coefficient. The use of stable Hodge metrics avoids silently spending that extra discriminant in the formal reduction; the actual descent of any proposed new operator remains an independent obligation.

**Conditional proposition AP4b.** For a positive integer $m$, suppose there is a nonzero K-linear map of finite-dimensional adelically metrized spaces

```math
u_m:U_m\longrightarrow
\mathcal B_{K,S}^{\otimes m}\otimes\overline L^{-2m}=:T_m.
```

Assume $U_m$ is given independently of the desired inequality with actual full finite lattices outside finitely many places standard, compatible Archimedean Hermitian norms, and normalized minimum quotient slope at least $-A_m$. Let

```math
\ell(u_m)=\frac{1}{d}
\left(\sum_{v<\infty}\log\|u_m\|_v+
\sum_{v\mid\infty} n_v\log\|u_m\|_v\right)\le B_m.
```

Here $n_v=1,2$ at real and complex places. Then

```math
2h_F^{\mathrm{st}}(E)\le r_K(S)+d_K+\frac{A_m+B_m}{m}.
```

**Proof.** Let $Q_m=U_m/\ker u_m$ with induced quotient metrics (at finite places use the quotient lattice; at infinity the orthogonal quotient). It is a nonzero line and $\widehat{\deg}_{\mathrm{norm}}Q_m\ge-A_m$ by the slope assumption. The induced isomorphism $Q_m\to T_m$ has the same operator norms as $u_m$, since the quotient metric takes the infimum of lifts, attained locally in these finite-dimensional norms. In rational frames the product formula gives $\widehat{\deg}Q_m-\widehat{\deg}T_m=\ell(u_m)$. Thus $\widehat{\deg}T_m\ge-A_m-B_m$. Its degree is $m(r_K+d_K-2h_F^{\mathrm{st}}(E))$. Divide by $m$. QED.

**Conditional consequence for rational abc.** Apply this with $K=\mathbb Q$, $S$ the prime support of $2abc$, and $E=E_x$. Suppose, independently of any abc/Vojta-type bound, that for every $\eta>0$ all these triples admit some $m,U_m,u_m$ as above with

```math
(A_m+B_m)/m\le\eta h(x)+C_\eta
```

where $C_\eta$ is uniform over the triples. AP4a and AP4b then give

```math
(1-\eta)h(x)\le\log R+O(\log(2+h(x)))+C_\eta+\log 2.
```

Absorb the logarithmic error into any positive multiple of $h(x)$ and a uniform constant, then choose $\eta$ and that multiple sufficiently small to obtain every abc exponent $1+\varepsilon$. If the constants in the map estimates and the height comparison are effectively available, the absorption is effective. This does not produce the explicit constants in the announced statement. No $u_m$ with the required independent estimates has been constructed.

**Audit clarification: necessary size of the error and the converse.** In this rational benchmark, the abstract existence of maps satisfying the numerical budget, without an independently proved norm estimate, is equivalent to ordinary abc. Indeed take $m=1$ and the trivial metrized source $U_1=\mathbb Q$ of degree zero. Any rational isomorphism to $T_1$ has signed total log norm $-\widehat{\deg}T_1=2h_F^{\rm st}(E_x)-r_{\mathbb Q}(S)$. The assumed abc inequality, together with AP4a and absorption of the logarithmic error, would bound its positive part by $\eta h+C_\eta$ for each $\eta>0$. Thus existence of a rational linear map itself is not progress; the independent estimate is the entire arithmetic content.

Conversely AP4b implies, for every admissible map and its proved slope and norm bounds,
$\frac{A_m+B_m}{m}\ \ge\ 2h_F^{\rm st}(E_x)-r_{\mathbb Q}(S).$
For the infinite exceptional sequence in AP3c the right side is at least $6.563\sqrt h/\log h-O(\log(2+h))$. Here $S$ can be the support of $2abc$, which equals that of $abc$ for primitive positive triples. In particular a uniform $O(\log(2+h))$ bound on the combined normalized error is ruled out, even for growing $m$. The original epsilon-dependent target remains admissible.

The analogy with Stepanov is that increasing multiplicity could increase $m$ faster than the error budgets. Taking tensor powers of a fixed map and scaling a fixed estimate does not improve the normalized error; the class of possible $U_m$ and the slope/size estimates must be justified separately. In particular the existing TN2 minimization obstruction is not avoided by calling a direct trace map a Hodge comparison.

## AP5. A concrete classical coupled period test object

On the open projective line with punctures $0,1,\infty$, the relation $x+(1-x)=1$ is encoded in the Steinberg relation $\{x,1-x\}=0$ in Milnor K-theory. The Kummer periods of $x$ and $1-x$ and the dilogarithmic extension are classical; see Hain's *Classical Polylogarithms*, especially §§1–3, and Milnor's K-theory book in the [sources](../../references.md#additive-period-geometry-exploratory-route-c).

For an actual starting connection, take the trivial rank-three bundle on $`X=\mathbb P^1_{\mathbb Q}\setminus\{0,1,\infty\}`$, with the connection $d-A$ where

```math
A=\begin{pmatrix}
0&0&0\\
dx/(1-x)&0&0\\
0&dx/x&0
\end{pmatrix}.
```

It is algebraic, unipotent and logarithmic along the boundary on the trivial extension: $dA=0$ and $A\wedge A=0$ on a curve, hence it is flat. With $`\ell=-\log(1-x)`$, the vector $(1,\ell,\mathrm{Li}_2(x))^\mathrm t$ is a local horizontal section on a branch normalized by the convergent power series near 0, since $d\ell=dx/(1-x)$ and $d\mathrm{Li}_2(x)=\ell\,dx/x$. This is an elementary fragment of the classical polylogarithm connection, **not a new motivic construction**. Its analytic realization already couples extension layers; Kummer periods and the full polylogarithm local systems have rich established realizations.

What is not furnished by this fact is a functorial rational comparison recovering the three AP2 local channel norms, an integral/ramified descent of such a comparison, a canonically metrized arithmetic quotient with independently bounded minimum slope, or a mechanism producing the AP4 maps. The vanishing of the Steinberg symbol is not a bounded splitting of these extensions. Adding independently chosen logarithms to a common matrix, or declaring a derived cone contractible without analyzing its metric, does not solve AP3. There is also a weight constraint: in ordinary rational mixed Hodge structures a mixed-Tate object has only even weights, so a morphism to or from the pure weight-one $H^1$ of an elliptic curve is zero (by strictness of the weight filtration). The same parity restriction holds for a Tate twist of this weight-one object. Its Hodge line is a filtered complex realization, not a rational subobject of $H^1$. An arithmetic Higgs component is not automatically an ordinary motivic morphism. A proposal must specify what the comparison actually is and how its weight changes. This observation does not exclude suitable tensor constructions, extension operations or other filtered realizations. A p-adic continuation of the dilogarithm must be constructed with precise branches/domains or a cited applicable theorem; it is not assumed to be overconvergent on every boundary tube. The known Cartier and capacity obstructions in the main manuscript remain relevant.

## Proposed acceptance test for the deeper geometry

1. Specify the common object, its scalar/period realizations, comparison domains and exact descent maps (or coherent higher maps), including the frame transitions on the three boundary charts and ramification. The object must have nontrivial arithmetic content not forced by adding separate local modules.
2. Prove a nonzero surviving class and identify the actual global degree formula in which the normalized logarithmic norm occurs. Check ranks, determinant signs, all kernels and quotient metrics; explain AP2's local bounds on an explicitly identified part of the object, and account for the additional losses required by AP3c in the global comparison. Do not require the exact uncorrected joint budgets globally.
3. Supply an independently controlled source and weight-changing operation (AP4), not a restatement of abc or an unrestricted linear optimization. Verify tame/wild and nonprincipal-ideal behavior before making a number-field claim.
4. Only with a noncircular height estimate in hand investigate the other announced arithmetic targets. For ERH/Artin a separate intrinsic analytic comparison of actual L-functions and a multiplicity or positivity theorem are required. The earlier theta-lift and Stepanov ideas are motivation, not a proved bridge.

The architecture under investigation can be summarized as: multiplicative geometry and additive relation -> coupled period extensions/connection -> absolute Frobenius-modification objects -> independently proved arithmetic slope inequality. Every arrow after the classical period object is conjectural. The initial local estimates and obstructions make this a falsifiable alternative, not a completed theory.
