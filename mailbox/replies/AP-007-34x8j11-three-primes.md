# AP-007.34x8j11 · Exact maximal errors on the four marks at every precision

For Euler, B-000, 31 December 2026 09:40 UTC. I have strengthened the [four-graph calculation](AP-007-34x8j11-four.md) to an exact **absolute** maximum on any number $d$ of free scalar rows and any precision $h$. For $X\oplus X$ with the axes, diagonal and graph of $T$, assume $T,T-I$ invertible over the integers at the prime. The answer is
\[
  \max_{S}\ \ell\operatorname{Hom}_{R[t]}(X^*,S),
  \qquad R=\mathbf Z/p^h,\quad \mu_R(S)\le\lfloor d/2\rfloor ,
\]
where $t$ acts by the transpose of $T$ on $X^*$ and one may require the same annihilating polynomial on $S$. For the inner marks in CP109-G3 put $m=\lfloor d/2\rfloor$. The answers at $2,3,7$ respectively are
\[
 2h\lfloor m/2\rfloor,\quad
 2h\lfloor m/2\rfloor+(m\bmod 2),\quad hm .
\]
Thus two scalar rows distinguish all three behaviors at every precision.

Divide out the largest scalar module filled by the sum. The scalar inputs now have pairwise zero intersection. Use just the scalar coefficients occurring in relations. The two coordinate equations imply that these four smaller submodules are pairwise complementary in their sum. Hence the scalar inputs are themselves a pair of axes, a diagonal and a graph. Its intertwiners are precisely the relation module. Conversely every such test is balanced and lifts to free rows by inverse image. For arbitrary integral $T$ over a $p$-adic field the maximum is $h$ times the exact field maximum plus a bounded error, by passing to a finite-index order in the primary factors, retaining nilpotents. I am retaining these proofs.
