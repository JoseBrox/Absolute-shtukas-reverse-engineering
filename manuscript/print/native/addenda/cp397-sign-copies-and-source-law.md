---
title: "CP397 sign copies and the finite source copy law"
subtitle: "The ordered receiver, two metric repairs, and their different cap conditions"
author: "Absolute Shtukas project"
date: "29 December 2026"
lang: en
---

**Original marked geometry.** On one literal two-sign slice, the old tensor receiver retains the ordered factors at each tested precision. A real statistic of those factors has a Gaussian limit. Neither fact gives the orthogonal copy theorem of the source. We compare two exact native repairs and state what the source weighted-copy law actually preserves. All logarithms are natural.

## 1. The original receiver and a separate real statistic

Use the [literal CP397 sign slice][slice]. Write $M=4\cdot7^4 11^4 19^4 23^4$, $a=M-1$, $A=aU$, $B=MV$, and $z_s=A+sB$ for $s=\pm1$. The columns $U,V$ are the original integral section of $\pi=(\kappa,c)$ in the held physical carrier. The dependent readings are $d=4c-7\kappa$ and $\rho=7\kappa$. On this slice the two old Walsh records both read $(a,sM)$. Let $R$ be the rationals integral at $2,7,11,19,23$ and put $\xi=\kappa/a$: $a$ is a unit at all those primes. This is a fixed chart, not an arbitrary family of pure tensors.

For $Z_{\mathbf s}=\bigotimes_{i=1}^{n}z_{s_i}$, the old tensor observation is $\pi^{\otimes n}$. Its empty and singleton entries are $a^n$ and $a^{n-1}Ms_i$. Dividing by the specified units gives the **ordered** pairs $(a,Ms_i)$ in each original quotient, without a new tap. It does not distinguish signs at depths where those pairs already coincide. The full raw contractions $T_i=\xi^{\otimes(i-1)}\otimes\mathrm{id}\otimes\xi^{\otimes(n-i)}$ return the actual $z_{s_i}$. More generally their joint image on the old held tensor module comprises the tuples $v_i$ with common $\xi(v_i)=t$. Apply $\xi$ to each output for necessity; for sufficiency take
$$
 t A^{\otimes n}+\sum_i A^{\otimes(i-1)}\otimes(v_i-tA)\otimes A^{\otimes(n-i)}.
$$
This suffices also in the tested quotients. It is not independent surjectivity onto all tuples.

Take $n=k^2$, $k=1+jM$ with $j\ge0$. The linear statistic $F=k^{-1}\sum_i c\circ T_i$ is integral at the tested primes and reads $(M/k)\sum_i s_i$. For the independent literal signs, the real normalization $Y_k=\sqrt{\log2}\,F/M$ has characteristic function $\cos(t\sqrt{\log2}/k)^{k^2}$. Its variance is $\log2$, its fourth moment $(\log2)^2(3-2/k^2)$, and its limit in law is the centered real normal of variance $\log2$. Bounded fourth moments also give convergence of the quadratic clipping test at any fixed real radius. This proves a scalar limit for this statistic only.

For a tested prime put $b=v_p(M)$ and $e=v_p(2)$. The raw cap is constant on sign words through depth $b+e$ and detects every sign above it. The entries are $a^{n-|J|}M^{|J|}\prod_{i\in J}s_i$; use the singleton entries for detection. At depth $h$ the sum $F$ has $\min(n+1,p^{(h-b-e)_+})$ outputs and already loses order over the integers. The rational read $F/M$ has sharp **uniform** depth loss $b$: raw depth $h+b$ always suffices for normalized depth $h$, whereas at $h=e+1$ one flip is missed by raw depth $e+b$. Thus the losses are two dyadic and four odd digits for this division, not a loss at every finite target depth. The real factor $\sqrt{\log2}$ is not a cap operation. [G2870] and its [exact replay][c2870] check the finite controls separately from the real limit.

## 2. A sharp orthogonal lift with the projection fixed

Use the actual tied physical metric, not the least-target quotient metric. Its original column data are $\|U\|^2=19898$, $\langle U,V\rangle=-960$, and $\|V\|^2=5123047750$. Write $g=\|A\|^2$, $h_B=\|B\|^2$, $j_0=\langle A,B\rangle$, and for $n\ge2$ set $D=g^{n-1}h_B$ and $E=g^{n-2}j_0^2$. The degree-one word coefficients $W_i=A^{\otimes(i-1)}\otimes B\otimes A^{\otimes(n-i)}$ have exact Gram
$$
 \operatorname{Gram}(W)=(D-E)I+E\mathbf 1\mathbf 1^{\mathsf T}.
$$
Indeed their squares are $D$ and each mixed entry is $E$, as the two different slots yield the two factors $j_0$. No nonzero common rescaling makes them orthogonal. Their normalized sum has physical square $1+(n-1)E/D$, not the statistical variance normalization of Section 1.

Use the actual old free unit port $e_0=e_{0213/2/0}$, outside the support of $U,V$ and killed by the original held rows and receiver. In the positions $i,j$ place $e_0$, in all other slots place $A$, and give this tensor the integer coefficient $j_0$. Denote the result by $Z_{ij}$ for $i<j$. Distinct edges are orthogonal; each has square $E$ and is orthogonal to every $W_i$. With
$$
  D_i=\sum_{j>i}Z_{ij}-\sum_{j<i}Z_{ji},\qquad \widehat W_i=W_i+D_i,
$$
the unique shared edge contributes $-E$ to a mixed Gram entry, while $n-1$ incident edges contribute $(n-1)E$ to the diagonal. Thus the repaired copies are orthogonal with common squared norm $D+(n-1)E$.

Deleting $e_0$ in every factor is an orthogonal projection fixing $W_i$ and killing the edges. For any orthogonal lift with those prescribed projections and common square $t_0$, the perpendicular Gram must be $t_0I-\operatorname{Gram}(W)$, so $t_0\ge D+(n-1)E$ by the eigenvalue on $\mathbf 1$. The displayed integral correction attains the bound. Each old $T_i$ annihilates each edge because it contracts at least one of the two spare legs by $\xi$; likewise $\pi^{\otimes n}$ kills it. Thus the full factor contractions are unchanged, and the raw corrections are even zero modulo $M$ by the coefficient $j_0=-960aM$. This is an orthogonal lift of the degree-one tensor coefficients, not a new independent pure-product section or an isometric sign action on the whole carrier.

## 3. A different pure section, preserving exact diagonals

[G2890] changes the direction that the preceding projection had fixed. Keep $U$ literally. On the old unpinned site-three tag units, with their tied copies, set
$$
\begin{array}{c|rrrrr}
\text{tag}&3021&3102&3120&3201&3210\\\hline
x_0&-8&-8&-7&35&-12 .
\end{array}
$$
This gives zero site sum, and the only remaining strict contrast is proportional to the difference between $3021$ and $3102$, hence zero. The four common pins and expanded fifth are unchanged. On the three spare old unit ports $e_0,e_1,e_2$ with names **0213/2/0**, **0213/2/1**, **3012/1/1**, put $x=x_0+79e_0+8e_1+e_2$ and $V^\sharp=V+64x$. These ports do not meet the old held rows, and $x$ is in the old held receiver kernel.

The literal physical weights give the certificate
$$
 \langle U,x\rangle=15,\qquad
 \langle V,x\rangle=-350208=-32\cdot10944,\qquad
 \|x\|^2=10944 .
$$
Thus $\langle U,V^\sharp\rangle=-960+64\cdot15=0$, and the linear and quadratic changes in $\|V^\sharp\|^2$ cancel. The [G2890 replay][c2890] checks the actual axes, holds, Gram identities and prime depths.

Now take the pure tensor of the **new** representatives $A+sMV^\sharp$ with the same signs as before. All held equations and the four literal named reads are unchanged integrally. The old $\pi^{\otimes n}$ is unchanged; the full raw contractions return the **new** factors. At any Walsh order, a tensor with $MV^\sharp$ on $J$ and $A$ elsewhere has its old square $g^{n-|J|}h_B^{|J|}$ and is orthogonal to those with a different $J$. New pure words have the common square $(g+h_B)^n$, equal to the old uniform-product mean but not to each old word's square. The full Gram and general metric-dual taps are not preserved. The sign map on the occupied plane is orthogonal. An integral ambient isometry would preserve the free-axis span, where the projections of $U,V^\sharp$ have inner product $-952$. It therefore cannot fix $U$ and negate $V^\sharp$.

The raw difference of factors is $64sMx$. Because a free entry of $x$ is one, its exact common depth is eight at $2$, and four at each of $7,11,19,23$. These depths are sharp with the same literal center. For any integral replacement $\widetilde V$ orthogonal to the fixed $U$, the signed difference paired with $U$ is $960sM$; raw divisibility forces the same divisibility of this integer. Its valuations are exactly the stated bounds. Local unit contractions recover factor caps from a deeper raw word cap, so tensoring the pure marked factors does not improve the bound. This is a bound for the full raw comparison, not for the named receiver, which remains exact; and it is distinct from the depth loss in the normalized statistic. The sign-visibility threshold $b+e$, the uniform division loss $b$, and the raw repair depth $v_p(960M)$ answer three different questions.

## 4. The source copy law is exact at finite length

[G2880] concerns the Gaussian-model interface with its named partition profiles. For disjoint alphabet-preserving copies of a common finite coefficient frame, take nonnegative weights $a_i$ with $\sum_i a_i^2=1$. Then the weighted copy of any one profile has the same scalar threshold law, including atoms. With the same frame, weights and placements on a finite family of profiles, all pairwise filtration distances are also unchanged. This is not a conventional independent convolution of scalar random variables.

Here is the finite matching argument. Use the source's [whole-profile binary rotations][rot] and [disjoint-copy orthogonality][ortho]. Put $w_i=a_i^2>0$ (omit zero weights) and $t_i=w_i/(1+w_i)$. Apply $m$ rotations with squared weights $(1-t_i,t_i)$ for each $i$, to both the base and weighted presentations. At a vector of word counts $\mathbf k$ the squared coefficient is $p_{\mathbf k}=\prod_i(1-t_i)^{m-k_i}t_i^{k_i}$, with $\prod_i\binom m{k_i}$ descendants of a base copy. Since $p_{\mathbf k+\mathbf e_i}=w_i p_{\mathbf k}$, the weighted presentation uses the shifted descendant counts. Match whole coefficient blocks at each common weight and send unmatched weighted blocks to fresh sites. The finite alphabet-preserving partial matching extends to one local permutation for the entire profile family.

If $P$ is the product-binomial count law, the squared unmatched mass on either side is
$$
 \delta_m=\operatorname{TV}\!\left(P,\sum_i w_iP(\cdot-\mathbf e_i)\right)
 \le \sum_i w_i\,\max_k \Pr\{\operatorname{Bin}(m,t_i)=k\}\longrightarrow0.
$$
The inequality uses the unimodality of the binomial mass for a shift by one. Orthogonality bounds each remainder's norm by $\sqrt{\delta_m}$ times the original norm. Adding a common cone summand contracts distance, so the two aligned profiles are at distance at most twice that bound. The rotations and matching are isometric embeddings on their own families, forcing the original finite weighted comparison to be exact as $m$ grows. For a single profile the call observables $\mathbf E[(X-b)_+]$ are continuous in filtration distance, by joining the constant $b$ and pairing the mean with the top indicator. Their values agree for all $b$, so the whole threshold law agrees. This uses scalar continuity, not bilinearity of the cone pairing. The full proof also bounds the finite matching error. A finite word in those literal generators, starting at one positive binary site, can only square the small-threshold class count or keep it fixed. It cannot reach the eight classes of three positive binary copies, even though their scalar law is the same.

In particular the source equal-copy law at each fixed $n$ is the original source law, not an asserted Gaussian convolution. The native scalar limit in Section 1 can match that named observable only if the corresponding source law is already Gaussian. Neither the finite source law nor either native repair proves that identification, a common source transport of the original marks, or a cofinal raw-cap theorem.

[slice]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad8f25ade32a7327fd71d452c36ff2bc4d2e9a5f/research/intrinsic-comparison/gaussian-rank-tail-calibration.md#addendum-a-literal-cp397-sign-cannot-be-this-normalized-coin
[G2870]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc8df69dd13fbebe17a24cebd2149f16c7d413a0/research/intrinsic-comparison/cp397-sign-tensor-aggregate.md
[c2870]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc8df69dd13fbebe17a24cebd2149f16c7d413a0/computations/support/cp397-sign-tensor-aggregate.js
[G2880]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5027ad63bee869c86f2a4964dda9768ccdd65cbd/research/intrinsic-comparison/gaussian-finite-weighted-copy-law.md
[G2890]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1a0aad3ab9b3711931b2bd306697b2e696668921/research/intrinsic-comparison/cp397-sign-representative-repair.md
[c2890]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1a0aad3ab9b3711931b2bd306697b2e696668921/computations/support/cp397-sign-representative-repair.js
[rot]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Copies.lean#L240-L305
[ortho]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Rotation.lean#L89-L122
