# 13 — Intrinsic disc metrics and recovery of the formal source geometry

**Status:** proved here from established algebraic and analytic geometry and Chapters 6–10. This completes the qualitative two-sided metric comparison for the positive-genus pole-band definition, and the geometric embedded-disc version in genus zero, on the stable marked moduli stack. It does not give the sharp conductor bound or a uniform computable comparison constant. Tracks F0.5a–b, input to F0.5c–d.

**Sources.** The algebraic stable pointed-curve setting is Deligne–Mumford–Knudsen; the analytic skeleton and residue-ball description uses Berkovich and Baker–Payne–Rabinoff. Wolpert's canonical cusp norm, Freixas i Montplet's arithmetic geometry of pointed stable curves, and Finski's hyperbolic metric continuity supply the established Archimedean setting. The exact local radius comparisons and their normalization are the arguments below; see [intrinsic stable disc metrics](../references.md#intrinsic-stable-disc-metrics) for the precise propositions and references. No cited metric theorem supplies GP.

## S1. From pointed Laurent subalgebras to smooth proper curves

We use the classical interpretation of the statement release's IsPointedCurve. Let $K$ be a characteristic-zero field and $A\subset K((t))$ a smooth finitely generated $K$-subalgebra, with every nonzero element of order at most zero and exactly $g$ missing nonnegative pole orders. Let $`V_n=\{f\in A:\mathop{\mathrm{ord}}(f)\ge-n\}`$, including zero.

**Proposition S1.** There is a smooth proper geometrically connected curve $C/K$, with a rational point $P$, such that $A=H^0(C\setminus P,\mathcal O)$ and the given embedding is the Laurent expansion for a formal parameter at $P$. The genus is $g$.

**Proof.** Each graded piece of the pole filtration injects into $K$ by its leading coefficient. The nonnegative-order space consists only of constants: subtracting the constant coefficient of a nonconstant order-zero series would give a nonzero element of positive order. Hence $`\dim V_n\le n+1`$. If $A$ contained two algebraically independent elements, both of positive pole order, their monomials of weighted degree at most $n$ would give quadratically many independent vectors in $`V_n`$, a contradiction. Since the set of missing orders is finite, there is a nonconstant element. Thus $\mathop{\mathrm{Frac}}A$ has transcendence degree one.

The algebraic closure of $K$ in $K((t))$ is $K$: a nonzero element algebraic over $K$ has valuation zero, and its residue lies in $K$; subtracting that residue would otherwise give a nonzero algebraic element of positive valuation. Consequently the function field is regular over $K$. Smoothness and integrality identify $\mathop{\mathrm{Spec}}A$ with an open subset of its smooth proper geometrically connected completion $C$. The restricted Laurent valuation has value group $\mathbb Z$ because the pole semigroup contains every sufficiently large integer, and residue field $K$. It defines a rational point $P$ of $C$ outside the affine open. Its completed local field maps isomorphically to $K((t))$: a uniformizer maps to a series of order one, which has a formal inverse under substitution.

If another closed point $Q$ lay outside the affine open, Riemann–Roch applied to sufficiently large multiples of $Q$ would give a nonconstant function with poles only at $Q$, regular at $P$. Subtracting its value at $P$ gives a nonzero member of $A$ of positive order, impossible. Hence the complement consists precisely of $P$. The usual gap theorem at a rational point identifies the number of positive gaps with the genus. ∎

In particular the classical argument does not require guessing that the formal subalgebra is already the coordinate ring of a pointed proper curve. The hypotheses on finite generation, smoothness and finite gaps are essential.

## S2. Good reduction in the source is geometric good reduction

Let $R$ be a DVR of a number field with fraction field $K$ and residue field $k$. Assume $g\ge1$. Suppose a disc over $K$ as in Chapter 6 is given and its coefficient-integral subalgebra $B$ of $A$ is smooth over $R$ and spans $A$ over $K$ (the conditions of GoodReduction in the statement release). Use the expansion coordinate of this disc to measure leading coefficients.

**Theorem S2.** There exists a smooth proper model of $(C,P)$ over $R$ with complement of the section equal to $\mathop{\mathrm{Spec}}B$. If the additional conditions of MarkedReduction hold, the marked sections extend disjointly from each other and from $P$. For a reduced divisor with finite unramified integral quotient as in DivisorReduction, its closure on this model is finite étale and disjoint from $P$.

**Proof.** Put $`B_n=B\cap V_n`$. Each $`B_n`$ is a full finite $R$-lattice in $`V_n`$: finitely many Laurent coefficient functionals span its dual over $K$, so integrality bounds $`B_n`$ inside a finite lattice; the spanning condition gives $`B_n[1/\pi]=V_n`$ by clearing denominators. For $n\ge2g$ there exists an element $`f_n`$ of $`B_n`$ with leading coefficient one at order $-n$. The pole band provides these for $2g\le n\le4g$; multiplication by $`f_{2g}`$ extends existence inductively. Thus $`B_n/B_{n-1}\cong R`$ by the leading coefficient map for all such $n$.

Form the graded Rees algebra

```math
\mathcal R=\bigoplus_{n\ge0}B_n T^n\subset A[T].
```

It is finitely generated over $R$: choose bases for the finite initial range through degree $4g$; for any larger $n$, subtract a multiple of $`f_{2g}f_{n-2g}`$ to reduce the pole order, and use $T$ to raise the homogeneous degree of a lower-pole element. Induction proves generation. Put $\mathcal C=\mathop{\mathrm{Proj}}\mathcal R$. It is proper over $R$ (Proj of a finitely generated positively graded algebra with degree zero $R$, using a suitable Veronese subalgebra). Its affine charts are torsion-free over $R$, hence flat. Its generic fiber is $C$, by the section ring of the ample divisor $P$. The chart $`D_+(T)`$ is $\mathop{\mathrm{Spec}}B$, since the pole filtration exhausts $B$.

The closed subscheme at infinity cut out by $T$ is the Proj of $\mathop{\mathrm{gr}}B$, the graded ring of successive pole quotients. The leading-coefficient maps identify this ring with a graded subalgebra of $`R[z]`$ whose degree-$n$ piece equals $Rz^n$ for $n\ge2g$. For $m=2g$, the open chart at $z^m$ covers its Proj: any positive-degree homogeneous element has a sufficiently high power divisible in the graded algebra by $z^m$. Its degree-zero localized ring is $R$. Hence the infinity subscheme is a section isomorphic to $\mathop{\mathrm{Spec}}R$.

On the neighborhood where both homogeneous elements $`f_mT^m`$ and $`f_{m+1}T^{m+1}`$ are invertible, their quotient is a homogeneous unit of degree one. The ideal of infinity in the degree-zero chart is therefore generated by

```math
u=\frac{T(f_mT^m)}{f_{m+1}T^{m+1}}=\frac{f_m}{f_{m+1}}.
```

The quotient of the chart ring by this ideal is $R$. The chart ring is flat, and $u$ is a nonzerodivisor; because the quotient is $R$-flat, $u$ remains a nonzerodivisor on the special fiber. At the point of infinity its fiber local ring has maximal ideal generated by $u$, residue field $k$, and dimension one (the regular parameter is a nonzerodivisor and generates a nonzero maximal ideal). It is regular, and geometrically regular there since the residue point is rational and the fiber is of finite type over the perfect residue field of a number field. Thus the flat finite-presentation morphism is smooth at the section. Away from the section it is smooth by the hypothesis on $B$. The special fiber is geometrically connected, for example by proper smooth base change of connected components from the geometrically connected generic fiber.

An integral evaluation at a mark defines an $R$-point of $\mathop{\mathrm{Spec}}B$; unit differences separate their reductions, as required. In the divisor version, the quotient embeds into the generic finite reduced divisor algebra and is torsion-free over $R$. A finite unramified, flat, finitely presented algebra over a DVR is finite étale. Its spectrum is contained in the affine chart and is disjoint from the infinity section. ∎

The converse is M1 and its divisor version: smooth separated marked reduction gives the disc and the coefficient-integral algebra, and a disjoint finite étale marking scheme gives the indicated quotient. Therefore for positive genus the classical formulations of the source's reduction conditions agree with ordinary smooth pointed/marked reduction. We do not apply this pole-band Rees argument when $g=0$, since the given band would contain only zero.

## S3. Exact non-Archimedean radius on a stable pointed model

Let $`(C,P,Q_1,\ldots,Q_n)`$ be a smooth marked curve with $`2g-2+(n+1)>0`$. At a finite place suppose it admits a stable marked model over a DVR (after a finite extension if necessary). Its cotangent line at $P$ has the model norm for which $du$ has norm one for an integral parameter $u$ of the section. Use an absolute value extending the original one when passing to valued extensions.

For a reference parameter $t$, define $`R_{\mathrm{emb}}(t)`$ as the supremum of absolute derivatives in that frame of embedded analytic open unit discs centered at $P$ and avoiding the $`Q_i`$, allowing a complete algebraically closed coefficient field. For $g\ge1$ also define $`R_{\mathrm{band}}(t)`$ using the normalized pole-band conditions of Chapter 6.

**Theorem S3.** At every such finite place,

```math
R_{\mathrm{emb}}(t)=\|dt\|_{\mathrm{model}}.
```

For $g\ge1$ the same exact equality holds for $`R_{\mathrm{band}}(t)`$, with the lower bound attained by a formal disc defined over the field of the stable model.

**Proof.** Work over the completed algebraic closure. The stable marked model gives a semistable vertex set and a skeleton of $C$ punctured at $`P,Q_1,\ldots,Q_n`$. Forgetting the puncture $P$ removes its puncture ray but leaves its residue ball. Every rational component formerly had at least three special directions. Only the vertex carrying $P$ can lose a direction, leaving at least two; positive-genus vertices remain. The skeleton thus obtained is the support of the minimal skeleton of $`X=C\setminus\{Q_i\}`$. In the hyperbolic case this follows by suppressing the possible rational valence-two vertex (joining its two edges without changing their support) and using uniqueness of the stable vertex set. In the Euler-characteristic-zero cases the remaining curve is a twice-punctured projective line or an elliptic curve; the support is respectively its annular line, its good-reduction vertex, or its multiplicative loop. These are precisely the cases in Baker–Payne–Rabinoff, Proposition 4.21, Theorem 4.22 and Remark 4.24. Stability ensures that no rational leaf has to be pruned.

Since the Euler characteristic of $X$ is nonpositive, the minimal skeleton is the locus of points that have no affinoid ball neighborhood, by the same Theorem 4.22. Every point of an embedded analytic open disc has such a neighborhood within the disc, so its image is disjoint from the skeleton. Being connected and containing $P$, it lies in the single complementary ball containing $P$, precisely the tube of its smooth section in the original stable model. That ball is the open unit disc in the integral parameter $u$. Its inclusion attains derivative one in $u$, and no analytic map of the unit disc into that ball can have larger derivative: the bound follows from the Gauss norm on closed discs of radii tending to one. Changing frame gives the first equality.

For positive genus, I3 supplies normalized functions in that integral parameter and hence attains the claimed radius. Conversely, every normalized formal disc gives an embedded analytic disc by J2. To make the analytic openness in this argument explicit, let $f,h$ be the two consecutive pole functions in J2. Their ratio on the disc is an automorphism $F(X)=X+O(X^2)$ with integral coefficients and integral inverse for composition. On the open locus of the curve where $f/h$ is regular and has absolute value less than one, the function $F^{-1}(f/h)$ is an analytic inverse on the component containing $P$. Indeed composition with the disc map agrees with the identity on the germ at $P$ and hence on that connected smooth analytic component by the identity theorem. The disc image is in this component and contains it by the same identity. Thus the map is an isomorphism onto an analytic open ball, so the skeleton argument applies. ∎

The equality is insensitive to node thickness and stable base change **as a metric statement**. The frame norm itself can encode deep degeneration; it is not controlled by the indicator of bad reduction at a single prime.

## S4. Archimedean cusp metric: quantitative embedded-disc comparison

On the complex curve delete all marks including $P$. Stability makes this a finite-area hyperbolic surface. The complete curvature-minus-one metric determines a cusp coordinate $z$ near $P$, unique up to unit complex factor, in which the hyperbolic length element is

```math
\frac{|dz|}{|z|\log(1/|z|)}.
```

The Wolpert cotangent norm is specified by $`\|dz\|_{\mathrm{W}}=1`$. We use the standard unit-area embedded horocycle neighborhood at each puncture, equivalently $`|z|<e^{-2\pi}`$; see Wolpert, *Cusps and the family hyperbolic metric*, §1, and its reference to Leutbecher. No arithmetic inequality is part of this input.

**Proposition S4.** For any reference cotangent frame $dt$,

```math
e^{-2\pi}\|dt\|_{\mathrm{W}}\le R_{\mathrm{emb}}(t)\le\|dt\|_{\mathrm{W}}.
```

**Proof.** The lower bound is the embedded cusp neighborhood. For the upper bound an embedded disc restricts, after removing its center, to a holomorphic map of punctured hyperbolic surfaces. Its peripheral loop winds once around the target cusp. It therefore lifts to the covering corresponding to that cusp's cyclic parabolic subgroup, a punctured unit disc uniformized by the upper half plane modulo one translation. The lift extends over zero with a simple zero and is, near zero, the canonical cusp coordinate composed with the original map up to phase. Schwarz's lemma gives derivative at most one for the lift. The change to the frame $dt$ yields the bound. ∎

### Continuity of the cusp norm on the compactification

For completeness the following argument uses only the established continuity of the hyperbolic length element away from nodes and punctures in stable families (Finski, *Analytic torsion for surfaces with cusps II*, Theorem F, citing Wolpert and Freixas). It avoids assuming an unverified extension theorem specifically for the renormalized norm at a cusp.

Choose a common analytic coordinate chart $u$ around the section in a stable family, with $`|u|<r`$ and no other mark or node there. On a convergent sequence of smooth fibers, let $`G_j`$ be the lift of the punctured coordinate disc to the punctured unit cusp cover, extended at zero and rotated so $`G_j'(0)>0`$. It is univalent on the coordinate disc: equality of two lifted values would give equality of their images in the original embedded coordinate chart. Its derivative is the absolute leading derivative of the cusp coordinate. Schwarz's lemma gives $`G_j'(0)\le1/r`$.

The derivatives cannot tend to zero along a subsequence. Indeed, the Koebe growth and distortion bounds on a univalent function on $`|u|<r`$ imply at a fixed point $|u|=r/2$ that $`|G_j(u)|`$ is bounded above and below by fixed positive multiples of $`r G_j'(0)`$, and $`|G_j'(u)|/|G_j(u)|`$ is bounded by a fixed multiple of $1/r$. If $`G_j'(0)`$ tended to zero, its induced hyperbolic density

```math
\frac{|G_j'(u)|}{|G_j(u)|\log(1/|G_j(u)|)}
```

would tend to zero, contradicting continuity and positivity of the hyperbolic length element at the fixed point of the limiting fiber. The limiting fiber uses the punctured normalization component with its node branches as additional punctures; stability makes it hyperbolic.

By Montel's theorem, any subsequence has a further subsequence converging locally uniformly to a nonconstant univalent map into the unit disc, vanishing simply at zero. The nonzero derivative is ensured by the previous argument. On the punctured chart its induced hyperbolic density is the limiting density, by the same established continuity, local uniform convergence of derivatives and the absence of other zeros. Its germ at zero is therefore a canonical cusp coordinate for that limiting puncture (uniqueness up to phase). Its derivative at zero has exactly the limiting fiber's canonical value. This proves convergence of the absolute derivatives for the full sequence. It proves continuity and strict positivity of the Wolpert norm on the stable moduli stack, by applying the argument in local analytic charts; invariance under isomorphisms is immediate from the definition. The argument is qualitative, not a computation of a modulus of continuity.

### The positive-genus normalized pole band

M3 sends a formal normalized disc to an embedded disc of radius $1/8$ in its variable, so S4 implies

```math
R_{\mathrm{band}}(t)\le8\|dt\|_{\mathrm{W}}.
```

The other direction now follows uniformly from U1–U2. The complex stable marked moduli stack is proper and admits finitely many étale algebraic chart neighborhoods whose compact analytic subsets cover its coarse space. To see the compact-set assertion, choose a local étale chart around a preimage of each point, take a smaller relatively compact analytic neighborhood, and use openness of the chart and compactness of the coarse space to extract finitely many; their compact closures lie in charts. Work on normal affine charts (the stable moduli stack is smooth over characteristic zero). Its universal family satisfies the hypotheses of U1. Apply U2 to these compact subsets with the continuous Wolpert metric. Taking the maximum of the finitely many constants gives a number $`C_{g,n}`$ independent of the smooth marked curve and the reference frame, such that

```math
e^{-C_{g,n}}\|dt\|_{\mathrm{W}}\le R_{\mathrm{band}}(t)\le8\|dt\|_{\mathrm{W}}.
```

For algebraic fibers, the U1 charts can be chosen over number fields. At smooth points the blowup is unchanged; lift to an algebraic point of an étale chart over a finite extension, specialize the normalized functions, and choose a sufficiently small rational scale as in U2. If different archimedean embeddings require different charts or extensions, take a finite compositum of the finitely many fields and conjugates needed for those embeddings. Thus the bound is available for the source definition allowing a common finite number-field extension; it is not restricted to discs whose coefficients are arbitrary transcendental complex numbers.

No explicit value of $`C_{g,n}`$ is obtained by this compactness argument.

## S5. Global stable height and ramified metric descent

For a smooth marked curve over a number field $K$ satisfying the stability condition, choose a finite extension $E/K$ on which it admits a stable marked model at every finite place. Such an extension exists by stable reduction; a controlled choice is developed separately. Give the cotangent line its stable-model norms at finite places and Wolpert norms at infinity. Define its normalized stable degree by

```math
h_\psi^{\mathrm{st}}(C,P,\mathbf Q)
=-\frac1{[E:\mathbb Q]}
\left(\sum_{w\text{ finite}}\log\|dt\|_w+
\sum_{w\mid\infty} w_w\log\|dt\|_{\mathrm{W,w}}\right).
```

Here finite norms are normalized using $Nw$ and the local valuation, and $`w_w`$ is one or two according to the real or complex place. The frame is nonzero and comes from the ground field. The product formula shows independence of the frame.

**Proposition S5.** The stable degree is independent of the extension $E$, and for any finite extension the stable normalized height is unchanged. For positive genus the infimum of normalized pole-band disc costs over finite extensions differs from $`h_\psi^{\mathrm{st}}`$ by a bounded additive amount depending only on $g,n$:

```math
h_\psi^{\mathrm{st}}-\log8\ \le h_{\mathrm{band}}\ \le h_\psi^{\mathrm{st}}+C_{g,n}.
```

For geometric embedded-disc heights (including genus zero with at least two omitted marks) the analogous two-sided bounds are

```math
h_\psi^{\mathrm{st}}\le h_{\mathrm{emb}}\le h_\psi^{\mathrm{st}}+2\pi.
```

**Proof.** Stable marked models are unique up to unique generic-fiber-compatible isomorphism over a DVR and remain stable on base change, including ramified extensions: stability is a fiberwise condition, and the section remains smooth. Two extension choices have common refinements in a compositum; their cotangent lattices then agree. Finite logarithmic contributions multiply on restriction by local field degree (using the normalized ideal norms); infinite contributions sum with the corresponding real/complex multiplicities. Dividing by the total degree proves invariance. This is potential stable descent, not an assertion that the line's integral lattice descends unchanged over a field with no stable model.

For the lower bound on all admissible disc costs, extend any chosen coefficient field further to a common stable field and use S3 and the upper radius bound in S4 (or its pole-band consequence). The normalization preserves the cost under that extension, and the Archimedean multiplicities sum to the field degree. For the upper bound choose one common extension supporting stable models and the algebraic archimedean lifts just described, then choose the I3 finite discs and the U2 complex discs; their scales have finite support outside infinity because model norms do. Sum the local inequalities. For actual embedded discs use directly the cusp neighborhoods and the finite tubes, with rational local approximations if a supremum is not attained over a chosen algebraic coefficient field. The lower bound also shows that the infimum is finite. ∎

**Scope and limitation.** This is a genuine two-sided identification of the positive-genus disc height with an intrinsic stable cotangent height, uniformly over moduli up to a bounded error. It uses standard stable-moduli and hyperbolic/skeletal theorems plus the proved local and family constructions, not any announced height inequality. Its constants are qualitative on the pole-band side. The degree bound by reduced conductor plus discriminant, which would be a global arithmetic theorem, is still unproved. See the next checkpoint for the exact target and the remaining effectivity problem.
