# CP-010 — Arithmetic logarithmic differential and slope obstruction

**Track:** F0.5c. **Status:** exact arithmetic test module, rank-one metrized quotient, and congruence cancellation theorem proved; the lower slope bound is open.

Chapter 18 constructs a universal Leibniz module with additivity imposed only on $a+b=c$, following the arithmetic-derivative approach of Pasten. Its nondegenerate transverse differential $\ell=W/(abc)$ takes values in $R^{-1}\mathbb Z$ with $R=\mathop{\mathrm{rad}}(abc)$. After compressing to the three logarithmic values and forming a metric quotient $T$, one has

```math
\widehat{\deg}T=\log R-\log c-\log\eta+O(1),\qquad 1\le\eta=c^{o(1)}
```

with effective bounds on the saturation factor. The finite comparison is intrinsic to the triple and does not use a fixed algebraic family map. The sharp global target is equivalent to $\widehat{\deg}T\ge-o(\log c)$, in the uniform epsilon-plus-constant sense.

Relaxing additivity to a congruence modulo $`c/R_c`$ and allowing arbitrary values in $`R_a^{-1}\mathbb Z`$ and $`R_b^{-1}\mathbb Z`$ produces an exact CRT kernel of index $`c/R_c`$. Its minimum nonzero transverse difference is $c/R$. Independent copies have the same normalized index loss. Thus this naive growing-rank mechanism does not prove the missing estimate.

This is not a new proof of abc, nor a priority claim for the arithmetic Wronskian. Pasten's 2022 paper and the October 2026 Laniewski–Müller preprint are explicitly credited. The metrized quotient and relaxed congruence benchmark identify what additional global geometry must accomplish.

## Next steps

1. **F0.5c:** construct a prime-sensitive geometric source with a lower quotient-slope estimate, or a mechanism that couples rather than repeats the congruence directions.
2. **F0.5c:** test it against the exact determinant and saturation identities of Chapter 18. Do not assume the degree estimate of $T$ as an independent theorem.
3. **F0.5d:** obtain explicit local constants and continue the independent effective chart work.
4. **F0.7–8:** derived integral invariants and finite-support spectral reductions remain separate from this arithmetic inequality.
