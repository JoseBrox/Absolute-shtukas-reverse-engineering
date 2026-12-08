# 25 — Explicit higher-genus metric comparison on the hyperelliptic Weierstrass locus

**Status:** unconditional explicit uniform Archimedean pole-band comparison for hyperelliptic curves with distinguished Weierstrass point and arbitrary distinct omitted marks. It works in every positive genus in this setting, including degenerating branch configurations. It does not cover arbitrary pointed higher-genus curves and does not prove a global conductor inequality. Track F0.5d.

The analytic inputs are classical cusp uniformization and the unit-area embedded cusp neighborhood (Wolpert, *Cusps and the family hyperbolic metric*, §1), and Koebe's one-quarter theorem. We use the definitions and the comparison direction M3/S4 from Chapters 6 and 13.

**Sources.** For the canonical cusp coordinate, see Wolpert, *Cusps and the family hyperbolic metric*, §1, and for Koebe's theorem see Duren, *Univalent Functions*, Ch. 2 ([references](../references.md#hyperelliptic-radius-and-finite-étale-classification), [disc geometry](../references.md#disc-and-comparison-geometry)). The explicit pole functions use classical hyperelliptic geometry and the normalization of M1–M3. HM1–HM3 derive the particular uniform bound on the Weierstrass locus rather than introduce new cusp geometry.

## HM1. Explicit normalized functions

Let $C/\mathbb C$ be a smooth hyperelliptic curve of genus $g\ge1$ with distinguished Weierstrass point $P$. For genus one here choose a double cover ramified at $P$ (for example the quotient by negation with origin $P$). Let $Q_1,\ldots,Q_n$ be any distinct marks other than $P$. Put $m=2g+1$. Choose the degree-two projection sending $P$ to infinity, translate one other branch value to zero, and scale the ordinate to obtain the monic model

$$y^2=\prod_{i=1}^{m}(x-\alpha_i),\qquad \alpha_1=0,$$

with distinct finite branch values. Write $M=\max(\max_i|\alpha_i|,\max_j|x(Q_j)|)$, omitting the second maximum when there are no marks. In particular $M>0$. Use the formal coordinate $t$ at $P$ given by $x=t^{-2}$, choosing the sign so the leading coefficient of $y$ in this coordinate is one. It gives

$$y=t^{-m}U(t),\qquad U(t)=\prod_i(1-\alpha_i t^2)^{1/2},\qquad U(0)=1.$$

The square-root branches in this formula are the analytic ones on the disk $M|t|^2<1$ taking value one at zero. The same formula specifies the formal series.

The pole-order band $[2g,4g]$ is represented by

$$
h_k=\begin{cases}
x^{k/2},& k\ \text{even},\\
x^{(k-m)/2}y,& k\ \text{odd}.
\end{cases}
$$

For odd $k$ in this band, $k\ge m$, so the exponent is a nonnegative integer. The functions have no poles outside $P$ and their leading Laurent coefficient is one. For even $k$, $t^kh_k=1$; for odd $k$, $t^kh_k=U(t)$.

Set $r=1/(4\sqrt{m M})$. For $|t|\le r$,

$$|U(t)|\le (1+1/(16m))^{m/2}\le e^{1/32}<3/2.$$

Choose a positive scale $\nu$ in the interval

$$\frac{1}{16\sqrt{mM}}<\nu<\frac{1}{8\sqrt{mM}}.$$

The normalized functions $\nu^kh_k$ in the variable $X=t/\nu$ have leading coefficient one. Every positive-degree Taylor coefficient of the regular factor is at most $(3/2)(\nu/r)^j\le(3/2)2^{-j}<1$ by Cauchy's estimate; the constant coefficient is one.

At every mark, $|x(Q_j)|\le M$ and $|y(Q_j)|\le(2M)^{m/2}$. The normalized even value is bounded by $(\nu\sqrt M)^k\le1$. The odd value is bounded by $2^{m/2}(\nu\sqrt M)^k\le1$, because $k\ge m$ and $\nu\sqrt M\le1/(8\sqrt m)$. Thus this is a normalized marked disc in the precise pole-band sense, with

$$R_{\rm band}(t)\ge(16\sqrt{mM})^{-1}.$$

For an algebraic marked curve over a number field with rational distinguished Weierstrass point, the double cover coordinate is available over the field by the degree-two linear system $|2P|$. In characteristic zero one may write an odd-degree equation, and make its leading coefficient one by a field-valued change of $x,y$ (if the leading coefficient is $A$, replace $x$ by $Ax$, $y$ by $A^g y$). After a finite extension splitting the branch values and marks, the translation to $\alpha_1=0$ is defined over that field. The formal square root defining $t$ is also defined there: the algebraic parameter $x^g/y$ has order one and $x(x^g/y)^2$ has constant term one, so a formal unit square-root correction gives $x=t^{-2}$. A rational $\nu$ in the displayed interval can be chosen at each embedding. In particular the constructed formal Laurent maps do not require adjoining transcendental coefficients.

## HM2. A radius upper bound using the hyperelliptic involution

We bound the derivative of **any** embedded marked disc in the same frame, without assuming its image is invariant under the involution or that it avoids the branch points.

Put $r_0=e^{-2\pi}$. First forget the marks $Q_j$ and consider the hyperbolic surface $C\setminus\{P\}$. Its canonical cusp coordinate $z$ is defined near $P$; the disk $|z|<r_0$ embeds into its conformal completion by the unit-area cusp theorem. More generally the cyclic cusp covering is a punctured unit disc with coordinate $z$, with the same germ. The hyperelliptic involution fixes $P$ and preserves the complete hyperbolic metric on this *unmarked* punctured surface. By uniqueness up to phase of the canonical cusp coordinate, it acts as $z\mapsto-z$ on the embedded cusp neighborhood: its derivative at its Weierstrass fixed point is $-1$. Thus this neighborhood contains no other fixed points of the involution, hence no other branch points.

Let $f:\mathbb D\to C\setminus\{Q_j\}$ be an analytic embedding centered at $P$. Its punctured restriction lifts to the cyclic cusp covering of $C\setminus\{P\}$: the loop about the center maps to the peripheral loop about $P$ once. The lift $G:\mathbb D\setminus\{0\}\to\mathbb D\setminus\{0\}$ extends with a simple zero at zero (its winding number is one). It is injective, since equality of lifted values implies equality of their projections under $f$. Write $\lambda=|G'(0)|$, with $0<\lambda\le1$ by Schwarz's lemma.

By Koebe, the image of $G$ contains $|z|<\lambda/4$. For every $r'<\min(r_0,\lambda/4)$ the projection of $|z|<r'$ from the cusp covering is therefore contained in the image of $f$. In particular this small *invariant* cusp disk avoids all the $Q_j$, even though the original embedded disc need not be invariant.

On the invariant cusp disk the function $1/x$ is holomorphic, vanishes to order two at $P$, and is invariant under $z\mapsto-z$. It has no pole there, since $x=0$ is a branch fiber outside the cusp disk. In the variable $w=z^2$ it is an injective holomorphic function on $|w|<(r')^2$: the fibers of the degree-two map are precisely orbits of the involution. Its derivative at zero has absolute value $|dt/dz|^2$, since $1/x=t^2$. It omits every value $1/\alpha_i$ for nonzero branch values, and every $1/x(Q_j)$ for nonzero marked values. For the latter, a fiber meeting the invariant disk would be contained in it, since the two points in the fiber differ by the involution. This would contradict avoidance of the mark.

Koebe now implies

$$\frac{|dt/dz|^2(r')^2}{4}\le M^{-1}.$$

Let $r'$ tend to $\min(r_0,\lambda/4)$. As $r_0<1/4$ and $\lambda\le1$, this minimum is at least $r_0\lambda$. The derivative of the original embedded disc in the $t$ frame has absolute value $|dt/dz|\lambda$. Hence

$$R_{\rm emb}(t)\le\frac{2e^{2\pi}}{\sqrt M}.$$

The argument uses the canonical cusp coordinate of the unmarked curve only to produce a definite invariant subdisc inside an arbitrary marked disc. It does not presume the marked hyperbolic metric has the hyperelliptic involution as an isometry.

## HM3. Uniform comparison to the marked cotangent metric

The marked Wolpert norm satisfies $e^{-2\pi}\|dt\|_{\rm W}\le R_{\rm emb}(t)$ by S4. Combining HM1 and HM2 gives

$$
\boxed{
\frac{e^{-4\pi}}{32\sqrt{2g+1}}\|dt\|_{\rm W}
\le R_{\rm band}(t)
\le8\|dt\|_{\rm W}.
}
$$

The upper bound is the previous general M3/S4 comparison; all bounds transform by the same factor under a change of reference cotangent frame. In particular the upper additive metric error may be chosen as

$$C_g^{\rm hyp}=4\pi+\log(32\sqrt{2g+1}).$$

It is independent of the branch configuration, number and configuration of marks, and field degree. No compactness argument or uncomputed atlas is needed in this locus. For example $g=2$ gives the explicit value $4\pi+\log(32\sqrt5)$ at a distinguished Weierstrass point.

With the exact finite-place comparison and extension-independent stable degree of Chapter 13, this replaces the unknown Archimedean comparison constant in S5 for hyperelliptic curves with rational distinguished Weierstrass point (after splitting the marking as needed). It does not address the separate problem of the field degree of an auxiliary extension if the final desired theorem imposes such a bound; controlled stable reduction is handled in Chapter 14.

For a non-Weierstrass distinguished point, even on a hyperelliptic curve, the degree-two map has two points in its infinity fiber and the simple normalized pole-band functions above are no longer available. Nor does the argument apply to a general nonhyperelliptic curve. Those loci still need an explicit comparison. The global reduced-conductor bound for the intrinsic cotangent degree is not established by this analytic theorem.
