# 02 — Logarithmic modifications and ramification

**Status:** proved elementary calibration and divisor identities. No global positivity theorem is asserted.

The reduced boundary/differential viewpoint is that of Fontaine–Illusie–Kato logarithmic geometry and the truncated counting functions of Vojta. The calibration and scalar lattice enlargement below are elementary test constructions, not new definitions of logarithmic geometry. See [logarithmic and height background](../references.md#arakelov-slopes-and-diophantine-geometry).

## L1. Marked projective line

For coprime positive $a,b$ with $a+b=c$, put $x=a/c$. At a finite prime define

```math
R_p=\max(1,|x|_p,|1-x|_p),\qquad r_p=\min(1,|x|_p,|1-x|_p).
```

**Proposition L1.**

```math
\log c=\sum_p\log R_p,\quad \log_p(R_p/r_p)=v_p(abc),\quad
\log\mathop{\mathrm{rad}}(abc)=\sum_{R_p>r_p}\log p.
```

**Proof.** The three integers are pairwise coprime. If $p^e$ exactly divides $a$ or $b$, the pair $`(R_p,r_p)`$ is $(1,p^{-e})$; if it exactly divides $c$, the pair is $(p^e,1)$; otherwise both are one. Sum the displayed valuations. ∎

The first height is $h(x)=\log c$ in this positive range. The reduced count records whether the marked line degenerates, not its contact order.

## L2. A one-layer modification

The use of Frobenius defects is related to Buium's Fermat-quotient calculus and the delta-ring formalism of prismatic cohomology (see [arithmetic derivatives](../references.md#arithmetic-logarithmic-derivatives) and [Bhatt–Scholze, §2](../references.md#shtukas-and-arithmetic-frobenius)). The sign, local denominator and hypotheses in L2 specify only this lattice calculation; no canonical delta-structure on an arbitrary ramified ring is inferred.

Let $V$ be a DVR of mixed characteristic with uniformizer $\pi$, fraction field of characteristic zero, and residue field of cardinality $Q$. For $0\ne t\in\pi V$ define

```math
\delta(t)=\frac{t-t^Q}{\pi}.
```

**Proposition L2.** The lattice $\delta(t)V$ equals $\pi^{-1}tV$, so its quotient by $tV$ has length one and cardinality $Q$. For $u\in V^\times$, replacing $t$ by $ut$ changes $\delta(t)$ by a unit factor. Changing uniformizer also changes only a unit. For the direct sum of powers indexed by $`0\le j<N`$, the induced index is $`Q^{s_N}`$.

**Proof.** Since $t\in\pi V$, $1-t^{Q-1}$ is a unit. Therefore $\delta(t)=\pi^{-1}t(1-t^{Q-1})$. Replacing $t$ by $ut$ gives the ratio $u(1-(ut)^{Q-1})/(1-t^{Q-1})$, a unit. The $j$-th power lattice changes by $\pi^{-j}$ and contributes length $j$. Sum to obtain $`s_N`$. ∎

This is coordinate independence **at the lattice level** only. The chosen expression is a Frobenius defect on elements, not a claimed canonical semilinear comparison map on arbitrary geometric jets. A change of local coordinates need not preserve such a map. Nor is $\pi^{-1}$ compatible with unrestricted ramified pullback by itself.

## L3. Logarithmic different in towers

The different tower formula and the tame equality are classical local-field results; see Serre, *Local Fields*, Ch. III §6 ([references](../references.md#background)). L3 packages them with the reduced inverse-image divisor.

Let $L/K$ be an extension of number fields, and let $B$ be a reduced effective divisor supported on finite primes of $K$. Write $`B_L`$ for its reduced inverse image. Let $`\mathfrak D_{L/K}`$ denote the divisor of the different, with coefficient $`\delta_{w/v}`$ at a prime $w$ above $v$. Define

```math
\mathcal C_K(B)=B+\mathfrak D_{K/\mathbb Q}.
```

**Theorem L3 (exact divisor defect).** With $`\pi:\mathop{\mathrm{Spec}}\mathcal O_L\to\mathop{\mathrm{Spec}}\mathcal O_K`$,

```math
\mathcal C_L(B_L)=\pi^*\mathcal C_K(B)+E_{L/K}(B),
```

where the coefficient at $w$ of the effective divisor $`E_{L/K}(B)`$ is

```math
E_w=\begin{cases}\delta_{w/v}-(e_{w/v}-1)&v\in B,\\
\delta_{w/v}&v\notin B.
\end{cases}
```

It vanishes exactly when the extension is tame at all primes over $B$ and unramified outside $B$.

**Proof.** The different is transitive in towers, so $`\mathfrak D_{L/\mathbb Q}=\mathfrak D_{L/K}+\pi^*\mathfrak D_{K/\mathbb Q}`$. The difference $`B_L-\pi^*B`$ has coefficient $`1-e_{w/v}`$ over $B$, and zero elsewhere. For finite extensions of number-field local fields, the different exponent is at least $e-1$, with equality in the tame case; exponent zero is equivalent to being unramified. These facts give the formula and effectivity. ∎

For a further extension $M/L$, with the boundary always pulled back and reduced, the defect is additive:

```math
E_{M/K}(B)=E_{M/L}(B_L)+\pi_{M/L}^*E_{L/K}(B).
```

This follows by subtracting the two successive divisor identities. Thus the defect is functorial at the divisor level.

Taking degrees normalized by field degree gives

```math
r_L(B_L)+d_L=r_K(B)+d_K+\frac{1}{[L:\mathbb Q]}\sum_w E_w\log Nw.
```

Here normalized degrees of pullbacks agree because $`\sum_{w\mid v} e_w f_w=[L:K]`$. In the tame, boundary-supported case we obtain exact conservation of the conductor-plus-discriminant budget. The excess is precisely the wild/outside-boundary different contribution. This explains the arithmetic normalization that a global comparison should respect; it gives no upper bound for geometric heights by itself.
