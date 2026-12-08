# 20 — Prime-dependent cyclotomic jets and optimal transverse cancellation

**Status:** exact unconditional Taylor-denominator, nonvanishing and interpolation theorems. They isolate a genuine prime-dependent comparison and its remaining Archimedean cost. They do not prove abc. Track F0.5c. Continues GP4 in Chapter 16 and the logarithmic quotient in Chapter 18.

**Attribution.** The cyclotomic completion and the general problem of integral Taylor gluing are due to Habiro and the subsequent work of Garoufalidis–Scholze–Wheeler–Zagier, notably §5.1–5.2 of their paper. The resultants used in finite overlap tests are classical (Lehmer, Diederichsen, Apostol). See [cyclotomic and q-calculus precedents](../references.md#cyclotomic-and-q-calculus-precedents). The arithmetic logarithmic evaluation is in the tradition of Pasten ([references](../references.md#arithmetic-logarithmic-derivatives)). CJ1–CJ4 compute the prime-dependent truncation and transverse cancellation in the specifically defined interpolation model; they do not supply a priority claim for cyclotomic gluing or arithmetic derivatives.

## CJ1. Contact-depth truncation in actual cyclotomic Taylor jets

For a positive integer $n$ define

```math
P_n(q)=\prod_{p\mid n}\prod_{j=1}^{v_p(n)}\Phi_{p^j}(q),
```

with the empty product one. Thus $`P_n(1)=n`$; this polynomial is the part of $`[n]_q`$ consisting of prime-power cyclotomic factors. Let $`F_n(q)\in\mathbb Z[q]`$ be any multiple of $`P_n`$ with $`F_n(1)=n`$. Equivalently $`F_n=P_n H_n`$ with $`H_n\in\mathbb Z[q]`$ and $`H_n(1)=1`$. All arguments below also work for Laurent polynomial multipliers, by expanding at $q=1$.

Write

```math
x_{n,k}=[T^k]\frac{F_n(1+T)}{n},\qquad
s_p(n,k)=\min\left(v_p(n),\lfloor\log_p(k+1)\rfloor\right).
```

Here $`[T^k]`$ means Taylor coefficient (the ordinary Hasse jet), not an iterated ordinary derivative.

**Theorem CJ1.** For every prime $p$ and $k\ge0$,

```math
v_p(x_{n,k})\ge-s_p(n,k).
```

Moreover, if $`1\le r\le v_p(n)`$ and $k=p^r-1$, then

```math
p^r x_{n,k}\equiv1\pmod p,\qquad v_p(x_{n,k})=-r.
```

The congruence is in $`\mathbb Z_p`$.

**Proof.** Set $`d_j=\varphi(p^j)=(p-1)p^{j-1}`$. In $`\mathbb Z[T]`$,

```math
\Phi_{p^j}(1+T)=pU_j(T)+T^{d_j},\qquad U_j(0)=1.
```

Indeed the polynomial is monic of degree $`d_j`$, has constant coefficient $p$, and reduces modulo $p$ to $`T^{d_j}`$, by the cyclotomic prime-power formula in characteristic $p$. Divide its contribution by $p$. All other prime-power factors normalized by their values at one, and the multiplier $`H_n(1+T)`$, are in $`\mathbb Z_p[[T]]`$ with constant coefficient one.

Expand the product of the $p$-layers as a sum over subsets $`J\subseteq\{1,\ldots,v_p(n)\}`$, choosing $`T^{d_j}/p`$ exactly when $j\in J$ and $`U_j(T)`$ otherwise. A term with $|J|=r$ starts at degree at least

```math
\sum_{j=1}^{r}d_j=p^r-1.
```

Its coefficient denominator is at most $p^r$. Thus at order $k$ only $`r\le s_p(n,k)`$ can contribute. At degree $p^r-1$ with $`r\le v_p(n)`$, the only subset of size $r$ that can contribute is $`\{1,\ldots,r\}`$, and its coefficient is precisely $p^{-r}$ by the constant-term normalizations. Smaller subsets contribute elements of $`p^{-(r-1)}\mathbb Z_p`$. Multiplying by $p^r$ proves the congruence. ∎

This gives genuine finite-depth truncation of the contact order, independent of the depth of $`v_p(n)`$ once it exceeds the truncation threshold. In particular a jet of order less than $p-1$ cannot see a denominator at $p$ through this construction. The first detectable layer has a single factor $1/p$, and its numerator is a unit.

## CJ2. Every one-variable integral cyclotomic triple has a large first logarithmic derivative

Let $a+b=c$ be a positive primitive triple, including $(1,1,2)$. Suppose integral polynomial lifts $`F_a,F_b,F_c`$ of the preceding type satisfy the actual polynomial identity

```math
F_a+F_b=F_c.
```

Such lifts exist: take $`F_a=[a]_q`$, $`F_b=q^a[b]_q`$, $`F_c=[c]_q`$. Define $`x_{n,k}`$ as in CJ1 and the transverse jet

```math
\ell_k=\frac{x_{b,k}-x_{a,k}}{c},\qquad
R_k=\prod_{p\mid abc}p^{\min(v_p(abc),\lfloor\log_p(k+1)\rfloor)}.
```

**Theorem CJ2.** For every $k$, $`\ell_k\in R_k^{-1}\mathbb Z`$. If $k=p^r-1$ for any prime power $p^r\mid abc$, then $`v_p(\ell_k)=-r`$ and in particular $`\ell_k\ne0`$. At order one,

```math
x_{b,1}-x_{a,1}\in\frac c2(2\mathbb Z+1).
```

Consequently every such lift has

```math
\left|\left.\frac{x'(q)}{x(q)(1-x(q))}\right|_{q=1}\right|\ge c/2,\qquad x=F_a/F_c.
```

The direct $q$-integer lift attains equality.

**Proof.** Comparing coefficients in the additive relation gives

```math
a x_{a,k}+b x_{b,k}=c x_{c,k}.
```

Thus the transverse expression also equals

```math
\ell_k=\frac{x_{b,k}-x_{c,k}}{a}=\frac{x_{c,k}-x_{a,k}}{b}.
```

At every prime choose an expression whose denominator $a$, $b$ or $c$ is a unit there. CJ1 then gives the claimed denominator bound. At a critical index $p^r-1$, exactly one of the three integers is divisible by $p$; choose a difference involving that integer, with the other one prime to $p$. The first normalized jet coefficient has valuation $-r$ and the other is integral, so no cancellation of the leading denominator is possible. This proves nonvanishing.

Every primitive triple has exactly one even entry. At $k=1$ the only possible denominator in $`\ell_1`$ is 2, and the critical index for this prime gives valuation $-1$. Hence $`\ell_1`$ is an odd half-integer. The quotient rule and $`F_a+F_b=F_c`$ show that the displayed logarithmic derivative equals $`x_{a,1}-x_{b,1}=-c\ell_1`$. GP4b computes its value $-c/2$ for the direct lift. ∎

This strengthens the earlier single-example obstruction: changing the integral multipliers, not just choosing the elementary $q$-integer deformation, cannot reduce the Archimedean logarithmic first derivative. To evade it one must abandon the one-variable integral divisibility hypothesis, or use different interacting jet orders and a different comparison.

## CJ3. Exact prime-separated interpolation

We now replace the single variable by one formal variable $`T_p`$ for each prime in $`S=\{p:p\mid abc\}`$. Define

```math
P_n(\mathbf T)=\prod_{p\mid n}\prod_{j=1}^{v_p(n)}\Phi_{p^j}(1+T_p).
```

We seek integral polynomial lifts $`F_n=P_n H_n`$ with $`F_n(0)=n`$ and $`F_a+F_b=F_c`$. They need not arise from one universal multiplicative lift of all integers; this is a construction for the chosen equation.

**Existence.** Choose an integer $U$ with $bU\equiv1\pmod c$, and let $V=(1-bU)/c$, $W=(1+aU)/c$. They are integers because $a\equiv-b\pmod c$, and $aV+bW=1$. Then

```math
F_a=P_a(UP_b+VP_c),\quad
F_b=P_b(-UP_a+WP_c),\quad
F_c=P_c(VP_a+WP_b).
```

These have all the required values and divisibilities, and the sum identity is exact.

At prime $p$, evaluate on the axis with all $`T_q=0`$ for $q\ne p$ and take the coefficient of order $p-1$ in the remaining variable. Denote the resulting normalized values by $`x_n^{(p)}`$. Define

```math
\ell^{(p)}=\frac{x_b^{(p)}-x_a^{(p)}}{c}.
```

**Theorem CJ3.** For every such triple of lifts,

```math
\ell^{(p)}=k_p/p,\quad k_p\in\mathbb Z,\quad
k_p\equiv
\begin{cases}
-c^{-1}\pmod p & p\mid a,\\
c^{-1}\pmod p & p\mid b,\\
-a^{-1}\pmod p & p\mid c.
\end{cases}
```

Moreover one can simultaneously prescribe the integer $`k_p`$ to be any representative of the indicated nonzero class modulo $p$, independently for each $p$.

**Proof.** On the $p$-axis the factors for other primes are their constant values at one. Thus after normalizing by $n$, the Taylor coefficients are integral at every prime other than $p$. At $p$, CJ1 applies to the remaining prime-power product. If $p\mid n$, then $`p x_n^{(p)}\equiv1\pmod p`$; otherwise $`x_n^{(p)}`$ is an integer. The coefficient relation and the three expressions for $\ell^{(p)}$ in CJ2 show that it has no denominator away from $p$, has denominator exactly $p$, and gives the three specified residues.

Starting from any of the constructed lifts, make the changes

```math
F_a\longmapsto F_a+mP_aP_b T_p^{p-1},\qquad
F_b\longmapsto F_b-mP_aP_b T_p^{p-1},
```

leaving $`F_c`$ unchanged. They preserve all lift hypotheses. At the selected jet order they change $`x_a^{(p)}`$ by $mb$ and $`x_b^{(p)}`$ by $-ma$, hence change $\ell^{(p)}$ by $-m$. The other prime-axis jets do not change, since $`T_p=0`$ there. Thus independently choose $m$ to reach any specified representative. ∎

For each odd prime choose $`k_p`$ in the symmetric range $`|k_p|\le p/2`$; at 2 choose $`k_2=1`$. This gives a fully explicit prime-dependent family with a nonzero transverse comparison at each prime, exact reduced denominator there, and no need for a fixed rational family map. However each individual unnormalized logarithmic difference is at least $c/p$.

### CJ4. The smallest possible combined comparison is achieved

Put $`R=\prod_{p\in S}p`$. The additive subgroup of $\mathbb Q$ generated by the selected $\ell^{(p)}$ is exactly $R^{-1}\mathbb Z$.

Indeed multiplication by $R$ gives the integers $`k_p R/p`$. Their gcd has no prime divisor in $S$, because the term with index $p$ is a unit modulo $p$. It has no prime divisor outside $S$, because $`k_2 R/2=R/2`$. Therefore the gcd is one.

In particular integers $`w_p`$ can be computed by Bezout so that

```math
\sum_{p\in S} w_p\ell^{(p)}=\frac1R,\qquad
\sum_{p\in S}w_p(x_b^{(p)}-x_a^{(p)})=\frac cR.
```

For an explicit alternative to a many-entry Bezout computation, take $`w_p`$ in a symmetric set of representatives modulo $p$ solving $`w_p k_p R/p\equiv1\bmod p`$. The sum $`B=\sum_p w_p k_p R/p`$ then satisfies $B\equiv1\bmod R$. Replace $`w_2`$ by $`w_2-2(B-1)/R`$; because $`k_2=1`$, the new sum is exactly one. This construction needs only integer arithmetic with the given prime support. It is effective without any analytic conjecture.

Among all nonzero integral linear combinations of the selected prime jets, the minimum absolute transverse comparison is exactly $1/R$, and the corresponding unnormalized logarithmic difference is exactly $c/R$. The linear combination is a linear functional on the higher Taylor jets, **not** an ordinary derivation on the polynomial ring.

## What this achieves, and what it does not

CJ1 identifies an exact truncation mechanism in cyclotomic Taylor jets. CJ3 constructs distinct arithmetic directions that see a single prime at its first nontrivial order. CJ4 gives genuine global cancellation to the full reduced denominator, with explicit coefficients and without an arbitrary prescribed map. In particular the saturation error of Chapter 18 can be avoided in this relaxed higher-jet model.

But the same calculation supplies the limiting Archimedean obstruction: the smallest nonzero logarithmic difference after such cancellation is $c/R$. Bounding it by $`C_\epsilon c^\epsilon`$ is exactly the original sharp abc problem. Nothing in polynomial lift existence, independent prime axes, or the CRT cancellation proves that subpower bound. Nor does tensoring these independent comparisons lower their normalized degree.

The remaining research target is to construct a geometric global norm in which a nondegenerate combined higher-jet comparison is *independently* small, while retaining the reduced denominator. The coupling must constrain the actual Archimedean size, rather than only choose coefficients to achieve the smallest rational number in a known lattice. The family of prime-separated polynomial lifts is an explicit test object for any proposed global Frobenius or absolute positivity principle, not the completed theory.

No novelty claim for elementary cyclotomic congruences or Bezout identities is made.
