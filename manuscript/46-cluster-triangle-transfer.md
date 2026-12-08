# 46 — Triangle heights and collision-cluster transfer beyond anchors

**Status:** unconditional local-to-global height comparison for arbitrary marked configurations; conditional estimates using bounded-degree number-field abc, with improved coefficients on explicitly described collision loci, without a norm-dominating anchor hypothesis. No proof of abc or general sharp GP. Track F0.6. Independent review pending. Continues Chapter 44.

## CT1. A symmetric comparison of all triangle heights

Let $\alpha_1,\ldots,\alpha_m$ be distinct finite coordinates of the omitted marks of a projective line, with distinguished mark at infinity and $m\ge3$. First assume all coordinates lie in a number field $K$. Write $d_{ij,v}=|\alpha_i-\alpha_j|_v$ for each edge $ij$ and use the standard normalized height convention (ideal norms at finite places and ordinary absolute values with multiplicity at infinity). Let $h_{\rm diff}$ be the projective height of the vector of all edge differences. For every unordered triple $T$ of indices let $h_T$ be the projective height of its three pairwise differences. These are precisely additive-triple heights, since $(\alpha_i-\alpha_j)+(\alpha_j-\alpha_k)=\alpha_i-\alpha_k$. Signs do not affect the heights.

At each place put $w_{ij}=\log d_{ij,v}$ and $M=\max_{ij} w_{ij}$. Define deficits $\Delta_{ij}=M-w_{ij}\ge0$. The local contributions
$$A_v=\frac1{\binom m2}\sum_{ij}\Delta_{ij},\qquad
A_{T,v}=\frac13\sum_{ij\subset T}\Delta_{ij}-\min_{ij\subset T}\Delta_{ij}$$
are nonnegative. By the product formula for each nonzero difference, their normalized sums over places are exactly $h_{\rm diff}$ and $h_T$ respectively. This use of mean edge norms avoids selecting a fixed dominating coordinate.

At a finite place, for each threshold $u\ge0$ the relation $i\sim j$ if $i=j$ or $\Delta_{ij}>u$ is an equivalence relation, by the ultrametric inequality. Its blocks are proper clusters (never the entire set, since some edge has deficit zero). Write their sizes $b_1,\ldots,b_k$ and define
$$P_2(u)=\frac{\sum_i\binom{b_i}{2}}{\binom m2},\qquad
P_3(u)=\frac{\sum_i\binom{b_i}{3}}{\binom m3}.$$
Layer-cake integration yields
$$A_v=\int_0^\infty P_2(u)\,du,\qquad
\frac1{\binom m3}\sum_T A_{T,v}=\int_0^\infty(P_2(u)-P_3(u))\,du.$$
If every proper block has size at most $s$, $2\le s\le m-1$, then $P_3(u)\le(s-2)P_2(u)/(m-2)$, by the binomial identity for each block (blocks of size one contribute zero). Hence
$$
A_v\le C_s\frac1{\binom m3}\sum_T A_{T,v},
\qquad C_s=\frac{m-2}{m-s}.
$$

At infinity replace the complex distance by the single-linkage ultrametric
$$d'_{ij}=\min_{\text{paths }i\leadsto j}\max_{\text{edges of path}}d_e.$$
A minimizing path can be chosen simple, and the triangle inequality gives $d'_{ij}\le d_{ij}\le(m-1)d'_{ij}$. Apply the same cluster calculation to $d'$. Each of $A_v,A_{T,v}$ differs from its surrogate value by at most $\log(m-1)$: the difference of the maxima and the difference of the averages both lie in $[0,\log(m-1)]$. Define the archimedean cluster bound by the largest block in the threshold partitions of these surrogate distances. It is an explicit condition on the actual configuration, not a consequence of good reduction.

**Theorem CT1.** If the proper threshold clusters have size at most $s$ at all places (with the specified surrogate at infinity), then
$$
\boxed{h_{\rm diff}\le C_s\frac1{\binom m3}\sum_T h_T+(1+C_s)\log(m-1).}
$$
In particular this holds on every configuration with $C_{m-1}=m-2$, without any additional hypotheses. The proof is the preceding calculation summed with normalized place weights. For $s=2$, $C_s=1$. The unconditional factor $m-2$ is optimal for the pointwise ultrametric mean-deficit inequality: take one cluster of size $m-1$ with a common positive internal deficit and a singleton outside it. This optimality is about the elementary local averaging comparison, not about the optimal coefficient of a global arithmetic height conjecture.

## CT2. Exact collision-weighted conductor budgets

Let $B$ be the bad separated marked-reduction primes for the full marked line. For each triangle $T$, let $B_T$ be its corresponding bad set with the distinguished mark still at infinity. At a finite place the three-point affine normalization using any two of the triangle's marks and infinity is integral with separated remaining mark exactly when its three edge distances are equal. Thus $B_T\subset B$ and the conductor of the additive triangle triple is exactly $B_T$.

Let $b_v$ be the number of triangles with nonconstant edge valuations at $v$ and put
$$\overline r=\frac1{[K:\mathbb Q]}\sum_{v\in B}
 \frac{b_v}{\binom m3}\log Nv.$$
This is exactly the average of the triangle conductors, and $\overline r\le r_K(B)$. It can be much smaller when a degeneration affects only a small subset of triples. No independence of valuations across primes is assumed.

Assume number-field abc uniformly in the chosen field-degree range with coefficient $1+\epsilon$. Apply it to every triangle, then use CT1 and DSR3:
$$
\boxed{h_\psi^{\rm st}\le
 C_s(1+\epsilon)(\overline r+d_K)+O_{m,D,\epsilon}(1).}
$$
With $s=m-1$ this needs no cluster hypothesis at infinity or at finite places. It is a different conditional bound from the anchor estimate of Chapter 44: all collision budgets, not the maximum conductor of each individual triangle, are used jointly. A sharper $s$ is justified only when the stated cluster bound holds also at infinity.

Two examples:
- At a prime where exactly one pair has smaller distance than every other pair, precisely $m-2$ triangles are bad. The factor in $\overline r$ is $6/(m(m-1))$. If every bad prime is of this type, the unrestricted coefficient $m-2$ yields a reduced-conductor coefficient $6(m-2)/(m(m-1))\le1$ for every $m\ge3$. Over a **fixed** ground field the excess coefficient on $d_K$ is constant and can be absorbed. This gives conditional sharp GP on that collision locus, even if no fixed anchor coordinate dominates everywhere. It does not give the sharp discriminant coefficient uniformly in varying fields.
- If proper threshold clusters have size at most two at all places, the coefficient on $\overline r+d_K$ is $1+\epsilon$, hence sharp also in varying bounded-degree fields. At finite places this allows several simultaneous disjoint close pairs. A bound on cluster size only at finite places is not enough for this second statement: the large archimedean deficits must also be accounted for.

More generally the exact displayed condition $C_s\overline r$ gives a quantitative criterion for how much collision budget a hyperelliptic half-height transfer can absorb. With the hypotheses of BT3, one obtains the conditional bound for the marked Weierstrass cotangent height with one half of the right-hand side, including the factor on the discriminant. If a splitting extension is required, apply CT1–2 on that field, and use the bounded-degree and different budget of DSR1/BT3. The cluster and collision hypotheses are evaluated on the split configuration; no claim that an arbitrary change of field or markings preserves a special locus is made.

This proof does not establish a general coefficient one for arbitrary multi-marked configurations, or a new independent arithmetic inequality. It shows that the anchor restriction is not necessary for all sharp conditional transfers. The finite combinatorial estimate was checked exactly on 215,266 proper integer partitions for $3\le m\le40$; these tests complement, rather than replace, the layer-cake proof.
