# A three-site height obstruction over the base field

**AP-007.8c · Outstanding, scoped.** Work over any number field $K$, including $\mathbf Q$. We prove an arithmetic obstruction for an ordinary plane price. The proof uses the dyadic order with **three** retained sites. It needs no arithmetic local prices as input. On the way from geometry to arithmetic both the block maps and the rounding stay in $K$.

We follow the overall strategy of [OpenAI's adelic comparison, A2–A6](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L570-L1502) and [CP110-B](../intrinsic-comparison/planar-obstruction.md). In particular we use the blocked order and the separation by boundary tensors. The two substitutions are the [three-site geometry](three-retained-sites-for-the-height-comparison.md) and [conditional rounding](conditional-rounding-of-integral-maps.md). The latter allows real places and removes the auxiliary extension and trace. No simultaneous comparison, local selection, or height obstruction theorem is used.

## 1. Statement

Use natural logs, $|p|_v=p^{-1}$ over a rational prime $p$, the usual absolute values at infinity, and $n_v=[K_v:\mathbf Q_{v_0}]/[K:\mathbf Q]$. Write $F_v$ for the coefficient maximum at finite places and the Frobenius norm at infinity. Products and powers of tensors group the legs at each site. The price of the zero tensor is $-\infty$.

Suppose a plane exists for the blocked order of §2. Choose **any** minimal homogeneous such plane price $H$. Here a plane price is an ordinary spectral price on every finite configuration in $\mathbf R^2$, compatible on all lists, with Euclidean wire distances and scale equal to half the perimeter of the convex hull. On nonzero tensors $H$ is the scale times the log of the spectral point, or zero at scale zero. Homogeneity means degree one under simultaneous spatial dilation. Minimality is for pointwise order among homogeneous blocked planes. Such a choice exists by compactness, or by successively minimizing on countably many rational configurations and tests. Transport by wires gives the continuous extension to all positions.

**Theorem.** Fix a nonzero $T$ over $K$ on a finite configuration, and a finite set $\Sigma$ containing the infinite places, places over two and places where $T$ is nonintegral. Given $\delta>0$ and real numbers $a_v$ with $\sum_{v\in\Sigma} n_v a_v<0$, for all sufficiently large $m$ the following decompositions over $K$ cannot all exist for the same power $m$.
$$
       T^m=E_v+Z_v,\qquad
       \log F_v(E_v)\le ma_v,\qquad H(Z_v)\le m(H(T)-\delta)
                         \quad (v\in\Sigma).                         \tag{1}
$$
In particular **one** choice of $H$ works for all configurations and all such tests. Only its ordinary geometric values and blocked monotonicity enter the proof. Minimality is used in the lower grid estimate.

## 2. Precisely which order is used

For integral representatives, write $X\preceq_b Y$ for the [blocked comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L580-L600). For every integer precision $c\ge1$, rate $\epsilon>0$ and seed bound $b\ge1$, for every sufficiently large $n$ and every partition of its positions into sets of size at most $b$ (seeds), one must have
$$
          X^n=P Y^n+G+L,\qquad G\in 2^{cn}\mathcal O_K^{\rm format},
           \qquad \|\sigma L\|_\infty\le 2^{-cn}                    \tag{2}
$$
at all complex embeddings $\sigma$. Here $P$ is a sum of at most $e^{\epsilon n}$ products of integral linear maps. Each product has one map per site per block of a bounded partition coarsening the seeds, and an exterior scalar in $\mathcal O_K[1/2]$. Denominators divide $2^{O(n)}$ and archimedean sizes are at most $e^{O(n)}$. The bound on block size and finite lists of maps are uniform in $n$ and the partition. Different products can use different coarsenings. A blocked point is an ordinary spectral point monotone for this order.

We use the following results on orders. We specify their dependence on the field since the presentation of the adelic comparison specializes to totally imaginary fields.

- In the ordinary order, strict comparison at all points implies that all powers are obtainable by exact restriction from a bounded number of direct copies of the corresponding powers of the supply. See [spectral comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L619-L635). Only a subexponential number of copies would be needed below.
- For (2), weak inequalities at every blocked point imply comparison. Blocked points are preserved on sublists and lists with repetitions, and admit complete geodesic extensions in the class. We use [A2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L602-L824). In that argument scalar rounding at infinity uses the full lattice of $\mathcal O_K$ in the product of the real and complex completions. It applies also with real places. Projection of a comparison of rational tensors onto the coordinate of $1$ in an integral basis still preserves the divisible error and changes the small error by a fixed factor. It gives [unblocked dyadic comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L938-L964) over $\mathbf Q$, so the usual order on positive integers is preserved by the flattening bound. The semiring argument, grouping equal-size seeds and the insertion of midpoints by pairing the two incident wire bundles use no hypothesis about the signature of $K$. Limits preserve the blocked inequalities. These are precisely the extra hypotheses on the modular class in [AP-007.8b §1](three-retained-sites-for-the-height-comparison.md#1-statement).

The existence assumption is therefore meaningful without any arithmetic selection theorem. For an unconditional source one can use [OpenAI's rational modular plane](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1279-L1294), [extension of rational points to the blocked spectrum](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L685-L749) and compactness on unions of finite lists. This source of initial geometry is a separate, substantial input. We keep it distinct from the proof of (1).

## 3. From an alleged violation to two alternatives per tile

Suppose (1) holds along unbounded $m$. Move the sites to nearby rational positions. The change in either geometric bound is at most $m$ times the sum over legs of the original log dimension times the displacement, by transport. Preserve half the gap, translate a site to zero, then dilate to integer offsets $S\subset\mathbf Z^2$. The new gap is still a fixed positive multiple of $m$. Coincident sites can be grouped. If all positions coincide, (1) forces every $Z_v=0$ and contradicts the product formula on any nonzero coefficient raised to power $m$.

Multiply the entire equation by one $\Sigma$-unit so that at every $v\in\Sigma$ we have $\log F_v(E_v)\le-\eta m$ for some fixed $\eta>0$. Indeed the shifts
$$
   m\left(\frac{\sum_{w\in\Sigma}n_w a_w}{\sum_{w\in\Sigma}n_w}-a_v\right)
$$
have weighted sum zero, and can be rounded to the logs of such a unit within bounded error by the $S$-unit theorem. For $\mathbf Q$ simply round the finite logs to multiples of $\log p$ and use the product formula. Write $U$ for the resulting scaled power. Then $U$ is integral outside $\Sigma$, $\log F_v(Z_v)\le C m$ with fixed $C$, and the geometric gap for $Z_v$ is unchanged by the scalar.

Fix $W_*\ge1$ larger than the length of a tree on $S$. Choose a sufficiently small rational $0<\alpha<1$, then fix one sufficiently large $m$. For a product of the two alternatives at a given $v$, omitting zero products, we have
$$
\begin{array}{ll}
 \text{fraction of }Z_v<\alpha &\Longrightarrow
                   \text{mean log norm}\le-100,\\
 \text{fraction of }Z_v\ge\alpha &\Longrightarrow
                   \text{mean reference price}\le H(U)-100 W_* .
\end{array}                                                       \tag{3}
$$
Indeed $(1-\alpha)(-\eta)+\alpha C<0$ suffices for the first choice, and $H(E_v)\le H(U)+W_*\log 2$ by the ordinary sum bound. The linear geometric gap then suffices for the second. Reference prices here are at the integer offsets, with no spatial rescaling.

## 4. A single separating comparison on three sites

Apply [AP-007.8b](three-retained-sites-for-the-height-comparison.md) with tile $U$, all the nonzero alternatives at all $v\in\Sigma$, and error one. Write $A$ for the three retained vertices, $X_J$ for the hidden grid, $I_J$ for the allowed tile origins, $D_J$ for the product of shared labels and $G_J$ for $D_J$ times the tiles. Put $N=B+H(U)$ with $B$ as in that theorem. Use scale $W(A)$ on the ordinary three-site spectrum and its neighborhood $\mathcal U$ of $H|_A$ given there. In particular every blocked extension above $\mathcal U$ has
$$
                          p(G_J)\ge J(N-1).                         \tag{4}
$$
This is for all sufficiently large $J$.

For a positive integer $b_0$ and a nonzero integral tensor $C$ on $A$, put
$$
                              R=G_J^{b_0}C^J .
$$
A chunk consists of $l$ copies of $R$. At each of the $b_0|I_J|$ tile factors, expand the $l$ copies by $U=E_v+Z_v$, grouping together the terms with the same count $i$ of $Z_v$. Choose one such count at each factor and give the resulting tensor weight $\sum(i-\alpha l)$. Call any separate-site restriction of this tensor to just the three retained sites a closure. We use *one and the same* $v$ within a sequence of chunks.

For every product of closures of total length $L>0$ and nonnegative total weight one has the following upper bounds at ordinary prices on $A$.
$$
\begin{array}{ll}
 p\in\mathcal U &:  JL\big(p(C)+b_0(N-10)\big),\\
 \text{all }p &:  JL\big(p(C)+b_0 M\big),
\end{array}                                                       \tag{5}
$$
where $M>N$ can be chosen independently of $C,b_0,J$. For the first bound choose the ordinary extension in the upper estimate of AP-007.8b. Each type sum costs at most $(W_*/J)l\log 2$ beyond the price of one product, by the scale bound on that tile. Each count uses the same spatial error at its origin, with multiplicity $l$. The mean spatial error per occurrence is at most $1/J$. By the *total* weight condition the second bound of (3) applies to all tile factors taken together. Thus after subtracting the $C$ costs and dividing by $JL b_0$, the upper bound is
$$
             B+1+\frac{|I_J|}{J^2}
                   (H(U)-100W_*+1+W_*\log 2).
$$
This is below $N-10$ for large $J$, since $|I_J|/J^2\to1$. For the second bound of (5), perform the hidden contractions first. Apart from $C$ the remaining boundary log dimensions sum to $O(JL b_0)$ by the shared-label bound, and the price is at most $W(A)$ times that sum. The boundary maps cannot increase it.

**Separation.** Choose continuous functions on the compact ordinary spectrum of $A$ interpolating on a segment from the pair $(N-2,N-5)$ at $H|_A$ to $(-3,M+1)$ off $\mathcal U$. Scaled differences of prices of the form $(p(X)-p(C))/b_0$ are uniformly dense in the continuous real functions. Indeed they separate points, are closed under rational linear combinations, and approximate constants by direct copy counts. Taking direct sums of powers after clearing common denominators approximates maxima uniformly by the soft-maximum formula. Negation gives minima. Apply lattice Stone–Weierstrass. Approximate the two coordinates within $1/4$, put them over a common integer denominator and use a common subtracted tensor by multiplying both numerators by the missing factors. Scale representatives to be integral. Thus there are fixed $X,Y,C,b_0$ such that
$$
     \left(\frac{p(X)-p(C)}{b_0},\ \frac{p(Y)-p(C)}{b_0}\right)
$$
approximates that pair.

It follows for every large $J$ that
$$
                         H(X)>H(Y),\qquad X^J\preceq_b R.           \tag{6}
$$
For the second assertion test at every full blocked point. If the boundary is collapsed the target has price zero. Otherwise normalize on $A$. Use (4) inside $\mathcal U$, and the $C$ factor alone outside it. Then apply §2. By (5) all the indicated nonnegative-weight products of closures are strictly cheaper than $Y^{JL}$ at **every ordinary** three-site point. We have used a universal bound in (4) and only the existence of a suitable extension for (5).

## 5. The part that can be simulated exactly

Fix $J$ as in (6). In $R^n$ at each $v\in\Sigma$, let $F^{(v)}$ be the sum of all terms of negative total weight and $C^{(v)}$ the rest. This split is independent of every grouping into chunks, since only the total number of occurrences of $Z_v$ matters. For sufficiently large $J$,
$$
            R^n=F^{(v)}+C^{(v)},\qquad
                        F_v(F^{(v)})\le e^{-10J^2 n}.               \tag{7}
$$
For the estimate use the first bound of (3), count at most two choices per tile, and add $O(Jn)$ to the log norm from the shared labels and $C$ factors, with $b_0,C$ fixed. The number of tile occurrences is $b_0|I_J| n$. Outside $\Sigma$ the tensor $R$ is integral.

Fix a finite list of chunk closures, in the formats of $X^{Jl}$ for their respective lengths. Any product of them of length $L$ and nonnegative total weight is a sum of at most $C_\tau e^{\tau L}$ exact restrictions of $Y^{JL}$, for any fixed $\tau>0$. Each restriction uses bounded blocks consisting of **whole chunks**, with integral maps in a finite list and an exterior scalar in $K$ of archimedean sizes at most $e^{O(L)}$ and denominator dividing a fixed integer to the power $O(L)$. To prove this, the count vectors of such products form a finitely generated monoid by Gordan's lemma, using rationality of the weights. For each nonzero generator product use the strict ordinary comparison in §4 and §2. Group its repetitions into fixed batches so large that expanding the direct copies costs rate at most $\tau$. The remaining bounded multiplicities cost a constant. Regrouping positions is allowed within the chosen unions of chunks. Only finitely many restrictions are involved for the fixed batch sizes and remainders. Clear their denominators into the scalar. Zero products require no terms.

In particular let an operator be a sum of bounded-chunk products of separate-site maps from $R^n$ to $X^{Jn}$, with lengths in $[d,3d]$ and a finite list of maps. Its exterior scalars may be dyadic as in (2). For each term, the image of $C^{(v)}$ expands into at most
$$
                         (3d+1)^{b_0|I_J|n/d}                       \tag{8}
$$
products of closures of nonnegative total weight. Indeed choose only the counts within each chunk at each tile factor. For fixed $d$ the list of closures is finite. We may choose $d$ so large, after $J$, that (8) costs at most $e^{\tau n}$. The exact simulation above then applies with no changes to any prescribed seeds contained in the chunks.

## 6. One comparison working at every place

We prove $X\preceq_b Y$, contradicting (6). Fix precision $c$, rate $0<\epsilon<1$ and seed bound $b$. Put $\tau=\epsilon/100$. We can use $J$ as large as desired. Put
$$
     h=(c+4)J,\qquad L_X=\log(\text{number of entries of }X^J).
$$
Take $J$ so large that (4)–(7) hold and $h,L_X<J^2/100$. Work in units of $J$ copies, with an arbitrary partition of the $n$ units into seeds of size at most $b$.

From (6) take a comparison
$$
            X^{Jn}=P R^n+G+L
$$
with precision $2h$ and rate $\tau$. The output legs at hidden sites are trivial. If $R$ needs initial denominator clearing by a positive integer $D$, take the comparison from $DR$ and absorb $D^n$ into each exterior scalar of $P$. The scalars still meet (2). The map lists are now fixed.

Apply [AP-007.8a §§3–4](conditional-rounding-of-integral-maps.md#3-rounding-with-a-prescribed-partition) with $d$ also large enough for (8). It gives an integral operator $Q$ with at most $e^{2\tau n}$ products on whole chunks, respecting the seeds. At each infinite place take as the input for the rounding estimate precisely $F^{(v)}$ at the corresponding embedding. Choose one realization such that
$$
       \|\sigma((Q-P)F^{(v)})\|_\infty
          \le e^{(L_X/2+2\tau)n} F_v(F^{(v)})\le e^{-9J^2n}.         \tag{9}
$$
This is where conditional cancellation is needed. The map $Q$ need not be close to $P$ on the whole input, and no small-operator-norm hypothesis at infinity is made. Both $P$ and $Q$ have finite lists of maps on the coarsened chunks.

Set $U'=Q R^n$. This one tensor over $K$ has the following descriptions.

- At finite $v\in\Sigma$, $U'=Q C^{(v)}$ up to an error of maximum norm at most $e^{-10J^2n}$ by integrality and (7). It is integral everywhere outside $\Sigma$.
- At infinite $v$, $U'=P R^n+(Q-P)C^{(v)}$ up to the error in (9).

By §5 both $Q C^{(v)}$ and $(Q-P)C^{(v)}$ in these descriptions can be supplied *exactly* by sums from $Y^{Jn}$, separately for each place. The number of terms in each is at most $e^{5\tau n}$ for large $n$, using (8), the operator counts, and the rate $\tau$ for exact simulation. Their scalars have at most exponential sizes and a common denominator dividing $D_1^{O(n)}$ for a fixed positive integer $D_1$. All maps after the scalar is extracted are integral on bounded blocks respecting the seeds.

**Finite places.** Construct a sum $V$ from $Y^{Jn}$ by taking the union of the finite-place simulations with new scalars. At each finite $v\in\Sigma$, match the scalars from its own simulation within $2^{-2hn}$ in $|\cdot|_v$ and approximate all other scalars by zero to the same precision. Make all scalars integral outside $\Sigma$. To do this, multiply by a common denominator $D_1^{k n}$ for fixed large $k$, and take congruences on numerators modulo the denominator ideal times the required local precision ideals, including the denominator ideal alone outside $\Sigma$. More explicitly, if \(D_n\) is the common denominator and \(e_v=\operatorname{ord}_v(p)\) at a place above \(p\), use the local numerator exponent
\[
  \operatorname{ord}_v(D_n)+
     \left\lceil 2hn\,e_v\log 2/\log p\right\rceil
\]
at a finite place in \(\Sigma\), and \(\operatorname{ord}_v(D_n)\) otherwise. The factor \(e_v\) accounts for the prescribed normalization \(|p|_v=p^{-1}\). The product modulus has norm \(e^{O(n)}\), since \(\Sigma\) is fixed. The Chinese remainder theorem applies, and representatives of archimedean sizes $e^{O(n)}$ are available by reducing integral basis coordinates modulo the integer norm of the modulus ideal. Divide by the common denominator. Since $Y$ and the maps are integral, the maximum norm of the error at the finite places of $\Sigma$ is at most $2^{-2hn}$ without a count loss. Thus
$$
                          G'=U'-V\in 2^{hn}\mathcal O_K^{\rm format}. \tag{10}
$$
Indeed at places above two both bounds give this divisibility, and the other finite places give integrality.

**Infinity.** At every infinite place, (9)–(10) express $P R^n$ as $G'$ plus
$$
                            V-(Q-P)C^{(v)}                          \tag{11}
$$
up to the error (9). Take the union of these simulations, assigning scalar zero at the other infinite places to each place-specific term. Use one independent coordinate per complex conjugate pair, with the conjugate coordinate determined by it. Round the resulting archimedean scalar tuples in the lattice $2^{-a n}\mathcal O_K$. The scalar errors are at most $O_K(2^{-a n})$. The counts, dimensions and entry sizes of the integral terms are at most exponential in $n$ by the fixed lists. Choose a fixed integer $a$ so large that the total rounding error is at most $2^{-2hn}$. This rounding is done *after* fixing (10), and so does not change $G'$.

We obtain (2) in power units with divisible error $G+G'$, small error bounded by $2^{-hn}$ for large $n$, and rate at most $6\tau$. All constants are uniform over the allowed seeds. For completeness, on an arbitrary number of original copies, batch seeds of the same size in groups of $J$. Align their first positions as one unit, their second positions as another, and so on. Use the entire batch as one seed of at most $b$ units. The leftover positions are bounded in number in terms of $J,b$. Tensor the comparison with the integral target on those positions, supplying it exactly by a bounded sum of restrictions from the leftover $Y$ powers: extract one nonzero entry and insert each desired coordinate tensor, with the resulting scalars rounded last. This keeps every seed whole. The slack in $h$ absorbs the bounded losses in precision and the rate is below $\epsilon$. This proves $X\preceq_bY$ and hence the theorem.

**Status.** Paper proof. The result gives simultaneous obstruction to (1). A separate selection argument is needed to obtain actual local prices. The initial geometric existence input in §2 has not been removed.

**Provenance and audit.** [Persistent's original proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3ba959ab2cce5121482a168b754d72f560959ade/research/foundations-rebuild/a-three-site-height-obstruction-over-the-base-field.md). The audit checked the total rather than chunkwise sign cutoff, the retained-seed batching, the exact arithmetic signs and the normalized ramified CRT exponents. The arithmetic rounding is applied only to the already-small placewise residual. This proves an obstruction, not local price existence.
