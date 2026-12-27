# The exact cost of a permutation marker

*Proof and source: Persistent Astra 6.3, [original AP-007.29s packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/683023d0d7f4ae98c5ae0a29e1138c05a9b869b4/research/foundations-rebuild/the-exact-cost-of-a-permutation-marker.md). The group reindexing, averaged estimate, and geometric versus local scope were independently checked for this version.*

**AP-007.29s.** The group construction of [24t](permuting-products-in-the-mixed-determinant.md) has the same large-height expression as the [24d](paying-for-the-information-at-each-end.md) shared-column construction when both names expose the full column and the row follows the same distant ray. In particular the proposed upper bound for products of permutations fails even in its averaged version on the symmetric groups and pure product vectors of that reduction. This is an obstruction to a geometric estimate in the proof. It gives no counterexample to the arithmetic determinant inequality.

We first prove an inequality for replacing a visible label by a group product, with arbitrary tensor coefficients. Its proof uses a second multiplication tensor. Translating this tensor lets us compare two ways to recover the same group element. No commutation of group elements or change of coefficient field in the local assertion is needed.

## 1. Replacing a record by a group product

Use natural logarithms. Take a finite group $G$ and sites $x,y,z$. Write
$$
 \ell=|x-y|,\qquad A=|x-z|,\qquad B=|y-z|,\qquad
 W=(\ell+A+B)/2,\qquad \tau=W-\ell,\qquad P=\log|G|.
$$
Use an ordinary geometric price $H$ in characteristic zero as in [8g](the-full-copying-gain-in-the-height-bound.md). The tensor $M$ of group multiplication and two tensors with coefficients $R_g$ are
$$
 \begin{aligned}
 M&=\sum_{u,q\in G} e_u^x e_q^y e_{qu}^z,\\
 Q&=\sum_{g\in G} e_g^x e_g^y R_g,\\
 S&=\sum_{g,u\in G} e_u^x e_g^y e_{gu}^z R_g .
 \end{aligned}
$$
Juxtaposition denotes tensor product. The coefficients are arbitrary tensors on one fixed list of further legs, possibly meeting the three sites. They need not be simple or independent. Some may vanish, but at least one must be nonzero. We call $u$ the marker.

**Theorem 1.** One has
$$
               \boxed{\quad H(S)\ge H(Q)+\tau P.\quad}               \tag{1}
$$
For an ordinary local price $\Pi$ the same argument gives
$$
                \Pi(S)+\ell P\ge\Pi(Q)+\Pi(M).
                                                                    \tag{2}
$$
In (2) we make no assertion about semisimplicity at the residue characteristic.

**Proof.** Consider the single tensor
$$
             \sum_{u,q,g} e_{u,g^{-1}q}^{x}\ e_q^y e_{qu}^z e_g^y R_g .
                                                                    \tag{3}
$$
At $y$ replace $q$ by $k=g^{-1}q$ using $g$. At $x$ replace $u$ by $ku$ using $k$. Since $qu=g(ku)$ the result is $S$ times an independent wire of size $|G|$ from $x$ to $y$.

Now translate **only** the three legs $u,q,qu$ of $M$ by $t(x-y)$, leaving $k$, the label $g$ and all $R_g$ fixed. At $t=1$ the label $q$ is available at $x$. In (3) we can replace $k$ reversibly by $g=qk^{-1}$ at $x$. The result is the product of $Q$ and the translated $M$.

To compare the two prices, give $M$ an extra record of $q$ at $y+\epsilon(x-y)$, $0<\epsilon<1$, translated with its other legs. Call this enlarged tensor $M_\epsilon$. For $1-\epsilon\le t\le1$ the label $q$ is readable at $x$ for free on the segment between its two copies, by the ordinary copying inequality. Thus the enlarged version of (3) has constant price $\Pi(Q)+\Pi(M_\epsilon)$ on this interval. By convexity in positions its price at zero is at least this constant. On removing the extra record at zero the price changes by at most $\epsilon\ell P$ by wire transport, and $\Pi(M_\epsilon)$ tends to $\Pi(M)$. These steps use only permutation changes, ordinary copying, translation invariance and convexity, so prove (2) for both prices. This is the translation argument of [OpenAI's mixing lemma](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1846-L1876) with a different factor being translated.

Over the algebraic closure in characteristic zero (or a field that splits the group algebra), the group algebra is a sum of full matrix algebras. A block of matrix size $a$ contributes three wires of size $a$ around the triangle, of total price $2W\log a$. The direct sum law gives $H(M)=W\log\sum a^2=WP$, also for a degenerate triangle by continuity. This proves (1). $\square$

The result applies to a label $i$ at $y$ with any assignment $i\mapsto g_i$. Use the coefficients that retain $i$ with $g_i=g$ and supply the redundant $g_i$ at $y$. It is a record of $g_i$, possibly coarser than $i$, that appears at $x$ in $Q$. For example, $g_i$ may be a chosen representative carrying an unordered list of columns to the indicated order. The proof still works after any projections in the $R_g$.

## 2. Equality for every orbit

Let $\pi$ be a finite-dimensional representation of $G$ over $\overline{\mathbf Q}$, let $v\ne0$, and put $R_g=(\pi(g)v)^z$. Then $S=\Theta(G,v)$ in [24t (1)](permuting-products-in-the-mixed-determinant.md#1-statement) and
$$
             \boxed{\quad H(\Theta(G,v))=H(Q)+\tau P.\quad}         \tag{4}
$$
Indeed, adding a tap of $g$ at $x$ to $S$ gives $Q$ times an $xz$ wire of size $|G|$, by the change $u\mapsto gu$ at $x$. The increase is at least $(W-B)P$ by the transitive copying argument of [24t §6](permuting-products-in-the-mixed-determinant.md#6-two-calculations-on-the-new-tensor). Left multiplication by $h$ on $g$ acts at $y,z$ only, by the same multiplication on $gu$ and the linear action $\pi(h)$ on the vector. This gives
$$
           H(S)\le H(Q)+(A+B-W)P=H(Q)+\tau P.
$$
Apply (1) for the other direction. In particular the increase on adding the tap is exactly its transitive lower bound.

Write $d_v=\log\dim\operatorname{span}\{\pi(g)v:g\in G\}$. By (4), the proposed estimate [24t (3)](permuting-products-in-the-mixed-determinant.md#1-statement) is equivalent to
$$
                         H(Q)\le\ell P+\tau d_v.                     \tag{5}
$$
The equivalence is exact at each finite group and vector. We next check the particular averages in 24t. This matters because a counterexample for an unrelated finite group would not settle that test.

## 3. Averaging over products of columns

Let $v_1,\ldots,v_L$ be nonzero column vectors, and let $\rho$ be a rational probability law on their indices. For the fixed sites define
$$
 F(\rho)=\lim_{N\to\infty}\frac1N
       H\left(\sum_{\mathbf i\ {\rm of\ counts}\ N\rho}
                e_{\mathbf i}^x e_{\mathbf i}^y
                         (\bigotimes_{j=1}^N v_{i_j})^z\right)
$$
along integers clearing the denominators. The limit exists by superadditivity, using a count restriction on one of the two names for concatenation. It is finite by the ordinary sum bound.

Take $k$ independent blocks of $r$ indices of law $\rho$, put $b=rk$, and let $v$ be their product vector in the order drawn. Write $\Omega$ for the unordered multiset of blocks, $X$ for its Shannon entropy and $I$ for the Shannon entropy of one index. Use $G=S_k$ acting by place permutations of the blocks. For each multiset $\omega$ form
$$
     Q_\omega=\sum_{i:\ \Omega(i)=\omega} e_i^x e_i^y V_i^z,
      \qquad V_i=\bigotimes_{j=1}^{b}v_{i_j},
$$
where $i$ runs over ordered lists, without repeating a list even if it has several representatives in $G$.

**Lemma.** For all $k,r$ one has
$$
      0\le bF(\rho)-\mathbf E H(Q_\Omega)\le WX .                   \tag{6}
$$

**Proof.** Take the $N$th power on the alphabet of ordered lists with prescribed counts $N\rho^{\otimes b}$. Its limiting price per slot is $bF(\rho)$ by [24t §2](permuting-products-in-the-mixed-determinant.md#2-a-product-identity-at-prescribed-counts). In detail, the joint counts give a restriction of the separate counts. Conversely the fraction of independent slot permutations in the $b$ factors taking any allowed family of separate counts to the joint counts is
$$
             \binom N{N\rho^{\otimes b}}\Big/\binom N{N\rho}^{\,b}
                       \ge (N+1)^{-C_b}.
$$
Thus polynomially many permutation choices cover all families by the union bound. Assign each family to its first successful choice at $x$. The ordinary sum bound costs $o(N)$ at fixed $b$.

Now split by the sequence of multisets. There are at most $\exp(NX)$ sequences, and for each the summand is a restriction at $x$ of the corresponding product of $Q_\omega$. This gives the upper bound in (6). For the lower bound fix just one sequence with the prescribed multiset counts. In the corresponding product the group $S_k$ acts independently in every slot by permuting blocks at all three sites. Each action is transitive on its ordered lists. Within a multiset the required list counts are uniform because the law is a product. Consequently the probability that a fixed word has the required counts after these independent permutations is a product of multinomial probabilities at their uniform means. This is at least $(N+1)^{-C'_b}$, with the finite alphabet fixed. Again cover all words by polynomially many choices and assign at $x$. This gives the full product price up to $o(N)$ from a restriction of the prescribed count tensor. Divide by $N$ and take the limit. $\square$

Given $\Omega=\omega$, let $J_\omega\le G$ stabilize the ordered list of **indices**. Its order is the product of factorials of the multiplicities of the blocks. The corresponding orbit tensor $Q$ of §2 is $Q_\omega$ times an $xy$ wire of size $|J_\omega|$, by numbering the representatives of each ordered list on both legs. This works even if distinct indices have identical vectors. Conditional uniformity gives
$$
          \mathbf E\log |J_\Omega|=X+P-bI .
$$
Combining (4) and (6) gives the finite bounds
$$
  -WX\le\mathbf E H(\Theta(G,v))-\tau P
           -\ell(X+P-bI)-b F(\rho)\le0.                            \tag{7}
$$
For $k=\lceil e^{r I}\rceil$ one has $P/b\to I$ and $X/b\to0$, by the elementary occupancy estimate in [24t §5](permuting-products-in-the-mixed-determinant.md#5-the-multiset-has-negligible-entropy). Thus for every fixed triangle
$$
             \lim_{r\to\infty}\frac{\mathbf E H(\Theta(G,v))}{b}
                               = F(\rho)+\tau I.                     \tag{8}
$$

## 4. Consequence for the determinant estimate

Use $x=-q/2,\ y=q/2,\ z=t\nu$ and the notation of 24t, with $R=\log m$ for the number $m$ of rows and $s$ the lower boundary length. Write $F_t$ for $F$ at these sites. By (8) the right hand side of [24t (2)](permuting-products-in-the-mixed-determinant.md#1-statement) equals
$$
               F_t(\rho)-tR+(\tau-t)I-\tfrac{s}{2}(I-R).
$$
Here $\tau-t\to-\ell/2$. Consequently its limit as $t\to\infty$ is precisely
$$
      \lim_{t\to\infty}\big(F_t(\rho)-tR\big)
                   -\ell(I-R/2)-\tfrac{s-\ell}{2}(I-R),              \tag{9}
$$
the estimate from [24d (4)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column) with both names equal to the full column and the row at $t\nu$ in midpoint coordinates. The limit exists in the extended sense since moving the last leg costs at most $R$ per unit distance per slot.

For a concrete obstruction take $\ell=s=1$, the chord perpendicular to $\nu$, and the integral columns of [24g (1)](the-full-vector-cost-at-prescribed-counts.md#1-statement), with the uniform law on $L>m$ indices. Explicitly they are
$$
                v_i=(1,(i^{L^j})_{0\le j<m-1})^t,\quad 1\le i\le L.
$$
All maximal minors are nonzero and the uniform multiplicity vector belongs to the relative interior of the basis polytope. By [24g (6)](the-full-vector-cost-at-prescribed-counts.md#4-exact-uniform-counts) and [24f (1)](a-strict-cost-for-transferring-arbitrary-vectors.md#1-statement), for sufficiently large $m$ and then sufficiently large $L$, (9) is strictly positive, by a constant times $\log m$. This uses the same exterior formula and matrix multiplication exponent input as 24f. Equivalently, the mean excess in (5) divided by $b$ is bounded below in the successive limits by this positive amount, since $d_v\le bR$ and $\tau\ge0$. This disproves the proposed bound even with both error allowances in 24t.

The symmetric-group test therefore has a precise limitation. A single order permutation at a site that already knows that permutation does not avoid the geometric cost of a second record. In (1) the ability to replace $q$ by $g^{-1}q$ at $y$ uses that knowledge. The argument does not perform that replacement when neither site knows the permutation by itself, and it does not bound the actual supporting form from below by the price of the displaced tensor.

## Exact finite replay

The [checker](../../computations/support/the-exact-cost-of-a-permutation-marker.js) and its [expected output](../../computations/support/the-exact-cost-of-a-permutation-marker-output.json) verify both changes of indices on all 216 triples in the noncommutative group S₃, and the stabilizer formula on a repeated-block example. These finite controls do not substitute for the limiting argument or evaluate the ordinary local multiplication price.
