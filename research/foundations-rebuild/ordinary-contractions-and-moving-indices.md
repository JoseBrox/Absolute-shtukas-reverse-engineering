# Ordinary contractions and moving indices

**AP-007.7a.** The least possible price in a spectral extension by new sites equals the best price obtained by contracting those sites in tensor powers. The proof differentiates a concave function of multiplicities.

A consequence is a formula for moving several indices on prescribed segments. Independent linear contractions at new sites, with two wires per site, implement the minimum of the old price plus a prescribed linear charge on the segment parameters. This will let us work directly with finite contractions in the [constrained problem](the-price-of-a-constrained-contraction.md).

The relevant precedents are the [valuation extensions of the Alpöge project](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M05191.lean#L74-L96) and its [two-wire construction](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M75964.lean#L51-L88). We use the latter idea. Our argument requires no extension of valuations to constrained operations. Only the segment application uses ordinary spectral metric geometry, with sources indicated below. No Euclidean flat existence theorem or geometric contraction theorem is used.

## 1. Least extension

Theorem 1 is the trivial-valuation case of OpenAI's [earlier price extension theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L69-L181) in *The matrix multiplication exponent is nine fourths*. The proof here is an alternative differentiable version of the supporting-form argument, using an exact binomial identity. The [earlier geodesic-hull determination result](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L238-L269) starts from the full old prices, not just the old wire distances.

Work over a field. On a finite set $Y$ of at least two sites let $F$ be an ordinary tensor spectral point. It preserves zero and unit, multiplies on tensor products, adds on synchronized direct sums and is monotone under local linear maps. Put $H=w\log F$ for a fixed $w>0$, with natural logs and $H(0)=-\infty$.

Adjoin finitely many distinct sites $J$, initially without metric constraints. For a nonzero tensor $S$ on $Y\sqcup J$ define
$$
     g(S)=\sup_{\lambda_j} H\big((\bigotimes_{j\in J}\lambda_j) S\big),
     \qquad
     \bar g(S)=\lim_{n\to\infty}\frac{g(S^n)}n ,
$$
where each $\lambda_j$ is a linear form at its site. On a power it is a linear form on the whole grouped index at that site. Tensor powers are grouped throughout.

**Theorem 1.** There exists an ordinary spectral point on $Y\sqcup J$ extending $F$ on tensors with trivial new sites, and
$$
                \bar g(S)=\min_{F'\ {\rm extending}\ F} w\log F'(S).
                                                                    \tag{1}
$$
The minimizing extension may depend on $S$. There are no assumptions on the metric of $F$.

### Basic bounds

A coordinate contraction can give a nonzero result and every nonzero tensor restricts to the unit. Thus $0\le g(S)\le w\log R(S)$, where $R$ denotes ordinary tensor rank. For nonzero $A,B$ on the enlarged list,
$$
             g(A)+g(B)\le g(AB)\le g(A)+w\log R(B).               \tag{2}
$$
The first inequality uses product contractions. For the second, expand $B$ as a sum of simple tensors. For each term, joint contractions on the new sites of $AB$ give contractions of $A$ times local vectors. An ordinary sum of $r$ terms costs at most their maximum plus $w\log r$, by folding a synchronized direct sum on $Y$. This proves (2). In particular the limit exists by superadditivity. If $B$ has trivial new factors then $g(AB)=g(A)+H(B)$, by the definition of the contractions. Also $g$ is monotone under restrictions on all sites, by composition.

For a synchronized sum on **all** the sites,
$$
       \exp(g(A\oplus B)/w)=\exp(g(A)/w)+\exp(g(B)/w).            \tag{3}
$$
Indeed at each new site the restrictions of a linear form to the two blocks can be chosen independently, and the contracted terms still form a direct sum on $Y$. This holds equally for $(A\oplus B)C\simeq AC\oplus BC$ with arbitrary $C$.

### Differentiation

List any finitely many nonzero tensors $T_1,\ldots,T_l$, including $S=T_1$. For $x\in\mathbb R_{\ge0}^l$ set
$$
 G(x)=\lim_{n\to\infty}\frac1n
       g\left(\prod_i T_i^{\lfloor n x_i\rfloor}\right).
$$
The expressions before division by $n$ are superadditive in $n$ by (2). Their upper bound is linear in $n$. Changing the integer multiplicities changes $g$ by at most the sum of absolute changes weighted by $w\log R(T_i)$. Thus $G$ is Lipschitz, with convergence uniform on compact sets by a finite net argument. Rational rescaling and continuity give positive homogeneity. Superadditivity then gives concavity.

At an interior differentiability point write $h_i=\partial_iG$. All components are between zero and $w\log R(T_i)$. Relations among the listed tensors give the following exact relations among the derivatives.

- If $T_i$ restricts to $T_j$ then $h_j\le h_i$, by adding equal multiplicities in the respective directions. Mutual restrictions give equality.
- For $T_i=T_jT_k$ one has $h_i=h_j+h_k$, by the same argument using the direction $e_j+e_k$. For tensors on $Y$ alone we have $h_i=H(T_i)$.
- For $T_i=T_j\oplus T_k$,
  $$
           h_i=w\log\big(\exp(h_j/w)+\exp(h_k/w)\big).            \tag{4}
  $$
  In fact use (3) after adjoining $\lfloor tn\rfloor$ copies of the sum to the common product defining $G(x)$. The binomial expansion gives
  $$
   G(x+t e_i)=\max_{0\le p\le1}
      \{G(x+tp e_j+t(1-p)e_k)+tw\,\operatorname{Ent}(p)\},
  $$
  where $\operatorname{Ent}(p)=-p\log p-(1-p)\log(1-p)$ with zero endpoint terms. The number of groups is linear in $n$, binomial log counts have the uniform entropy estimate up to $O(\log(n+2))$ for fixed $t$, and convergence on the relevant compact set is uniform. Differentiate at $t=0$ from the right, using the uniform first-order estimate over the directions in this segment. Maximizing the resulting affine function plus entropy gives (4).

Take interior differentiability points tending to $e_1$, possible by almost everywhere differentiability, and a convergent subsequence of their gradients. Homogeneity gives $G(x)=x\cdot\nabla G(x)$ there, so the limiting first component is $\bar g(S)$. The displayed relations persist in the limit.

Use compactness in the product of the closed coordinate intervals over all nonzero tensors in fixed standard finite bases. Rank-one scalars and tensors supported at just one site have forced value $1$; direct sum with a zero block is mutually restrictive with the original tensor. Thus zero, unit and trivial padding do not require separate existence assumptions. Each finite set of the required relations is realized by this argument, including the prescribed first value. Exponentiating after division by $w$ and setting the value at zero to zero gives $F'$. Conversely every extension has $w\log F'(S)\ge\bar g(S)$ by restriction and powers. This proves (1).

## 2. A formula along segments

Take a compatible family of ordinary prices $H$ on a convex Euclidean region, with a wire of dimension $D$ between $a,b$ priced by $\|a-b\|\log D$. On any finite list of positive diameter the price is a positive multiple of a log spectral point on the grouped sites, with unused sites trivial. A common ambient price is used on every restriction of that list. Assume the closed segments below belong to the region.

Let the nonzero tensor $U$ have fixed external indices and additional indices $j\in J$ to be placed at
$$
             p_j(t_j)=(1-t_j)a_j+t_j b_j,
         \qquad l_j=\|a_j-b_j\|>0,\quad 0\le t_j\le1.
$$
Write $h(t)$ for this price. For each $j$ introduce a **distinct** new site carrying the $j$th index of $U$. Connect it to $a_j,b_j$ by wires of dimensions $D_j,L$, respectively. Call the product tensor $S_L$. Treat the original fixed sites and endpoints as visible. Let $G_L$ be the optimum $\bar g(S_L)$ on contracting the new sites. Equivalently a contraction table at $j$ in power $n$ has indices the $n$ original symbols and the two external wire labels of sizes $D_j^n,L^n$.

**Theorem 2.** Suppose $D_j\ge L$ and $\log(D_j/L)\to u_j$ for finite $u_j\ge0$. Then
$$
      \lim_{L\to\infty}\left(G_L-\sum_j l_j\log L\right)
            =\min_{t\in[0,1]^J}\left(h(t)+\sum_j u_j l_j t_j\right).
                                                                    \tag{5}
$$
For example one may take $D_j=\lfloor L e^{u_j}\rfloor$. For a negative charge in the original coordinate, interchange the endpoints and account for the resulting additive constant. With $J$ empty the formula is simply the given price.

### Proof

Placing the new sites at the indicated points and performing the contractions there proves the upper bound. The function $h$ is continuous, since moving an index of dimension $m$ over distance $d$ changes any ordinary price by at most $d\log m$, using a wire in either direction.

For the converse include a finite mesh on each segment among the visible sites. This does not change $G_L$ by compatibility. Apply (1) with the scale of this enlarged visible set. Use the ordinary [geodesic extension](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L584-L600) and [curvature theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L170-L220) of OpenAI on the resulting point, taking the metric quotient first. We only need the CAT(0) comparison inequality for the triangles between the new sites and their two endpoints. In particular this use of curvature is independent of the existence of higher-dimensional spectral flats.

Write $z_j$ for the location of each new site in that metric space. By additivity,
$$
 \begin{split}
 G_L-\sum_j l_j\log L
  ={}&H'(U;z)+\log L\sum_j\big(d(a_j,z_j)+d(z_j,b_j)-l_j\big)\\
    &+\sum_j \log(D_j/L)\,d(a_j,z_j).
 \end{split}                                                       \tag{6}
$$
All three terms are nonnegative. The upper bound is independent of $L$, so every triangle excess tends uniformly to zero as $L$ grows. In a Euclidean comparison triangle with sides $r=d(a_j,z_j)$, $s=d(z_j,b_j)$ and $l_j$, the point on the base at fraction $r/(r+s)$ has squared distance
$$
                 rs\left(1-\frac{l_j^2}{(r+s)^2}\right)
$$
to the opposite vertex. This tends to zero, and the distance in the spectral space is no larger. All the mesh points have their original segment distances, hence are on the same unique geodesic. Use meshes tending to zero with $L$. There are mesh parameters $t_j$ with $d(z_j,p_j(t_j))=o(1)$ and $d(a_j,z_j)=l_j t_j+o(1)$. Moving the fixed-size indices of $U$ to these mesh points shows $H'(U;z)=h(t)+o(1)$. Dropping the nonnegative excess term in (6) proves the lower bound in (5).

### A matrix-sized check

Take just two visible sites $a,b$ at distance $l$. Let $U$ be a wire of dimension $m$ from the hidden site to $b$. Each table at the hidden site is a $D\times (Lm)$ matrix on the visible sites. Its maximum rank is $\min(D,Lm)$ over any field, and a rectangular partial identity attains it. The normalized price is therefore $l\min(\log(D/L),\log m)$, converging to the two-endpoint minimum of $l((1-t)\log m+ut)$. This example does not require the locations of contracted legs to be prescribed in the optimization over matrices.

**Attribution and status.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f3101bb12ccae6089358413f210cb294e4b30e9d/research/foundations-rebuild/ordinary-contractions-and-moving-indices.md). Euler independently audited the entropy and compactness argument, the geometric limits and the exact matrix example. Paper proof. The first theorem uses only ordinary spectral rules, and the second also uses the indicated ordinary metric results. No auxiliary-site price has to be chosen as input.
