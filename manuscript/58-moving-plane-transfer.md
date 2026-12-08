# 58 — Conditional marked-height transfer with a moving plane and an explicit Plücker budget

**Status:** exact elementary height comparison for a two-dimensional space of configurations, allowing the space itself to vary arithmetically. The ensuing sharp estimate is conditional on bounded-degree number-field abc and an independently small plane height. It is not a blanket motion-slope estimate, which Chapter 55 disproves. Track F0.6. Independent review pending.

Let $m\ge3$, let $K$ be a number field, and let $x=(a_i)\bmod K\mathbf1$ be a configuration of $m$ distinct finite marks, with distinguished mark infinity. Use the complete oriented difference embedding
$$D:K^m/K\mathbf1\longrightarrow K^{\binom m2},\qquad (a_i)\longmapsto(a_j-a_i)_{i<j}.$$
Let $U\subset K^m/K\mathbf1$ be any two-dimensional $K$-subspace containing $x$. Give its edge-image plane $D(U)$ the ordinary maximum-coordinate projective Plücker height $H_U$ of its exterior square; this is independent of basis and common scaling. No positivity assumption on its induced motion metric is made.

**Theorem MP1.** There is an actual triple $S=\{1,i,j\}$ of finite labels such that
$$
\boxed{h_{\rm diff}(x)\le h_S(x)+H_U+\log2.}
$$
The triple is allowed to depend on $U$, but the additive constant is independent of the field and configuration.

**Proof.** The coordinate functionals $a_i-a_1$ span the dual of the translation quotient. Their restrictions therefore span $U^\vee$. Choose two independent ones, at indices $i,j$ distinct from 1. In a basis of $U$, the corresponding two rows of its edge matrix have a nonzero minor $\Delta_0$. Write $\Delta_{ef}$ for all two-row minors of that matrix. Every edge coordinate on $U$ is a linear combination of the two chosen edge coordinates with coefficients that, by Cramer's rule, are signed ratios of two-row minors to $\Delta_0$. For each place set
$$M_v=\frac{\max_{e,f}|\Delta_{ef}|_v}{|\Delta_0|_v}\ge1.$$
The coefficients have modulus at most $M_v$. Consequently the largest edge modulus at a finite place is bounded by $M_v\max(|a_i-a_1|_v,|a_j-a_1|_v)$; at an infinite place insert a factor two. The triangle's three-edge maximum is no smaller than the two-coordinate maximum. Sum logarithms with the normalized place weights. The product formula for $\Delta_0$ identifies the sum of $\log M_v$ with $H_U$. This proves the assertion. ∎

Suppose now that bounded-degree number-field abc holds in the relevant degree range $D$. The additive triple of edge differences of $S$ has bad support contained in the bad marked-reduction support $B$ of the full configuration, by forgetting marks. Hence for every $\epsilon>0$
$$
h_{\rm diff}(x)\le (1+\epsilon)(r_K(B)+d_K)+H_U+O_{D,\epsilon}(1).
$$
By the genus-zero comparison of DSR3 the same bound holds for the distinguished stable cotangent height up to a further uniform constant. No extra ramification is introduced by this argument: the plane is over the original field.

**Corollary MP2.** On any collection with independently specified enclosing planes satisfying $H_U\le\eta h_{\rm diff}+C_\eta$ for each $\eta>0$, ordinary bounded-degree number-field abc implies sharp GP on that collection. More generally a uniform bound $H_U\le\theta h_{\rm diff}+C$ for fixed $0\le\theta<1$ gives the leading coefficient $(1+\epsilon)/(1-\theta)$. The proof simply absorbs the plane-height term in the displayed inequality, choosing $\eta,\epsilon$ sufficiently small in the first case.

This criterion permits moving coefficient spaces, not just fixed parameter curves, and does not require the same triangle to attain every local maximum. For example, a configuration specified by $a_i=A_i s+B_i t$ with a rank-two difference matrix has such a plane; the precise overhead is its projective Plücker height, not an unspecified constant depending on the entire moving family. At each place the Cramer ratios can be large, but their normalized sum is exactly that height. When the coefficients vary with subpower height, so does the overhead (by the elementary determinant bounds and the product formula).

**Limitation.** No small-plane theorem for all configurations is asserted. An arbitrary configuration has some enclosing plane, but selecting one does not make its height sublinear. MP1 is a selective transfer with a genuine arithmetic hypothesis on the comparison object, not a way to evade the counterexample of Chapter 55 by changing the metric. The rank-one abc input remains unproved. In particular neither full multi-marked GP nor its uniform effective higher-genus variants have been established.
