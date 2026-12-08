# 01 — Cyclotomic models and integral descent

**Status:** elementary constructions and proofs. They are test models, not a definition of the full sought-for theory. See [references](../references.md#background).

**Attribution and scope.** The shtuka modification idea originates with Drinfeld; Kottwitz, Fargues–Fontaine and Scholze give important arithmetic and mixed-characteristic precedents. The coefficient direction is the classical Habiro completion, Scholze's canonical q-deformations and Habiro cohomology programme, the Frobenius-twisted ring of Garoufalidis–Scholze–Wheeler–Zagier and Wagner's relative constructions ([shtukas and Frobenius](../references.md#shtukas-and-arithmetic-frobenius), [Habiro references](../references.md#background)). The following C1 is a particular elementary test category; it is not asserted equivalent to any of those theories. Borger's commuting Frobenius lifts are relevant precedent for the base power maps, not a descent result used in the proof.

## C1. A modification category

Let $`R=\mathbb Z[q,q^{-1}]`$, $`[n]_q=(q^n-1)/(q-1)`$ for $n\ge1$, and $`\psi_n(q)=q^n`$. Define a cyclotomic modification object to be a finite projective $R$-module $M$ with isomorphisms

```math
\Phi_n:(\psi_n^*M)[1/[n]_q]\longrightarrow M[1/[n]_q]
```

for all $n\ge1$, such that $`\Phi_1`$ is the identity and $`\Phi_{mn}=\Phi_m\circ\psi_m^*(\Phi_n)`$ after localizing at $`[mn]_q`$. Morphisms are $R$-linear maps commuting with these isomorphisms on the indicated localizations.

**Proposition C1.** The cocycle localizations are compatible; tensor products, direct sums and duals give a nonempty rigid tensor category. For every integer $j$, the free rank-one module $T(j)$ with $`\Phi_n=[n]_q^j`$ is an object, and $T(i)\otimes T(j)\simeq T(i+j)$. The endomorphism $`\psi_p`$ lifts Frobenius modulo $p$.

**Proof.** The equality $`[mn]_q=[m]_q\psi_m([n]_q)`$ ensures both factors are invertible in the required localization. Tensor products and duals of isomorphisms preserve the cocycle, and the rank-one formula satisfies it. Reduction modulo $p$ sends $f(q^p)$ to $f(q)^p$. The same identities give substitution maps on the Habiro completion: each factor $1-q^i$ divides $1-q^{ni}$, so substitution preserves each defining ideal. Tensor operations and base extension to this completion are therefore available. This last assertion is not a classification or descent theorem for all Habiro objects. ∎

The usual Habiro ring is the inverse limit of $`\mathbb Z[q]/(\prod_{i=1}^{N}(1-q^i))`$; $q$ is a unit in the completion since $q$ is already invertible modulo each such product. No Archimedean metric is specified by C1.

## C2. Divided jets and vanishing at an orbit

The q-integers, Gaussian coefficients and q-difference operator are classical (Gauss/Jackson; Kac–Cheung, *Quantum Calculus*; Scholze, *Canonical q-deformations*, §1). C2 uses the q-Newton/q-Taylor expansion in divided form so that specialization to a root of unity is meaningful. See [q-calculus references](../references.md#cyclotomic-and-q-calculus-precedents). The application to Stepanov-type constraints is motivated by [Stepanov's method](../references.md#cohomological-and-spectral-programmes), not a new proof of his point-counting theorem.

For a polynomial in $T$, define the integral divided operator

```math
\partial_q^{(k)}T^n={n\brack k}_qT^{n-k},
```

with value zero for $`k>n`$. The Gaussian binomial is integral, by its polynomial recurrence. The usual $q$-derivative satisfies $`D_qT^n=[n]_qT^{n-1}`$. At a primitive $p$-th root $\zeta$, $`D_\zeta(g(T^p)h)=g(T^p)D_\zeta h`$ because $g((\zeta T)^p)=g(T^p)$; ordinary repeated $q$-derivatives of order $p$ vanish on all polynomials. Divided jets retain information at order $p$.

**Proposition C2 (exact orbit-jet kernel).** Over a characteristic-zero field containing a primitive $m$-th root $\zeta$, let $a$ be a point and $k\ge0$. The simultaneous conditions $`\partial_\zeta^{(i)}f(a)=0`$ for $`0\le i<k`$ hold precisely when

```math
\prod_{j=0}^{k-1}(T-\zeta^j a)\mid f(T).
```

For $k=lm+r$, $`0\le r<m`$, the product is

```math
(T^m-a^m)^l\prod_{j=0}^{r-1}(T-\zeta^j a).
```

**Proof.** Put $`B_j(T)=\prod_{i=0}^{j-1}(T-q^i a)`$ and $`B_0=1`$. The monic Newton basis satisfies $`TB_j=B_{j+1}+q^j aB_j`$. Induction using the Gaussian recurrence gives

```math
T^n=\sum_{j=0}^n{n\brack j}_q a^{n-j}B_j(T).
```

By linearity, the coefficient of $`B_j`$ for $f$ is $`\partial_q^{(j)}f(a)`$. Specialize to $\zeta$ (the identity is polynomial, so there is no division by a vanishing $q$-factor). Since $`B_j`$ is monic of degree $j$ and $`B_k`$ divides $`B_j`$ for $j\ge k$, divisibility is equivalent to the vanishing of the first $k$ coefficients. Group factors into complete orbits. ∎

This supplies exact Stepanov-type vanishing constraints in characteristic zero. It does not bound the ordinary height or Archimedean norm of an auxiliary function satisfying them.

## C3. Integral gluing of cyclotomic layers (finite descent theorem)

The pairwise resultant formula is classical (Lehmer, Diederichsen, Apostol; see Louboutin). Garoufalidis–Scholze–Wheeler–Zagier already analyze determinant/congruence obstructions for Habiro Taylor gluing in §5.1–5.2, Propositions 5.1–5.4 of their paper. We give the specific thickened-factor CRT index directly; no claim that such gluing obstructions or the resultant calculation are original is made. See [cyclotomic precedents](../references.md#cyclotomic-and-q-calculus-precedents).

Let $p$ be prime, set $`f_0(q)=q-1`$, and $`f_r(q)=\Phi_{p^r}(q)`$ for $r\ge1$. Write $`d_0=1`$ and $`d_r=(p-1)p^{r-1}`$. Work in $`A=\mathbb Z[q]`$.

**Lemma C3a.** For $`0\le r<s`$,

```math
f_s\equiv p\pmod{f_r}.
```

For $r=0$, this is evaluation at $q=1$. For $r\ge1$, use $`f_s=\sum_{j=0}^{p-1}q^{jp^{s-1}}`$ and $`q^{p^{s-1}}\equiv1\bmod f_r`$.

**Theorem C3b (two-layer overlap).** There is an exact sequence of additive groups

```math
0\to A/(f_rf_s)\to A/(f_r)\oplus A/(f_s)\to A/(f_r,p)\to0,
```

where the last map is the difference of the two reductions. If $r\ge1$, the last ring is $`\mathbb F_p[q]/((q-1)^{d_r})`$; if $r=0$ it is $`\mathbb F_p`$.

**Proof.** The monic polynomials $`f_r,f_s`$ are distinct and coprime over $\mathbb Q$. Gauss's lemma implies $`(f_r)\cap(f_s)=(f_rf_s)`$. Their sum ideal is $`(f_r,p)`$ by C3a. The standard two-ideal exact sequence proves the claim. Modulo $p$, the prime-power cyclotomic polynomial is $`(q-1)^{d_r}`$. ∎

Thus independent local values 0 and 1 cannot be lifted to a single integral polynomial on two such layers. The same obstruction applies to Habiro elements, since any finite list of thickened layer values factors through a sufficiently large polynomial quotient in the inverse system.

**Theorem C3c (exact thickened gluing index).** For distinct layers $`0\le r_1<\cdots<r_t`$ and positive integers $`a_1,\ldots,a_t`$, the natural map

```math
A/\Big(\prod_i f_{r_i}^{a_i}\Big)\ \longrightarrow\ \bigoplus_i A/(f_{r_i}^{a_i})
```

is an injection of free abelian groups of equal rank. Its index is exactly

```math
p^{\sum_{i<j}a_i a_j d_{r_i}}.
```

**Proof.** For any monic $F,G$ coprime over $\mathbb Q$, the two-ideal exact sequence has cokernel $A/(F,G)$. This is the cokernel of multiplication by $G$ on the free abelian group $A/(F)$. That map has nonzero determinant $\mathop{\mathrm{Res}}(F,G)$ (over $\mathbb C$, its eigenvalues are $G$ at roots of $F$, counted with multiplicity; the repeated-root case follows by triangularizing on the local factors). The index is therefore $|\mathop{\mathrm{Res}}(F,G)|$.

For $`r<s`$, C3a implies that every root of $`f_r`$ evaluates $`f_s`$ to $p$, so $`\mathop{\mathrm{Res}}(f_r,f_s)=p^{d_r}`$. Powers multiply resultant exponents, and resultants are multiplicative in each factor by the root formula. Induct on the number of layers, gluing the product of the preceding factors with the new factor. The two-factor indices multiply, giving the asserted exponent. ∎

An independent integer-matrix computation in [computations](../computations/README.md) checks 17 finite instances; it is not used in the proof.

**Consequence.** The unrestricted integral descent cost of many thickened layers can grow rapidly. Merely charging a bad prime once is not a bound for this index. A successful logarithmic theory must avoid, compensate for, or geometrically control these overlaps.

## C4. Reduced support is not a Tate cocycle

Define $`C_n(q)=\prod_{p\mid n}\Phi_p(q)`$ for a positive integer $n$. Then $`C_n(1)=\mathop{\mathrm{rad}}(n)`$ and

```math
C_{mn}=\mathop{\mathrm{lcm}}(C_m,C_n)
```

as monic polynomials. In contrast, the multiplicative Tate cocycle fails already for $m=n=p$: $`C_p(q)C_p(q^p)=\Phi_p(q)\Phi_{p^2}(q)`$, whereas $`C_{p^2}=\Phi_p(q)`$.

Thus reduced support behaves by union (an idempotent operation), not by the multiplicative tensor rule of C1. It must enter as logarithmic boundary data or another genuinely different structure.

## A determinant identity and its direction

If a matrix $A(q)$ over $`\mathbb Z[q]`$ has nonzero determinant at $q=1$ and rank defect at least $`r_p`$ at a primitive $p$-th root, then $`\Phi_p^{r_p}`$ divides its determinant. Indeed over the DVR $`\mathbb Q[q]_{(\Phi_p)}`$ at least $`r_p`$ invariant factors have positive valuation. Monicity gives divisibility in $`\mathbb Z[q]`$. Evaluating at 1 gives

```math
\sum_p r_p\log p\le\log|\det A(1)|.
```

This bounds a support contribution **above by a determinant size**, not the height above by the conductor. The direction is essential; a further independent comparison is necessary.
