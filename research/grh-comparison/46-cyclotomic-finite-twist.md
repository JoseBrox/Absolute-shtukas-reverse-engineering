# CB71. Finite Bernoulli tests at every precision and the global twist in BP5

Fix an odd prime $p$, an even $k>0$, and precision $N\ge1$. Use the actual unsmoothed cohomology class $z(k)$ and its order $j^0_{p,k}$ of [CB62](37-cyclotomic-uniformizer-irregularity.md). On the trivial tame branch its order is zero. Otherwise put $m\in\{2,4,\ldots,p-3\}$ congruent to $-k$ modulo $h_0=p-1$, and $t=(-k-m)/h_0$. Choose a smoothing integer $a$ primitive modulo $p$ and let $\mu_a$ be the integral Coleman measure of CB62b. Put

$$ M_i=(a^{m+ih_0}-1)(1-p^{m+ih_0-1})\,B_{m+ih_0}/(m+ih_0),\quad i\ge0.$$

These are integral measure moments, including when $p$ divides the index. Let $\Delta^j M_0=\sum_{i=0}^j(-1)^{j-i}\binom ji M_i$. Then the exact capped order is

$$\min(N,j^0_{p,k})=\min\!\left(N, v_p\!\left(\sum_{j=0}^{N-1}{t\choose j}\Delta^j M_0\right)\right).$$

Indeed for every unit $x$ put $y=x^{p-1}-1\in p\mathbb Z_p$. The integer-valued coefficients of the negative binomial expansion of $(1+y)^t$ give a uniform error in $p^N$ after $N$ terms. Multiply by $x^m$ and integrate. The integral of $x^my^j$ is precisely $\Delta^j M_0$ and has valuation at least $j$. The unsmoothing multiplier $a^{-k}-1$ is a unit. This proves the formula for arbitrarily large $k,N$ relative to $p$, even when the class vanishes. It extends F01/BP5a, whose range had $p>k+1$ and $p\ge N+1$; it implements classical higher Kummer congruences on the actual project normalization. It complements A162’s direct residue sums. For fixed $p,N$ only $N$ moments per branch are needed for all weights in a band, with indices at most $m+(N-1)(p-1)$. It gives no uniform tail estimate by itself.

## An actual failure of the fixed finite-field group order

At $p=37$ the two positive weights $k=4,1048$ have the same tame character $\omega^{-k}$ but

$$ j^0_{37,4}=1,\qquad j^0_{37,1048}=2.$$

The companion script uses the three rational Bernoulli moments at indices $32,68,104$ and independently evaluates the alternating unit distribution at precision $37^3$. Smoothing at $a=2$ is a unit at both weights. Equivalently $-1048\equiv284\pmod{36\cdot37}$ while $-1048\not\equiv37580\pmod{36\cdot37^2}$, consistent with the classical higher irregular pairs. Thus the last equality of [F01/BP5.3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/20a5fcbc9129d543831461940afce7990f11a1ed/research/unified-logarithmic-shtukas/03-integral-dwork-deep-irregularity-and-fejer.md), which makes the order a single tame eigenspace size at $\mathbb Q(\zeta_p)^+$, is false under its stated $p-1\nmid k$ hypothesis. [Kellner, *On irregular prime power divisors of the Bernoulli numbers*, Table A.4](https://doi.org/10.1090/S0025-5718-06-01887-4).

Here is the correct finite-layer group for the **dual cohomology** in that display. Set $K_n=\mathbb Q(\mu_{p^n})$, $\Gamma_n=\operatorname{Gal}(K_n/\mathbb Q)$, $M_n=\mathbb Z/p^n(-k)$, and $X_n$ the maximal abelian pro-$p$ quotient of $G_{K_n,S_n}$ with $S_n$ over $p,\infty$. Then

$$H^1(G_{\mathbb Q,S},\mathbb Q_p/\mathbb Z_p(-k))[p^n]\simeq \operatorname{Hom}_{\Gamma_n,\mathrm{cont}}(X_n,M_n).$$

The nontrivial tame character makes global $H^0(\mathbb Q_p/\mathbb Z_p(-k))=0$, so the left side equals $H^1(G_{\mathbb Q,S},M_n)$. On $G_{K_n,S_n}$ the coefficient is trivial. On $\Gamma_n$ a central tame subgroup of order $p-1$ has no invariants and vanishing higher cohomology on $M_n$; Hochschild–Serre gives vanishing of the outer $H^1,H^2(\Gamma_n,M_n)$ in inflation–restriction. This proves the formula. Already over $K_1$ the cyclotomic action on $\mathbb Q_p/\mathbb Z_p(-k)$ is generally nontrivial. Only mod $p$ (or at a level at which the full twist trivializes) is the corresponding tame calculation justified. The compact/discrete Poitou–Tate exact sequence in BP5.2 is compatible with this correction. Its conversion to an identity for the order of the specified global Soulé generator needs the stated integral global index theorem with exactly that generator. This audit does not use or newly establish that index theorem.

## Size of the ultra-large-prime test on the master-plan bands

Soulé's Theorem 3 and Lemma 2 bound the product of the orders of $H^2(\mathbb Z[1/p],\mathbb Z_p(n))$ over $p\ge4n-1$, for odd $n\ge3$, by a constant depending on $2n-2$. They do not bound the full local regulator. Moreover the sufficient threshold $\log p>(4L)^{20(4L)^4}$ in F01/BP5.4 is outside the actual deep support for large height on both standard CB58 bands. Indeed $d'_p\ge AL$ and the total depth budget give $\log p\le3h/(AL)$. At fixed tolerance $L\gg_\varepsilon h^{1/5}$, and for [CB58’s growing choice](34-weighted-abundance-mixed-saturation.md) $L\ge h^{1/5-o(1)}$. In both cases $h\le L^{5+o(1)}$ up to a fixed tolerance-dependent factor. This upper bound for $\log p$ is far below the threshold. In particular removing primes by this uniform threshold alone cannot change the outstanding residual on those bands. A sharper actual global index calculation could still be relevant. [Soulé, *Perfect forms and the Vandiver conjecture*, §2.6 and Theorem 3](https://arxiv.org/abs/math/9812171).
