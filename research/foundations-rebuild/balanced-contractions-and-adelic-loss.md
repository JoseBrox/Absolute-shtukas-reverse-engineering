# Balanced contractions and adelic loss

**AP-007.7c.** We derive the geometric grid used for the prime volumes from the ordinary spectral price. In particular the [Euclidean slice estimate](../intrinsic-comparison/adelic-slice-height.md) and [the determinant inequality on all words](prime-volumes-on-the-full-word-space.md) no longer need a separate constrained contraction theorem as an input. This replaces the invocation, not the credit for the original grid and factorization ideas.

The averaging idea is from Alpöge, Anonymous and Claude, [M95056, `w846449` through `w362293`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M95056.lean#L154-L242). We give the argument for general finite incidences, with different cell types, in arbitrary finite Euclidean dimension. The arithmetic application uses a simultaneous comparison as before. We also obtain an entropy bound at arbitrary planar placements, without assuming any estimate for copying the given tensor.

## 1. Balanced groups of legs

Use a compatible ordinary price $H$ on Euclidean space and the rules of [AP-007.7b §1](the-price-of-a-constrained-contraction.md#1-data-and-theorem). In particular $W$ is mean width, normalized to be length on segments. Translation invariance follows from joint convexity since the price on a line of common translations is bounded by the fixed width times the logarithm of tensor rank.

For each type $i$ take $N_i>0$ cells with the same nonzero tensor $T_i$ at positions $y_{iv}$ indexed by legs $v$. The whole cell $t$ is translated by $d_{it}$. Form the product over all cells. At each node $b$ group together any collection of legs placed at its location $s_b$. Each occurrence of a leg is used at most once. Leave the other legs visible. Require the following balance.

> For each $b,i$, the number $k_{bi}$ of grouped occurrences of leg $v$ at $b$ is independent of $v$ in type $i$.

Include a free input of $R_b\ge1$ symbols at node $b$ by multiplying by the all-ones vector. Encode the label there as a pair $(z_b,w_b)$ of input and output, by any injection, extending by zeros. Write $Q_b$ for the largest number of distinct outputs occurring with any one input on the support. Let $C$ be the supremum of the normalized boundary prices after graph contraction on powers. In power $n$, at each node use a function $z_b^n\mapsto w_b^n$, multiply by an indicator of a subset of the input words and sum over those words. The normalized price is $1/n$ times the price of the result. Take $R$ to be the convex hull of the visible sites, using a dummy site with trivial index if necessary. Only the choice of the copied output sets $P_b$ is constrained to $R$; original meeting points $s_b$ and the translated averaging are in the supplied ambient geometry. Distinct abstract nodes at a common physical location keep their distinct tags and their local maps are tensored.

For a nonempty finite **list** $K$, allowing coinciding locations as distinct slots, let $C_KT_i$ repeat the label of each leg $v$ at all $y_{iv}+a$, $a\in K$, keeping each coefficient once. The same notation for compact convex sets uses the continuous extension by finite approximations.

**Theorem.** For $P_b$ ranging over nonempty compact convex subsets of $R$, put
$$
          K_i=\frac1{N_i}\sum_b k_{bi}(P_b-s_b)
$$
using Minkowski sums, with empty sum $\{0\}$. Then
$$
 C\ \ge\ \min_{(P_b)}\left\{
   \sum_i N_i H(C_{K_i}T_i)+\sum_b W(P_b)\log(R_b/Q_b)
                                  \right\}.                        \tag{1}
$$
In particular, suppose $H(C_KT_i)\ge H(T_i)+c_i W(K)$ for all nonempty finite $K$. Then
$$
 C\ \ge\ \sum_i N_i H(T_i)
     -W(R)\sum_b\left(\log(Q_b/R_b)-\sum_i k_{bi}c_i\right)_+ .      \tag{2}
$$
The expression in (1) can use the dependence of the gains on a **common** family of shapes, even when separate uniform constants in (2) lose information.

**Proof.** Apply [AP-007.7b (3)](the-price-of-a-constrained-contraction.md#1-data-and-theorem) to this product. At the minimizing sets test the single-copy tables which retain the pairs on their supports, with charge $\log Q_b$ per unit width. It suffices to bound the price of this copied tensor from below for arbitrary finite $P_b$, and pass to limits.

At each point of $P_b$ unpack the pair to its constituent legs and the free input. This is a local coordinate change on the used labels. We now have a product over cells, together with independent free labels worth $\sum_b W(P_b)\log R_b$. In each cell, a grouped leg is repeated over the corresponding $P_b$. A visible leg is unchanged.

Fix type $i$. Use the same abstract list of copies in each cell, indexed by
$$
                  a\in\prod_b P_b^{k_{bi}} .
$$
For each $v$, enumerate its $k_{bi}$ occurrences at $b$ in any order. If $(t,v)$ is the $j$th, place the copy indexed by $a$ at $a_{bj}$. For a visible leg repeat at its original site. This changes no price since duplicating or erasing identical copies at a single site is free.

Subtract $d_{it}$ in cell $t$. For each fixed $(v,a)$ its mean position across the $N_i$ cells is now
$$
              y_{iv}+\frac1{N_i}\sum_b\sum_{j=1}^{k_{bi}}(a_{bj}-s_b).
$$
Indeed at the $j$th occurrence the original position before the translation back was $s_b$. Thus averaging positions gives exactly the copies on $K_i$, up to coincidences and convex hull. Joint convexity bounds the sum of the cell prices below by $N_i H(C_{K_i}T_i)$. This proves (1). For (2) use $N_iW(K_i)=\sum_b k_{bi}W(P_b)$ by Minkowski additivity, and $0\le W(P_b)\le W(R)$.

## 2. The arithmetic grid

For a single tensor $T$ on a nonempty leg set $V$ put
$$
 X=\{0,\ldots,m\}^V,\qquad B=\{0,\ldots,m-1\}^V,\qquad
 N=|X|,\quad M=|B|,\qquad m\ge1 .
$$
Use cells $t\in X$ with translations $\sum_v t_v y_v$. Node $b\in B$ receives leg $v$ of cell $b+\mathbf 1-e_v$ for each $v$. These legs meet at $\sum_v (b_v+1)y_v$. No occurrence is used twice and $k_b=1$. If leg $v$ has input and output alphabets $Z_v,W_v$, take the product code at the node: $z_b$ consists of the ordinary input labels and the independent free input of size $R_0$, while $w_b$ consists only of the output labels. Unused complementary components are singletons. Then $Q_b\le\prod_v|W_v|$ without charging the already present input again. Keep one parameter index for each abstract node, including when two meetings are at the same physical site.

Suppose $H(C_KT)\ge H(T)+cW(K)$ for every finite list, and $\sum_v\log|W_v|\le c+\log R_0$. By (2), for every $\eta>0$ there is a power $\nu>0$ with graph maps and indicator coefficients giving a nonzero result of price at least
$$
                           \nu(N H(T)-\eta).                       \tag{3}
$$
This proves the assertion needed from [M95056, `w362293`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M95056.lean#L222-L242) for the ordinary price. The indicators really are $0,1$, by the type argument in AP-007.7b. Thus no bound for auxiliary coefficients or integrality of an optimizing spectral extension is necessary.

For clarity take the ordinary geometric and local functionals from [OpenAI's simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L187-L238). For a nonzero integer tensor $T$ in the plane write
$$
       L(T)=\sum_p\mathbb E\lim_{\lambda\downarrow0}
                          \frac{H(T)-P_{p,\lambda}(T)}{\lambda}.
$$
If $J$ is any nonempty subset of legs, write $a$ for the product of their active alphabet sizes and $b_0$ for the largest Euclidean norm of a slice fixing their labels. We obtain
$$
               2L(T)\ \le\ 2\log b_0+(\log a-c)_+.                 \tag{4}
$$
Indeed make $J$ the outputs and the remaining legs the inputs. Take $\log R_0\ge(\log a-c)_+$. Use (3) in [AP-002.1 §§2–4](../intrinsic-comparison/adelic-slice-height.md#2-nearly-maximal-geometric-value-on-a-grid). To recall the accounting, replacing the indicators by independent parameters and evaluating at roots of unity preserves integrality. The sum of squared coefficient norms is at most
$$
                  b_0^{2N\nu} R_0^{M\nu}
                           \left(\prod_v |X_v|\right)^{(N-M)\nu}
$$
with $X_v$ the original alphabets. The chosen outputs are fixed when the input variables of a cell layer are summed, by the ordering by $\sum_{v\in J}t_v$ there. The prime prices can only decrease from $N\nu P_{p,\lambda}(T)$ under the contractions, since they are integral at the actual meetings. First bound a finite sum at fixed scale, let the evaluation grid grow, let $\eta$ decrease to zero and take $m\to\infty$. Rounding $R_0$ costs nothing in the limit by first applying this estimate to powers of $T$, since copying commutes with powers. The [first-order loss rule](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L995-L1012) gives (4).

In particular (3) supplies the sole constrained contraction step in [AP-007.4b §4](prime-volumes-on-the-full-word-space.md#4-prime-loss-and-row-optimization). The derivative estimate used for $c$ there is unchanged.

## 3. An entropy bound without an assumed copying estimate

Group all legs at each distinct site into one index. Keep this grouping fixed. Assume at least two sites, with positions $y_v$. Let $d\mu$ be half arc length on the unit circle, so $W(K)=\int h_K\,d\mu$ with $h_K$ the support function. Write $v(u)$ for the unique site maximizing $u\cdot y_v$, outside the finite tie set.

For numbers $r_v\ge0$ put
$$
 \begin{split}
 \mathcal C_y(r)
   &=\inf_{K:\ W(K)>0}\ \max_{z\in K}
       \frac1{W(K)}\int r_{v(u)} (h_K(u)-u\cdot z)\,d\mu(u).
 \end{split}                                                       \tag{5}
$$
The infimum ranges over nonempty compact convex sets of positive width; it suffices to take convex polygons, including segments, by continuity of support functions and the optimized linear term. The weight multiplying $r_{v(u)}$ is nonnegative and integrates to one after normalization. Therefore $\mathcal C_y$ is homogeneous, nondecreasing and $1$-Lipschitz in the maximum norm, between the least and greatest $r_v$ on the vertices of the hull. The maximum in $z$ is just a linear optimization.

**Transitive case.** If the tensor has a legwise permutation group preserving it and transitive separately on each active alphabet of size $a_v$, then one can use
$$
                     c=\mathcal C_y((\log a_v)_v)                  \tag{6}
$$
in (4). In fact fix a finite set with hull $K$, and translate it by $-z$ for any $z\in K$. Include the original sites as extra copies for free: since $0\in K-z$, each added location is in the convex hull of that leg's existing copies, and the common-copy rule charges zero width increase. Start with the original tensor and add the translates of each leg, in decreasing order of $\log a_v$. Each increment of width of the **whole current set of sites** gives at least that increment times $\log a_v$ in price, by the [transitive tap inequality](copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap). The action extends to added copies, so the argument iterates. For a fixed direction $u$ the total increase in support value is $h_K(u)-u\cdot z$, by Minkowski addition. All of it has occurred by the time the translates of $v(u)$ have been added. Consequently its charge is at least $\log a_{v(u)}$ times that increase. Integrating proves the copy inequality with (6).

**General case.** For a law $p$ on the joint support of $T$, let $r_v(p)=\operatorname{Ent}(p_v)$ be the entropies of its marginals, in natural units. Write $\partial H(T;y)$ for the subdifferential with respect to the grouped positions. Then
$$
 \boxed{\quad 2 L(T)\ \le\
   \max_{p}\left\{\operatorname{Ent}(p)
          +\sum_\alpha p_\alpha\log |T_\alpha|^2
          -\mathcal C_y(r(p))\right\},\quad}                       \tag{7}
$$
where one may restrict to $p$ satisfying $\|g_v\|\le r_v(p)$ for every $v$ for **some** $g\in\partial H(T;y)$. In particular the right side is at most $2\log\|T\|_{\rm F}$ by the log-sum inequality. In the case of just one grouped site the ordinary Frobenius bound suffices.

To prove this, project $T^n$ at each leg onto words with prescribed symbol counts. Among the polynomially many projections there is a nonzero $U_n$ with
$$
                     H(U_n;y)\ge nH(T;y)-O_T(\log(n+1)),
$$
by the ordinary sum bound at these fixed sites. Simultaneous permutations of slots preserve the tensor and act transitively on each of its active grouped alphabets. In fact, starting from any nonzero word assignment, simultaneous permutations realize every rearrangement of its marginal at a single site. Thus each active alphabet is the full marginal type class. If $a_{nv}$ are their sizes, all slices at a given leg have equal Euclidean norm. Use (4) and (6), fixing one leg of **largest** alphabet. Since $c\le\max_v\log a_{nv}$ we obtain
$$
             2 L(U_n)\le 2\log\|U_n\|_{\rm F}
                                  -\mathcal C_y((\log a_{nv})_v).  \tag{8}
$$

For any finite prime set and fixed positive scale, each $P_{p,\lambda}(U_n)\le nP_{p,\lambda}(T)$ by the integral projection. Hence the corresponding finite sum of normalized losses for $T$ is at most $L(U_n)/n+O_T(|S|\log(n+1)/(\lambda n))$ as $n\to\infty$, using the first-order loss bound on $U_n$. Here $S$ and $\lambda>0$ are fixed when taking the subsequence. This order of limits avoids dividing a fixed projection error by a vanishing scale.

Group the terms of $\|U_n\|_{\rm F}^2$ by joint counts. Take a most expensive joint type $p^{(n)}$ and a converging subsequence with limit $p$. There are polynomially many types. The multinomial estimates give
$$
     \lim \frac{2\log\|U_n\|_{\rm F}}n
      =\operatorname{Ent}(p)+\sum_\alpha p_\alpha\log |T_\alpha|^2,
      \qquad
     \lim \frac{\log a_{nv}}n=r_v(p)
$$
along this subsequence. For the slope restriction choose any $g^{(n)}\in\partial H(U_n;y)/n$. Transport of one grouped index gives $\|g_v^{(n)}\|\le(\log a_{nv})/n$. At every placement $y'$ we have $H(U_n;y')\le nH(T;y')$ by projection. The supporting inequalities therefore put any cluster point of the $g^{(n)}$ in $\partial H(T;y)$. Now use continuity in (5), then let the scale decrease to zero and exhaust the primes. This proves (7).

As a check, on a diagonal with distinct sites all marginal entropies equal the joint entropy. The entire entropy term cancels, leaving the logarithm of the largest squared coefficient. For a common nonzero integer coefficient the bound is sharp by the scalar and shared-label rules. On two distinct sites with matrix rank $d$, the positional slopes have norm $\log d$, so the correction is at least $\log d$.

**Attribution and dependencies.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dcab86b569bf12613ce48d5f653d03f856fbfda8/research/foundations-rebuild/balanced-contractions-and-adelic-loss.md). Euler independently audited the incidence and coefficient identity, and kept the arithmetic/ordinary input boundary explicit. This is a paper proof. Independent exact controls checked 40 leg-centroid identities and 4,096 copied-label coefficient cases, including all 3,584 disagreeing-label zeros; they do not prove the price laws. The geometric argument requires the ordinary spectral geometry in AP-007.7a–b. The arithmetic comparison and its first-order loss rule remain external in this application. Neither an independent construction of the initial modular plane nor a proof that a given arithmetic order has a non-tree spectrum follows from (1).
