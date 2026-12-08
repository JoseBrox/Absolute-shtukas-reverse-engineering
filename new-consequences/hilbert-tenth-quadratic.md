# NC10. Hilbert's tenth problem over quadratic number fields

**Importance:** 10/10. **Status:** provisional, preprint-dependent conditional implication. This is kept distinct from the fully checked elementary reductions and established literature applications. The November 2026 source explicitly claims the needed theorem, but this project has not independently audited its proof or the recent Diophantine-definability results on which it depends.

## Precise proposed consequence

If the number-field abc inequalities in the announced bundle are proved, and the recent theorem of Pasten–Vidaux and its cited inputs are correct, then $\mathbb Z$ is Diophantine in every quadratic number field $K$. In particular no algorithm decides whether an arbitrary polynomial over $K$ has a zero in $K^m$ (the whole field, not just $`\mathcal O_K`$).

More generally the same conclusion applies to a number field $K$ admitting an elliptic curve $E/\mathbb Q$ with

```math
0<\mathop{\mathrm{rank}}E(\mathbb Q)=\mathop{\mathrm{rank}}E(K).
```

No assertion that the needed rank-stability condition holds for all number fields follows from our present inputs.

## Deduction

1. Fix $K$. The stated fixed-degree abc inequality in AbcInequalityFields yields the ordinary number-field abc, because the degree and log root discriminant of $K$ are fixed, and the parameter $n$ can be chosen to make $1/(n+1)$ smaller than any prescribed positive error. The same implication follows from the three-pointed projective line in the Vojta assertion, as detailed in [NC7](arithmetic-dynamics.md#step-1-the-generalized-abc-hypothesis).
2. H. Pasten and X. Vidaux, [*On Hilbert's tenth problem for number fields*](https://arxiv.org/abs/2611.24748), November 2026, Theorem 1.1, asserts that abc over $K$ together with the displayed elliptic rank-stability hypothesis implies Diophantine definability of $\mathbb Z$ in $K$. Their Corollary 1.2 specializes this to every quadratic $K$, using the rank-stability result of Zywina. We use exactly these theorem statements; their definability construction is not supplied by abc alone without the accompanying results.
3. Suppose $D(t,u)=0$ is an existential polynomial definition of $\mathbb Z$ in $K$ (the tuple $u$ may have arbitrary finite length). For any integer polynomial $`P(t_1,\ldots,t_m)`$, there is an integer solution of $P=0$ if and only if the finite polynomial system
   ```math
   P(t_1,\ldots,t_m)=0,\qquad D(t_i,u_i)=0\quad(1\le i\le m)
   ```
   has a solution in $K$. This is a computable transformation of the given integer polynomial, with the definition fixed. A finite polynomial system over a number field reduces to one equation: for $r$ equations, fix a finite extension $L/K$ of degree at least $r$ and linearly independent elements $`e_1,\ldots,e_r`$ of $L$ over $K$. The norm polynomial $`\mathop{\mathrm{Norm}}_{L/K}(\sum_j e_j f_j)`$ vanishes exactly when all $`f_j`$ vanish. Such extensions and bases exist, and can be effectively constructed, e.g. by an Eisenstein polynomial at a finite prime of $K$. Its coefficients lie in $K$. Thus an algorithm for Hilbert's tenth problem over $K$ would decide the integer problem, contradicting the Davis–Putnam–Robinson–Matiyasevich theorem.

## Why this remains provisional

Pasten–Vidaux's proof uses recent work on the Diophantine definition of $\mathbb Z$ in $\mathbb Q$, in particular A. Burungale, [arXiv:2611.16130](https://arxiv.org/abs/2611.16130), as well as Pheidas predicates and elliptic rank stability. Those recent results need independent verification. We inspected the theorem and corollary and their stated dependencies; we have not independently verified all of that chain. The conditional implication in Step 3 is elementary and complete, but this note is not a new unconditional proof of either rational or quadratic-field Diophantine definability.

This is a high-priority item to audit independently. It should not be counted among established new consequences without the explicit preprint caveat. The earlier repository investigation of [Diophantine integers](../consequences/diophantine-integers.md) is a separate partial project.
