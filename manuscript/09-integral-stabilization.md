# 09 — Integral high-pole stabilization on reduced models

**Status:** proved here by a zero-counting and residue-pairing argument; independent mathematical review pending. This strengthens the finite comparison of Chapter 7 substantially, including on stable nodal models. Tracks F0.5a–b and the finite nonvanishing part of F0.5d. No announced inequality is assumed.

**Sources.** The residue pairing is Serre duality, the generic pole-band calculation is Riemann–Roch, and the zero-counting argument uses classical Weierstrass preparation/Newton polygons over a complete valued field. See Hartshorne and the Tate-algebra references in [standard tools](../references.md#standard-algebraic-and-analytic-tools) and [disc geometry](../references.md#disc-and-comparison-geometry). The integral stabilization threshold for our comparison is the specific deduction established below.

## Setting

Let $R$ be a DVR with fraction field $K$ of characteristic zero (mixed or equal characteristic), uniformizer $\pi$, and residue field $k$. We use the completion of $R$ for local analytic arguments. Let $\mathcal C/R$ be a proper flat curve, whose generic fiber $C$ is smooth, proper and geometrically connected of genus $g\ge1$. Suppose the special fiber is geometrically connected and reduced, and a section $P$ lies in the relative smooth locus.

These hypotheses hold for a stable nodal marked curve over a DVR. We do not assume the special fiber is irreducible or smooth. Let $u$ be an integral local parameter along the section. After completing at the closed point on the section, the local ring is $`\widehat R[[u]]`$, with section given by $u=0$. One may choose $u$ algebraically in a neighborhood of the section, so that the morphism to the affine line with coordinate $u$ is étale near its closed point.

A holomorphic differential $\omega$ on $C$ has expansion

```math
\omega=\left(\sum_{j\ge0}a_j u^j\right)du
```

at $P$. The coefficients are bounded in the valuation of $K$. Indeed, multiplication by a sufficiently large power of $\pi$ extends $\omega$ to a global section of the coherent sheaf $`\Omega^1_{\mathcal C/R}`$: global sections commute with localization at $\pi$, and that sheaf restricts to $`\Omega^1_C`$ on the generic fiber. Near the smooth section the extended differential has integral coefficients. This argument uses no regularity of the singular points elsewhere on the model.

The tube of the closed point of the section is the open unit analytic disc in coordinate $u$. Concretely, for any element of positive valuation in a finite extension of the completed field, evaluation of $`\widehat R[[u]]`$ at that element gives the unique point specializing to the chosen closed point and having the specified coordinate. This follows by the formal smooth chart, or Hensel's lemma for the étale morphism. The coordinate is a local parameter throughout this tube. In particular distinct zeros in its analytic coordinate correspond to distinct geometric points of the generic curve, with the same multiplicities.

## I1. Integral norm from finitely many Taylor coefficients

**Theorem I1.** If $\omega\ne0$, then

```math
\max_{j\ge0}|a_j|=\max_{0\le j\le 2g-2}|a_j|.
```

In particular the entire formal expansion is integral if and only if its first $2g-1$ coefficients are integral.

**Proof.** Because the coefficients are bounded and their valuations lie in a discrete group, their nonzero absolute values attain a maximum. Multiply $\omega$ by an element of $K^\times$ so this maximum is one. Let $`j_0`$ be the first index at which $`|a_{j_0}|=1`$.

Choose $`r<1`$, in the value group of a finite extension of the completed field and sufficiently close to one that $`r^{j_0}>|\pi|`$. This is possible even for $`j_0=0`$. Take $\rho$ of absolute value $r$ in that extension, and substitute $u=\rho X$. In the Taylor series of the differential coefficient, the term of degree $`j_0`$ is strictly larger in the Gauss norm than all other terms: for indices below $`j_0`$, the original coefficient has absolute value at most $|\pi|$, while for higher indices the factor $r^j$ is strictly less than $`r^{j_0}`$. Multiplication by $\rho$ in the pullback of $du$ does not change this dominance.

The series belongs to the one-variable Tate algebra on $|X|\le1$. By Weierstrass preparation it is a unit times a polynomial of degree $`j_0`$; after making that polynomial monic, its lower coefficients have absolute values at most one. Hence all its $`j_0`$ roots, counted with multiplicity, lie in the closed unit disc over the algebraic closure. Equivalently, the original differential has $`j_0`$ zeros counted with multiplicity in $`|u|\le r<1`$. (This conclusion also follows directly from the Newton polygon or the one-variable zero-counting form of Weierstrass preparation.)

The coordinate disc embeds in $C$ as explained above. The total zero divisor of a nonzero holomorphic differential on a smooth proper genus-$g$ curve has degree $2g-2$. Therefore $`j_0\le2g-2`$, which proves the equality of norms before and after rescaling. ∎

This local theorem is about **holomorphic** global differentials, not arbitrary meromorphic logarithmic forms. The uniform bound comes from the global canonical degree. No estimate for a conductor or a discriminant is used.

## I2. Integral high-pole principal parts

Put $`H=H^1(\mathcal C,\mathcal O_{\mathcal C})`$. This is a finite free $R$-module of rank $g$. Here is the relevant torsion argument. Since the special fiber is geometrically connected, proper and reduced, its global regular functions are exactly $k$. Constants lift to global functions on the model. The exact sequence for multiplication by $\pi$ on $`\mathcal O_{\mathcal C}`$ therefore shows that multiplication by $\pi$ on $H$ is injective. Thus $H$ is torsion-free; localization and the generic fiber identify its rank as $g$.

For $n\ge1$, let

```math
J_{1,n,R}=H^0(\mathcal C,\mathcal O(nP)/\mathcal O_{\mathcal C}),\qquad
I_n=\mathop{\mathrm{im}}(J_{1,n,R}\xrightarrow{\partial_n}H).
```

The source is free with basis $u^{-1},\ldots,u^{-n}$ modulo regular functions. Since the quotient sheaf is supported on a finite thickening of the section, its first cohomology is zero. Consequently

```math
H^1(\mathcal C,\mathcal O(nP))\simeq H/I_n.
```

The inclusions $`I_n\subset I_{n+1}`$ are compatible with these identifications. By the generic Riemann–Roch theorem, $`I_n`$ is a full-rank lattice in $H$ for $n\ge2g-1$.

**Theorem I2.** For every $n\ge2g-1$,

```math
I_n=I_{2g-1}.
```

In particular, for all $2g\le a\le b$ the integral high-pole principal-part map of J1 is an isomorphism

```math
H^0(\mathcal C,\mathcal O(bP))/H^0(\mathcal C,\mathcal O((a-1)P))
 \ \xrightarrow{\ \sim\ }\ J_{a,b,R}.
```

**Proof.** Over $K$, Serre duality identifies $`H\otimes_R K`$ with the dual of $`H^0(C,\omega_C)`$. For the boundary map of a principal part, the pairing with a differential is the residue of their product at $P$ (up to the fixed choice of sign of the connecting map, irrelevant to integrality). In coordinate $u$ the pairing of the principal part $u^{-j-1}$ with a differential is therefore its coefficient $`a_j`$.

For a full-rank lattice $`I_n\subset H\otimes K`$, write its dual in the space of differentials as

```math
I_n^\vee=\{\omega\in H^0(C,\omega_C):\langle I_n,\omega\rangle\subset R\}.
```

The residue formula shows that this is exactly the lattice of differentials with $`a_0,\ldots,a_{n-1}\in R`$. By I1, for $n\ge2g-1$ this condition is independent of $n$: it is equivalent to the entire Taylor expansion being integral.

Hence $`I_n^\vee=I_{2g-1}^\vee`$ for all such $n$. Full-rank lattices over a DVR are reflexive under the dual pairing; taking duals again gives $`I_n=I_{2g-1}`$. If one has performed the analytic step over the completion, the same integrality criterion holds over $R$ because $\widehat R\cap K=R$ (or by faithful flatness of completion).

Now the map $H^1(\mathcal C,\mathcal O((a-1)P))\to H^1(\mathcal C,\mathcal O(bP))$ is an isomorphism: both sides are identified with the same quotient $`H/I_{2g-1}`$, and the transition map is the identity on this quotient. J1 identifies the cokernel of the integral high-pole map with the kernel of this transition. The cokernel is zero; injectivity was already proved there. ∎

The proof does not conclude that $`H/I_{2g-1}=0`$. On a reducible fiber it can be a nonzero finite torsion module. What vanishes is the **change** in its length above the cutoff. Thus the feared high-pole cohomological defect at singular reduction is absent under these hypotheses.

### Explicit interpretation in terms of coefficient matrices

For a fixed $R$-basis of $H$, use its Serre-dual $K$-basis of differentials to form the $g\times n$ matrix of the first $n$ Taylor coefficients. Its columns represent the images in $H$ of $u^{-1},\ldots,u^{-n}$, so they are integral. Its maximal-minor ideal describes the index $`[H:I_n]`$ (or the length over $R$). I2 proves this ideal and the entire image lattice stabilize once $n=2g-1$. Later columns lie in the lattice generated by the first $2g-1$. This gives a finite exact computation of the relevant integral comparison for a supplied model and basis, with no need for arbitrarily long truncations.

## I3. Marked normalized discs on stable models

Suppose further that the marks $`Q_1,\ldots,Q_n`$ extend to sections disjoint from $P$ (and pairwise disjoint when considering marked reduction). The marks and the section are in the smooth locus in a stable marked model.

**Corollary I3.** For every $k\ge2g$, there exists a function in $H^0(\mathcal C,\mathcal O(kP))$ with leading Laurent coefficient one in $u$ and pole order exactly $k$. All its Laurent coefficients at $P$ and its values at the marks belong to $R$.

**Proof.** Use I2 for $a=b=k$: the restriction to the leading principal coefficient is surjective. A lift of the class $u^{-k}$ gives the required function; it is regular on the model away from $P$, so the remaining local coefficients and marked evaluations are integral. ∎

Thus the integral coordinate disc of the smooth section on a stable nodal model satisfies the bounded-coefficient and marked-value conditions of Chapter 6, with scale one in its integral parameter. The same applies after splitting a finite étale marking scheme into disjoint sections. This conclusion is **not** the GoodReduction condition of the release when the model is singular: the complement of the section may have nodes, and the smoothness and coefficient-integral-subalgebra identity of M1 need not hold. Only the disc condition is claimed.

Under extensions preserving the smooth section and a proper flat model with geometrically connected reduced special fiber, the same proof applies to the base-changed model. In particular the high-pole map itself remains integral; any change in the metric of the reference cotangent is a different issue. For comparisons between distinct models or after extensions needed for stable reduction one must still track the parameter and different.

## Consequence for the foundational programme

At finite places of a stable marked curve, the local cotangent lattice from the section is a viable canonical source for all high pole orders. One need not introduce an artificial error proportional to the thickness of a node merely to make the principal-part comparison invertible. This significantly narrows the finite comparison problem.

It does **not** give a reduced-conductor bound for the arithmetic degree of that cotangent lattice, nor a uniform comparison with the complex metric over degenerating families. In particular R1 still rules out a purely placewise conductor estimate for the actual four-pointed radius height. The remaining priority is an independently controlled global metric or positivity argument, not more local nonvanishing.
