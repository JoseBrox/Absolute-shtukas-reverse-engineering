# 23 — Full mixed cyclotomic jets: an exact lattice theorem

**Status:** unconditional classification of the entire mixed first-layer Taylor array of integral additive lifts. This is stronger than the separate axis analysis in Chapter 20. The sharp global slope estimate remains open. Track F0.5c.

**Attribution.** The starting arithmetic Leibniz/Wronskian mechanism is Pasten's, and the integral cyclotomic coefficient-gluing problem has the precedents of Habiro and Garoufalidis–Scholze–Wheeler–Zagier (§5.1–5.2, Propositions 5.1–5.4). See [arithmetic derivatives](../references.md#arithmetic-logarithmic-derivatives) and [cyclotomic gluing](../references.md#cyclotomic-and-q-calculus-precedents). MJ1–MJ4 classify the full mixed lattice of the particular prime-separated additive lifts of Chapter 20. The general relationship to the existing Taylor-coordinate congruence matrices, and priority of this particular classification, remain to be audited.

## MJ1. Truncation and the actual additive lifts

Let $a+b=c$ be a positive primitive triple, including $(1,1,2)$. Put $`S=\{p:p\mid abc\}`$, $`R=\prod_{p\in S}p`$. Use precisely the prime-separated integral polynomials $`P_n`$ of CJ3, with $`P_n(0)=n`$, and write

```math
U_n=P_n/n\qquad(n=a,b,c).
```

Consider the finite free integral algebra

```math
A=\mathbb Z[T_p:p\in S]/(T_p^p:p\in S),\qquad I=\ker(A\longrightarrow\mathbb Z),
```

where the augmentation sets all variables equal to zero. A basis of $A$ consists of monomials $T^\alpha$ with $`0\le\alpha_p\le p-1`$. There are $R$ monomials. All normalized $`U_n`$ are elements of $`A_\mathbb Q=A\otimes\mathbb Q`$, with constant term one.

An admissible lift is an actual polynomial identity

```math
F_a+F_b=F_c,\qquad F_n=P_n H_n,\quad H_n\in\mathbb Z[\mathbf T],\ H_n(0)=1.
```

Such lifts exist by the explicit Bezout construction of CJ3. We study the image in $`I_\mathbb Q`$ of the transverse array

```math
E=\frac{F_b/b-F_a/a}{c}\pmod{(T_p^p:p\in S)}.
```

This is a full array including mixed monomials, not only the pure prime axes. The Hilbert norm used below is the ordinary coefficient $\ell^2$ norm, fixed before choosing the lifts. Equivalently it is the Hardy norm on the unit polytorus in the $`T_p`$ variables, with normalized Haar measure; orthogonality of its monomials proves this identity.

## MJ2. Exact variation module

**Theorem.** Fix any admissible lift with transverse array $`E_0`$. The set of all admissible arrays is exactly

```math
E_0+N,\qquad
N=U_aU_b I+U_aU_c I+U_bU_c I\subset I_\mathbb Q.
```

**Proof.** Adding a polynomial syzygy of a pair of the $`P_n`$'s changes the two relevant $`F_n`$'s by $`P_iP_j H`$ with the signs chosen to preserve $`F_a+F_b-F_c=0`$. Require $H(0)=0$. This preserves the divisibilities and values at the origin. For the pair $a,b$, the change in $E$ is $`-U_aU_b H`$. For the pair $a,c$ it is $`-U_aU_c H`$, and for $b,c$ it is $`U_bU_c H`$. Thus all of $N$ can be attained by actual polynomials, lifting the monomials of $I$.

Conversely, the difference between any two lifts has multiplier vector $`h=(h_a,h_b,h_c)\in I^3`$ in the truncated algebra, satisfying $`P_a h_a+P_b h_b-P_c h_c=0`$. The row $`(P_a,P_b,-P_c)`$ is unimodular in $A$: a Bezout combination of the constants $a,b,-c$ is one, and the difference between the same combination of the polynomials and one is nilpotent in the augmentation ideal. Its inverse is a finite geometric series. Write the row as $`(r_1,r_2,r_3)`$ and choose $`v_i`$ with $`\sum r_i v_i=1`$. Then

```math
h_i=\sum_j r_j(v_jh_i-v_i h_j),
```

where each parenthesis belongs to $I$ and the coefficient array is antisymmetric in $i,j$. This expresses the syzygy as a sum of the three pairwise Koszul syzygies with coefficients in $I$. Applying the transverse map gives an element of $N$. The truncated syzygies needed for the forward inclusion were lifted to exact polynomial relations, so there is no formal-versus-polynomial gap. ∎

## MJ3. The global coefficient lattice is diagonal

For a nonzero multi-index $\alpha$, define

```math
D_\alpha=\begin{cases}
\displaystyle\prod_{\substack{p\in S\\\alpha_p=p-1}}p,
&\#\{p:\alpha_p>0\}\ge2,\\
1,&\text{otherwise}.
\end{cases}
```

**Theorem.** The variation lattice is precisely

```math
\boxed{N=\bigoplus_{\alpha\ne0}D_\alpha^{-1}\mathbb Z\,T^\alpha.}
```

In particular mixed coefficients are independently variable, even though the exact additive polynomial relation and all prime-power cyclotomic divisibilities hold.

**Proof.** Work first over $`\mathbb Z_{(p)}`$. For $p\notin S$, all three normalized factors are units in the truncated algebra over this ring (constant term one), so $`N_{(p)}=I_{(p)}`$.

For $p\in S$ exactly one of the three integers is divisible by $p$; by relabeling suppose it is $a$. The two normalized factors $`U_b,U_c`$ are integral units over $`\mathbb Z_{(p)}`$. All $p$-layers of $`U_a`$ after the first have degree $\varphi(p^j)\ge p$ for $j\ge2$ in their monic nonintegral term, and vanish there modulo $`T_p^p`$. Their normalized integral parts have constant term one. The first layer is

```math
\Phi_p(1+T_p)/p=u(T_p)+T_p^{p-1}/p,\qquad u(0)=1,\ u\in\mathbb Z[T_p].
```

Consequently in the localized truncated algebra $`U_a=u_0+p^{-1}T_p^{p-1}u_1`$ with $`u_0`$ integral and $`u_1`$ an integral unit (the other normalized factors are integral units). Thus

```math
N_{(p)}=I_{(p)}+U_a I_{(p)}
=I_{(p)}+p^{-1}T_p^{p-1}I_{(p)}.
```

The latter fractional enlargement consists precisely of the monomials with $`\alpha_p=p-1`$ and at least one other positive exponent. Indeed multiplication by any positive power of $`T_p`$ kills $`T_p^{p-1}`$, whereas multiplication by a positive monomial in another variable produces exactly those basis elements. This is the displayed diagonal lattice localized at $p$.

Both sides are full lattices in the same finite-dimensional rational vector space: the product by $`U_bU_c`$ is invertible over $\mathbb Q$ on $`I_\mathbb Q`$, and there are finite denominator bounds. Equality after localization at every prime implies equality globally. For example, enclose both lattices between two common integral dilates; a nonzero quotient of finite abelian groups has nonzero localization at a prime dividing its order. ∎

### MJ4. The complete affine coset and its norms

The constant coefficient is always zero. The pure critical coefficient at $`T_p^{p-1}`$ belongs to the single congruence class of CJ3:

```math
[T_p^{p-1}]E\in k_p/p+\mathbb Z,\qquad
k_p\equiv
\begin{cases}
-c^{-1}\pmod p & p\mid a,\\
c^{-1}\pmod p & p\mid b,\\
-a^{-1}\pmod p & p\mid c.
\end{cases}
```

All other pure coefficients are integers. Every mixed coefficient can be any element of $`D_\alpha^{-1}\mathbb Z`$, independently of every other coefficient.

To verify the last assertion, at $p\mid a$ the expressions $`E=(F_b/b-F_a/a)/c`$ and the alternate expressions from CJ2 show that its denominator at $p$ is at most $p$, and a fractional coefficient can occur only in monomials containing $`T_p^{p-1}`$. The normalized multipliers are integral, so no fractional denominator can occur in a smaller exponent. The same argument applies when $p\mid b$ or $c$, choosing the unit denominator. Away from $S$ there are no denominators. In particular the mixed coordinates of $`E_0`$ already lie in their prescribed variation lattices. Theorem MJ3 now proves the full independent-coefficient assertion.

Use the fixed coefficient norm on $`I_\mathbb Q\otimes\mathbb R`$. Define $`d_p=\min_{m\in\mathbb Z}|k_p/p+m|>0`$. The exact minimum of $`\|cE\|_2`$ over all admissible lifts is

```math
c\left(\sum_{p\in S}d_p^2\right)^{1/2}\ \ge c/2.
```

Every term is minimized by taking the smallest representative of its fixed pure critical congruence; all other coefficients can be set to zero simultaneously by MJ3. At $p=2$ the minimum representative has modulus $1/2$. This gives the lower bound. Thus the independently specified norm on the full mixed jet space cannot yield the desired small logarithmic derivative, even after allowing arbitrary mixed interactions in the lift.

Now project away the pure axes onto the mixed coefficient space with its orthogonal quotient metric. Since $|S|\ge2$ except for $(1,1,2)$, the top monomial $`\prod_{p\in S}T_p^{p-1}`$ is mixed and has $`D_\alpha=R`$. By MJ3 the minimum *nonzero* norm in the projected image of $cE$ is exactly $c/R$. All coefficients have denominators dividing $R$, and a single top coefficient $c/R$ with the others zero can actually be attained.

This is an exact characterization, not an estimate obtained by optimizing over imaginary auxiliary maps. It exposes the remaining issue even with mixed monomials: in the first-layer truncation, the integral syzygies make all mixed coefficients freely adjustable. The independence is not genuine arithmetic coupling. A proof must introduce additional structures restricting the allowable lifts, or a separately constructed norm or global positivity theorem controlling the resulting quotient. It cannot follow from the full additive polynomial identity, all the displayed cyclotomic divisibilities, and the first-layer tensor coefficient norm alone. The projected nonzero smallness bound is equivalent to abc.

There are other possible regimes: higher layers with exponents beyond $p-1$, bounds on the degree or coefficients of the multipliers before truncation, analytic growth in a specified arithmetic deformation space, and compatibility between deformations of different additive equations. MJ3 does not rule those out. They must be separately constructed and proved to give new estimates rather than the same lattice identity.

## Finite exact verification

The companion script checks the predicted integral lattice by modular rank of its actual pair-product generator matrix. In the predicted diagonal basis, inclusion is checked coefficientwise. A square block from multiplication by $`U_aU_b`$ is triangular with diagonal $`D_\alpha`$, so any prime dividing the index is in $S$. Full row rank modulo every such prime proves equality of the two integer lattices in each tested instance. The base affine coset is checked by explicit additive polynomial lifts and exact rational arithmetic.

The script is not part of the proof of MJ3. No general computational claim about the sharp lower slope bound is made.
