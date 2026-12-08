# 08 — A sharp benchmark for intrinsic embedded-disc radii

**Status:** unconditional local computation and equivalence to the global abc target. No proof of abc. Track F0.5c.

This chapter uses actual embedded analytic discs, not the genus-zero specialization of the pole-band condition IsDisc (whose interval would consist only of zero). The statement release treats the genus-zero case separately. The benchmark supplies a necessary test for any proposed geometric comparison.

**Sources.** The exact finite radius uses the Tate-algebra unit criterion; the Archimedean comparison uses Koebe's classical one-quarter theorem (see Duren and the [disc geometry references](../references.md#disc-and-comparison-geometry)). The resulting height-versus-truncated-support test is a geometric reformulation of the Masser–Oesterlé abc benchmark, not an independent proof of it; see [Vojta and the height background](../references.md#arakelov-slopes-and-diophantine-geometry).

## R1. Four marked points and an optimal radius

Fix $`\lambda\in\mathbb Q\setminus\{0,1\}`$. On $\mathbb P^1$ distinguish $P=0$ and omit the three marks $1,\lambda,\infty$. At each place $v$, consider analytic embeddings of the open unit disc, centered at $0$, into $\mathbb P^1$ minus those three marks. Use the affine coordinate $t$ on the complement of infinity and let $`R_v`$ be the supremum of the absolute derivative at zero, measured in that coordinate. At finite places one can take embeddings over finite valued extensions, or over the completed algebraic closure, with the absolute value extending the standard one of $`\mathbb Q_v`$.

**Theorem R1.** Put $`\delta_v=\min(1,|\lambda|_v)`$. At every finite place,

```math
R_v=\delta_v,
```

and at infinity,

```math
\delta_\infty\le R_\infty\le4\delta_\infty.
```

Consequently the radius height $`H_{\mathrm{rad}}(\lambda)=-\sum_v\log R_v`$ is well defined and satisfies

```math
h(\lambda)-\log4\le H_{\mathrm{rad}}(\lambda)\le h(\lambda).
```

**Proof.** A linear map $X\mapsto \nu X$ with $`|\nu|_v=\delta_v`$ has image avoiding all three marks and is an embedding, giving the lower bound everywhere.

At a finite place, let $f$ be any admissible map in the affine coordinate. For every closed subdisc of radius $`r<1`$ in the value group, both $f-1$ and $f-\lambda$ are zero-free analytic functions there. Over an algebraically closed complete coefficient field they are units of its one-variable Tate algebra: the affinoid Nullstellensatz (or Weierstrass preparation) says any nonunit has a zero in the closed disc. The unit criterion for this algebra is strict dominance of the constant term over the other coefficients in the Gauss norm. Applied to the linear coefficient this yields

```math
|f'(0)|_v r\le\min(1,|\lambda|_v).
```

Letting $r$ increase to one proves the upper bound. The same reasoning applies to maps over finite extensions after scalar extension.

At infinity, the image of the univalent function $f$ contains the disc centered at zero of radius $|f'(0)|/4$, by Koebe's one-quarter theorem. It avoids both $1$ and $\lambda$, so $`|f'(0)|/4\le\delta_\infty`$. Finally

```math
-\sum_v\log\delta_v=h(\lambda^{-1})=h(\lambda),
```

by the ordinary absolute height and the product formula. Only finitely many finite terms are nonzero. ∎

This local theorem is entirely independent of any Diophantine conjecture.

## Reduced bad support and the abc calibration

Write $\lambda=a/c$ with $`a,b,c>0`$, $a+b=c$, $\gcd(a,b)=1$. Then $h(\lambda)=\log c$.

The four-pointed line has smooth separated marked reduction precisely at primes not dividing $abc$. Indeed the standard projective line model works whenever $\lambda$ and $1-\lambda$ are units. Conversely a smooth proper genus-zero model over a DVR with a section is a projective line bundle, by the relative degree-one linear system of that section; over the local base the corresponding rank-two bundle is free. Three pairwise disjoint sections can be taken to $0,1,\infty$ by a projective linear coordinate change over the DVR. The fourth remains disjoint exactly when its cross-ratio with the three sections and the difference from one are units. Thus the reduced conductor over $\mathbb Q$ is

```math
r(\lambda)=\log\mathop{\mathrm{rad}}(abc).
```

It follows from R1 that the assertion

```math
H_{\mathrm{rad}}(\lambda)\le (1+\epsilon)r(\lambda)+C_\epsilon
```

for every positive coprime triple and each $`\epsilon>0`$ is equivalent to the usual abc conjecture, with additive constants differing by at most $\log4$. This is an equivalence even with computable constants. It isolates the sharp global bound in a genuine geometric metric, rather than in arbitrarily chosen adelic norms.

## Why a placewise reduced-support inequality is impossible

Take $\lambda=p^e$ for a fixed rational prime $p$ and a positive integer $e$. At the prime $p$, the two distinct characteristic-zero points $0,\lambda$ collide to depth $e$. The exact formula gives

```math
-\log R_p=e\log p,
```

while the reduced local conductor is only $\log p$. Thus no estimate of the form $`-\log R_p\le C\log p+C'`$ with constants independent of $e$ can hold at this place, even for **optimal** embedded discs. Other places, including infinity and primes dividing the cross-ratio differences, must be involved in any successful global estimate. This example does not disprove a global conductor inequality; it disproves the proposed placewise substitute.

The same issue motivates the study of node thickness and relative metric correction terms on stable marked curves. The actual global problem is a lower bound for the product of admissible radii after intrinsic normalization. Neither the local pluriform estimate of Chapter 7 nor ordinary positivity of a norm gives that lower bound. A new global Frobenius, capacity, or intersection-theoretic input is needed.
