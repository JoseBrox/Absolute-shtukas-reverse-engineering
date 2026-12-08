# 18 — Arithmetic logarithmic differentials and a metrized quotient

**Status:** exact elementary lattice results and a sharp-abc equivalence. The new global lower bound remains open. Track F0.5c. This chapter is a test of the arithmetic base differential required by GP2, not a proof of GP.

## Background and scope

H. Pasten, *Arithmetic derivatives through geometry of numbers*, Canadian Math. Bull. 65 (2022), 906–923, DOI 10.4153/S0008439521000990, defines Leibniz maps on integers that need only be additive at the chosen equation. His Theorem 3.3 uses their Wronskian to obtain an abc-type inequality, and Corollary 4.6 relates a power-saving bound for nondegenerate derivatives to abc. The recent Laniewski–Müller preprint (arXiv:2610.26490) also studies exact Wronskian values. We do not claim priority for Wronskian divisibility or exact value ideals. We give self-contained proofs in our normalization, identify the resulting intrinsic one-dimensional metrized quotient, and test congruence-only and growing-rank approaches. Buium's arithmetic jet spaces, using Fermat quotients, are a different theory; neither construction is identified with the unpublished absolute shtukas.

**Further source distinction.** The equivalence of suitable small nondegenerate arithmetic derivatives with abc is due to Pasten, not to this chapter. See [the full arithmetic derivative references](../references.md#arithmetic-logarithmic-derivatives) and Pasten's [original paper](https://arxiv.org/abs/2106.16165). The metric/degree language and elementary geometry of lattices use standard Arakelov and slope theory ([references](../references.md#arakelov-slopes-and-diophantine-geometry)). Our specific object is the metrized quotient and its comparison obstructions, not the underlying Leibniz construction or the arithmetic Wronskian.

## AD1. A universal test differential with one additive relation

Let $a+b=c$ be a positive primitive triple, excluding $(1,1,2)$ for the moment. For $n=a,b,c$, put $`R_n=\mathop{\mathrm{rad}}(n)`$ and $`q_n=n/R_n`$. Let $S$ be the prime support of $abc$, $`R=R_aR_bR_c`$, and $`M=\bigoplus_{p\in S}\mathbb Z e_p`$. Define

```math
\mathrm d\log n=\sum_{p\in S}\frac{v_p(n)}{p}e_p,\qquad
\mathrm dn=n\,\mathrm d\log n
```

on positive integers supported on $S$. The latter lies in $M$, satisfies Leibniz, and each coefficient of $\mathrm dn$ is divisible by $`q_n`$. The quotient

```math
\mathcal A_{a,b}=(M/\mathbb Z(\mathrm da+\mathrm db-\mathrm dc))/\mathrm{torsion}
```

is a universal torsion-free recipient for such integral Leibniz maps additive at this equation: every integer-valued choice $D(p)$ for $p\in S$ extends uniquely by Leibniz on this monoid, and factors through the quotient exactly when $D(a)+D(b)=D(c)$. It need not respect other additive relations. Over $\mathbb Q$ its rank is $|S|-1$.

The additive relation is essential: imposing *all* additive relations makes any such map zero, since an additive Leibniz map on $\mathbb Z$ vanishes on 1. This construction therefore avoids the rank-zero ordinary differential module by relaxing additivity, not by identifying it with usual Kähler differentials.

For an integral functional $D$ of the quotient define $`x_n=D(n)/n`$. Then

```math
a x_a+b x_b=c x_c,\qquad
W=aD(b)-bD(a)=ab(x_b-x_a).
```

Additivity gives $W=aD(c)-cD(a)=cD(b)-bD(c)$. The three expressions and pairwise coprimality show that $`q_aq_bq_c=abc/R`$ divides $W$. Therefore the normalized transverse differential

```math
\ell(D)=\frac{W}{abc}=\frac{x_b-x_a}{c}
```

belongs to $R^{-1}\mathbb Z$. Its denominator is reduced support, not full contact depth.

## AD2. Compress to a metrized one-dimensional quotient

For each $`n>1`$ let

```math
d_n=\gcd_{p\mid n}\bigl(v_p(n)R_n/p\bigr),\qquad \alpha_n=d_n/R_n.
```

The attainable logarithmic values $`x_n`$ are exactly $`\alpha_n\mathbb Z`$ by Bezout. For $n=1$ the value is zero. Since the prime supports of the three integers are disjoint, arbitrary independent choices from the three value lattices are attainable. Thus define the compressed lattice

```math
L=\{(x_a,x_b,x_c)\in \alpha_a\mathbb Z\oplus\alpha_b\mathbb Z\oplus\alpha_c\mathbb Z:
 a x_a+b x_b-c x_c=0\},
```

where a coordinate for 1 is omitted. Give its real span the Euclidean metric on the logarithmic values, not the norm on prime coefficients of Pasten's theorem. The quotient

```math
T=L/(L\cap\ker\ell)
```

has rank one and its real metric is the orthogonal quotient metric. Indeed if all three integers exceed one, the real kernel of the relation is a plane and the kernel of $\ell$ inside it is the diagonal line. If exactly one of $a,b$ is 1, the relation defines a line and $\ell$ is nonzero on it. If both equal 1 the construction is zero and that single triple is harmless.

**Proposition AD2a (exact Archimedean norm).** On the real span of $L$, the operator norm of $\ell$ is

```math
\|\ell\|=\begin{cases}
\sqrt{3}/\sqrt{a^2+b^2+c^2},&a,b>1,\\
1/\sqrt{b^2+c^2},&a=1,\ b>1,
\end{cases}
```

with the symmetric formula if $b=1$. In particular $`1/(\sqrt2 c)\le\|\ell\|\le\sqrt3/c`$.

**Proof.** In dimension three project the row $(-1,1,0)/c$ orthogonally to the kernel of $(a,b,-c)$. The squared norm is $c^{-2}(2-(b-a)^2/(a^2+b^2+c^2))=3/(a^2+b^2+c^2)$. In dimension two the kernel of $(b,-c)$ is spanned by $(c,b)$ and the row $(1,0)/c$ has the asserted norm. ∎

**Proposition AD2b (exact integral image).** Put $`A_n=q_nd_n`$ for $`n>1`$, and $`A_1=0`$. Let

```math
G=\gcd(A_a,A_b,A_c),\qquad
J=\gcd(c A_a A_b,b A_a A_c,a A_b A_c).
```

Then the Wronskian values are exactly $(J/G)\mathbb Z$. Consequently

```math
\ell(L)=\frac{\eta}{R}\mathbb Z,\qquad \eta=\frac{RJ}{abcG}\in\mathbb Z_{\ge1}.
```

**Proof.** Use integer coordinates $`x_n=\alpha_n z_n`$ and omit zero coordinates. In them the relation row is $`(A_a,A_b,-A_c)`$ and the Wronskian row is $`(-bA_a,aA_b,0)`$. The gcd of the relation entries is $G$, and the gcd of their two-row minors is $J$. Make the first row $(G,0,\ldots,0)$ by a unimodular column change. The relation kernel then has first coordinate zero, and the gcd of the remaining entries of the second row is exactly $J/G$. This proves the image formula, including when a coordinate is omitted. AD1 proves integrality of $\eta$. ∎

**Proposition AD2c (subpower saturation factor).** Uniformly for these triples,

```math
1\le\eta\le \prod_{n=a,b,c;\ n>1}d_n\le\prod_{p\mid abc}v_p(abc)=c^{o(1)}.
```

The last assertion is effective: for every $`\epsilon>0`$ the product is at most $`C_\epsilon c^\epsilon`$, with computable $`C_\epsilon`$.

**Proof.** For three nontrivial coordinates substitute $`A_n=q_nd_n`$ into the formula for $J$ to see that $`\eta=\gcd(R_c d_a d_b,R_b d_a d_c,R_a d_b d_c)/G`$. Since the $`R_n`$ are pairwise coprime, for each prime at least one of the displayed factors has no contribution from its $`R_n`$; hence their gcd divides $`d_ad_bd_c`$. For $a=1$, the formula becomes $`\eta=d_bd_c/G`$, and the analogous conclusion holds for $b=1$.

To bound $`d_n`$, set $`e_p=v_p(n)`$ and $`h=\gcd_{p\mid n} e_p`$. After extracting $h$, the remaining gcd divides $`R_n`$, since the remaining exponents have gcd one. For a prime $`p\mid R_n`$, it divides that remaining gcd exactly when $`p\mid e_p/h`$; its power in the gcd is then one. This follows by comparing the $p$-valuation of the coefficient indexed by $p$ with those indexed by the other primes. Therefore $`d_n`$ divides $`\prod_{p\mid n} e_p`$ (also for a single prime).

For effectivity choose $\delta=\epsilon/3$. For primes $p\ge 2^{1/\delta}$ and integers $e\ge1$, $e\le 2^e\le p^{\delta e}$. For the finitely many smaller primes, $e p^{-\delta e}\le 1/(\delta\log p)$, using $x e^{-x}\le1$ for $x\ge0$. Use the maximum of this bound and one. Their finite product is a computable constant. Then $`\prod_{p\mid abc}v_p(abc)\le C_\epsilon(abc)^\delta\le C_\epsilon c^\epsilon`$. ∎

### AD3. The global degree has an exact meaning

Give $T$ its quotient Euclidean metric and its integral lattice at all finite places. Its primitive positive generator maps under $\ell$ to $\eta/R$. The length of that generator in the quotient metric is $`\eta/(R\|\ell\|)`$, since $\ell$ induces an isomorphism of its real span with $\mathbb R$. Thus

```math
\boxed{\widehat{\deg}T=\log R-\log\eta+\log\|\ell\|=\log R-\log c-\log\eta+O(1).}
```

The absolute error in the final equality is at most $\log\sqrt3+\log\sqrt2$ (and in fact a smaller bound suffices).

The finite-place part of this comparison is exactly logarithmic: $\ell$ maps the lattice into $R^{-1}\mathbb Z$, whose norm/degree is specified by the reduced support. The Archimedean operator norm is of order $1/c$. This supplies an actual rank-one arithmetic differential quotient with a nonzero comparison, not a proposed family rational map. It is triple-dependent and thus avoids GP3's fixed-map hypothesis.

**But the direction of the missing estimate matters.** The desired inequality is equivalent to an almost nonnegative **lower** bound on this quotient degree:

```math
\text{for every }\delta>0,\quad\widehat{\deg}T\ge-\delta\log c-O_\delta(1).
```

One implication is immediate from AD2c and abc (adjust $\epsilon$). Conversely use $\eta\ge1$ and the upper bound on $`\|\ell\|`$ to deduce $`(1-\delta)\log c\le\log R+O_\delta(1)`$ for $`0<\delta<1`$. This is precisely sharp abc over $\mathbb Q$. In particular no inference of that lower degree bound follows merely from the positivity of a Euclidean metric or the existence of the lattice.

Equivalently, a primitive class of $T$ admits a real representative of minimal norm $`\eta/(R\|\ell\|)`$; it need not admit an integral representative with that norm, since the quotient is metric, not an integral orthogonal splitting. Bounding the minimum **integral** lift norm by $c^{o(1)}$ would suffice, but is a potentially stronger problem. Tensor powers of $T$ multiply its degree, so tensoring this particular construction cannot improve the exponent.

The function-field differential in GP2 gets its independent degree budget from the canonical line of the base curve. This test replaces the differential algebra but does not yet replace that degree budget. A Frobenius or absolute geometric argument controlling $\widehat{\deg}T$ from below, or controlling a larger object mapping onto it with quantitatively positive quotient slope, would be genuine new input.

## AD4. Congruence-only additivity: exact finite cancellation

One may try to replace exact additivity by congruences, since the Wronskian only needs the depth at primes dividing $c$. The following relaxation quantifies the best possible result of that idea when only the logarithmic values are constrained.

Allow *all* rational values $`x_a\in R_a^{-1}\mathbb Z`$, $`x_b\in R_b^{-1}\mathbb Z`$ (even for an entry equal to 1; imposing zero there gives the same conclusion). Demand

```math
a x_a+b x_b\equiv0\pmod{q_c}
```

in ordinary integers. Write $`x_a=u/R_a`$, $`x_b=v/R_b`$. Since $`b\equiv-a\pmod{q_c}`$ and $a$ is prime to $`q_c`$, the condition is equivalent to

```math
q_c\mid R_a v-R_b u.
```

Indeed after multiplying the original congruence by $`R_aR_b`$, which is a unit modulo $`q_c`$, it is $`a R_bu+bR_av\equiv0`$. The linear row $`(q_a,q_b)`$ is surjective modulo $`q_c`$ because both entries are units. Thus the congruence kernel has exact index $`q_c`$. Since $`\gcd(R_a,R_b)=1`$, the values of $`R_av-R_bu`$ on this kernel are exactly $`q_c\mathbb Z`$. If $a=1$ and $u=0$, the same follows since $`R_a=1`$.

Consequently the nonzero possible logarithmic differences satisfy

```math
\min|x_b-x_a|=\frac{q_c}{R_aR_b}=\frac{c}{R}.
```

This proves an exact global minimum for the relaxed congruence problem. Even after discarding all exponent-content restrictions and the equality at $c$, making the transverse logarithmic difference subpower is equivalent to sharp abc. Prime-by-prime choices modulo the contact modulus glue by CRT with index exactly the full $`q_c`$, not just its reduced support. Simply increasing the number of copies of the congruence does not reduce this loss: for $m$ independent copies the index is $`q_c^m`$ and the index per copy is unchanged.

This is not a no-go result for genuinely interacting prime-dependent jets or variable rank with extra structure. It rules out a particular naive use of independent congruence directions as a source of cancellation.

## AD5. Finite checks and next genuine problem

The companion exact script checks AD2a's squared norm algebraically, AD2b–c via integer gcds and minors, and AD4 via counting residues for small primitive triples. These finite checks are not a proof of any unbounded estimate.

The research target is now to derive an independent positivity statement on the quotient or on a geometrically constructed source mapping to it. In particular:
- Ordinary arithmetic derivatives, even with exact local support and nonvanishing, leave the same global slope obstruction.
- Replacing additivity by CRT congruences removes some constraints but not the full-depth index.
- A candidate absolute Frobenius mechanism must genuinely couple the places or create interacting interpolation directions whose normalized loss decreases with rank. It cannot follow from repeating the independent congruence kernel or from tensoring $T$.

GP for higher genus, sharp abc in the rational benchmark, and the full effective constants all remain open.
