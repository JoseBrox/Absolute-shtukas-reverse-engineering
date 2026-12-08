# 30 — Nonnegative minimum quotient slopes of Kummer codifferents

**Status:** independent, unconditional lower bounds for *all quotient slopes* of a specified Kummer source object, including wild ramification; a trace-compatible refinement map. The link to the arithmetic differential quotient T and to GP is open. Track F0.5c/F0.6. No announced inequality is used. This is a separate development of the saturation/character idea in the F0.5c-A topic branch; the branch's proposed cotangent contraction and remaining Archimedean estimate are not assumed as theorems here.

**Sources and scope.** Trace duality and the codifferent are classical algebraic number theory (Serre, *Local Fields*, Ch. III §6; [background](../references.md#background)). The Kummer character decomposition is ordinary finite abelian Galois theory; the metrized quotient and slope language is established Arakelov geometry, including the work of Bost and Chen ([references](../references.md#arakelov-slopes-and-diophantine-geometry)). KS1–KS4 concern the particular Kummer source and orbit metric defined below; they do not prove a general semistability statement about arbitrary arithmetic bundles.

## KS1. Metrized source and exact saturated character degrees

Let $F$ be any number field containing the $m$-th roots of unity, $m\ge2$, and $u_1,\ldots,u_t\in F^\times$. Form the finite étale Kummer algebra

$$A=F[x_1,\ldots,x_t]/(x_1^m-u_1,\ldots,x_t^m-u_t),\qquad N=m^t.$$

There is no independence hypothesis on the classes of the $u_i$. Its geometric points form a torsor under $G=\mu_m^t$, acting by multiplication of the $x_i$ by roots of unity. Every field factor is isomorphic over $F$ to $E=F(u_1^{1/m},\ldots,u_t^{1/m})$, since the roots can only differ by elements of $\mu_m\subset F$. The field $E/F$ is Galois. Let $\mathcal O_A$ denote the product of the rings of integers of the field factors. It is a full projective $\mathcal O_F$-lattice in $A$.

Use at each infinite embedding the independently prescribed mean-square orbit metric
$$\|z\|_\sigma^2=N^{-1}\sum_{a\in\operatorname{Spec}(A\otimes_{F,\sigma}\mathbb C)}|z(a)|^2.$$
Use actual $\mathcal O_F$-lattices at finite places and normalized arithmetic degree as in Chapter 0. For complex places count both embeddings, equivalently use the usual multiplicity two. Define the codifferent lattice
$$M=\mathcal O_A^\vee=
\{z\in A:\operatorname{Tr}_{A/F}(z\,\mathcal O_A)\subset\mathcal O_F\},$$
equipped with the same mean-square norm, not an adjustable scalar multiple of it. Componentwise this is the inverse relative different. The superscript here refers to duality via the **unnormalized algebra trace** at finite places; we are specifying its Archimedean metric separately.

For a character label $\alpha=(i_1,\ldots,i_t)$ with $0\le i_j<m$, put $z_\alpha=\prod_j x_j^{i_j}$ and $A_\alpha=Fz_\alpha$. These lines span $A$ by the monomial basis and are pairwise orthogonal at infinity: average a nontrivial character of the finite torsor. Their norm in the displayed frame is
$$\|z_\alpha\|_\sigma=\prod_j|\sigma(u_j)|^{i_j/m}.$$

At a finite prime $v$ of $F$, write $e_v$ for the ramification index in a field factor, $\delta_v$ for the exponent of the relative different in the extension's integer valuation, and
$$s_{\alpha,v}=\frac1m\sum_j i_j\operatorname{ord}_v(u_j).$$
These quantities are unambiguous: all primes above $v$ in a factor have the same ramification index and different exponent by Galois symmetry, and all field factors are isomorphic. In particular $e_v s_{\alpha,v}$ is an integer, since it is the valuation of the corresponding monomial in a factor.

The intersections of the character line with the integral closure and with its codifferent are full rank-one lattices. In the frame $z_\alpha$ their local fractional ideal exponents are respectively
$$-\lfloor s_{\alpha,v}\rfloor,\qquad
-\lfloor s_{\alpha,v}+\delta_v/e_v\rfloor.$$
Indeed integrality in the factor requires the valuation to be at least zero, whereas membership in its codifferent requires it to be at least $-\delta_v$. The valuation of $b z_\alpha$ in a factor is $e_v(\operatorname{ord}_v b+s_{\alpha,v})$.

Taking the normalized degree in these fixed infinite norms, the product formula for the $u_j$ gives the exact identities
$$
\begin{aligned}
\widehat{\deg}(\mathcal O_A\cap A_\alpha)
 &=\frac1{[F:\mathbb Q]}\sum_v(\lfloor s_{\alpha,v}\rfloor-s_{\alpha,v})\log Nv,\\
\widehat{\deg}(M\cap A_\alpha)
 &=\frac1{[F:\mathbb Q]}\sum_v(\lfloor s_{\alpha,v}+\delta_v/e_v\rfloor-s_{\alpha,v})\log Nv.
\end{aligned}
$$

For the first line the only possible negative summands are supported on the primes where some $u_j$ has nonzero valuation, and each summand is greater than $-\log Nv$. For the second line every summand is **nonnegative**. To see this, use the standard local different bound $\delta_v\ge e_v-1$. If $s=k+f$ with $0<f<1$, then $f\ge1/e_v$, so $f+\delta_v/e_v\ge1$ and the floor is at least $k+1>s$. If $f=0$, the floor is at least $s$. This argument covers wild as well as tame ramification. It also covers primes of good reduction and split factors.

## KS2. A lower bound on every quotient slope, not just the mean

For a metrized projective lattice $P$ define its minimum quotient slope to be the infimum of $\widehat{\deg}Q/\operatorname{rank}Q$ over its nonzero torsion-free integral quotients equipped with the induced Hermitian quotient metrics at infinity and their actual quotient lattices at finite places. This is the normalized degree convention.

**Theorem KS2.**
$$
\boxed{\mu_{\min}(M)\ge0.}
$$
In addition, if $S$ denotes the union of the finite supports of the $u_j$ and $r_F(S)=[F:\mathbb Q]^{-1}\sum_{v\in S}\log Nv$, then
$$
\mu_{\min}(\mathcal O_A)\ge-r_F(S).
$$

**Proof.** Write $P$ for either lattice and let $P\to Q$ be a nonzero quotient of rank $k$. The images of all character lines span $Q_F$, so choose $k$ of them whose images are linearly independent. Their saturated intersections with $P$ form an orthogonal direct sum $L$ (a projective lattice of rank $k$), mapping integrally and with nonzero determinant to $Q$.

The operator at infinity is a contraction because the norm on $Q$ is the quotient norm and $L$ inherits the original metric from the orthogonal sum of character lines. Its determinant norm is at most one. At finite places the map sends the actual source lattices into the quotient lattices, so each local determinant norm is at most one there as well. The determinant-line product formula gives $\widehat{\deg}L-\widehat{\deg}Q\le0$. By KS1 and orthogonality, $\widehat{\deg}L$ is the sum of the $k$ chosen degrees, each nonnegative for $M$ and at least $-r_F(S)$ for $\mathcal O_A$. This proves both inequalities. ∎

In particular the proof does not divide a single determinant degree by a growing rank or assume semistability of an arbitrary Arakelov module. It provides the claimed bound for each quotient separately, and for arbitrary finite Kummer rank. The source norm is fixed before a quotient is chosen.

## KS3. Integral trace and refinement

Suppose $A\hookrightarrow A'$ is an inclusion of finite étale $F$-algebras, with $A'$ finite étale over $A$ of constant relative rank $h$. This includes extending a Kummer root system by further roots (with constant degrees over the factors). Let $\mathcal O_{A'}$ be its integral closure lattice, and let $M',M$ be the two trace codifferents with the same normalized mean-square orbit metrics.

**Proposition.** The relative trace induces a surjective integral map
$$\operatorname{Tr}_{A'/A}:M'\twoheadrightarrow M,$$
and its infinite operator norm is at most $h$. The maps compose in towers.

**Proof.** The inclusion $\mathcal O_A\subset\mathcal O_{A'}$ is saturated over $\mathcal O_F$: an element of $\mathcal O_{A'}$ that belongs to $A$ after multiplication by a nonzero scalar of $F$ already belongs to $A$, and is integral over $\mathcal O_F$. The quotient is therefore projective over the Dedekind base. Dualizing the inclusion over $\mathcal O_F$ is surjective, and under the nondegenerate trace pairing the dual map is exactly relative trace, by transitivity of trace. At infinity, trace on each fiber of the geometric point map is the sum of $h$ values. Cauchy–Schwarz bounds the square of this sum by $h$ times the sum of their squares; averaging over the target's $N$ geometric points yields the bound $h^2\|z\|^2$. Tower compatibility is ordinary transitivity. ∎

The average trace divided by $h$ has infinite norm at most one but can introduce finite denominators. We do not claim integral norm-one refinement, nor identify the larger codifferent with the scalar extension of the smaller one.

## KS4. What would transfer this independent slope bound to abc?

Let $T$ be the actual rank-one arithmetic differential quotient of Chapter 18, or $\mathcal T_K$ of Chapter 24. After an extension to a field $F$ containing the needed roots of unity, use its scalar extension as a metrized line (normalized degree is unchanged by ordinary pullback). A nonzero $F$-linear map
$$\varphi:M_F\longrightarrow T_F$$
which is integral at every finite place and whose infinite operator norm is at most $\exp(\epsilon h+C_\epsilon)$ would imply the desired lower slope estimate on $T$.

Indeed choose a character line with nonzero image. Its restriction is a nonzero map of lines, with finite operator norms at most one and infinite norms bounded by the same upper estimate. KS1 and the degree identity yield
$$\widehat{\deg}T\ge-\epsilon h-C_\epsilon.$$
The same deduction holds if the normalized *sum* of finite and infinite log-norm upper bounds is at most $\epsilon h+C_\epsilon$. Thus no uniformity across embeddings or all quotient ranks is needed beyond the stated sum bound.

This identifies a specific independently nonnegative source with actual algebraic integral structures and trace maps. It is not the previous empty assertion that some metrized target might have nonnegative degree. It removes the lower-slope difficulty **for this source**, rather than for the arithmetic differential quotient itself.

The missing construction is the weight-changing comparison $\varphi$ with the required small norm. Neither a trace, a character projection, ordinary Kummer multiplication, nor the cotangent contraction of the F0.5c-A topic branch gives this bound: the branch's contraction retains the transverse arithmetic Wronskian in its Archimedean scalar. Conversely, if $\widehat{\deg}T$ is negative, KS1 implies any integral nonzero $\varphi$ has normalized infinite log-norm sum at least $-\widehat{\deg}T$ on some character line. Choosing maps by unrestricted lattice optimization would therefore repackage the target rather than prove it. A genuinely geometric comparison with independent norm control is essential.

The conclusions here apply to the specified finite étale Kummer algebra over number fields. They do not prove global positivity, the uniform stable-moduli inequality, or a full absolute-shtuka category. No novelty claim for ordinary trace duality or elementary Arakelov determinant inequalities is made.
