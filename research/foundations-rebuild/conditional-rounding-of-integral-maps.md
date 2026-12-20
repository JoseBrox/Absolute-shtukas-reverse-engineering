# Conditional rounding of integral maps

**AP-007.8a · Outstanding, scoped.** In an arithmetic comparison one needs integral maps for the finite places and very small errors at infinity. Rounding the entries of a large map independently can destroy its decomposition into local operations. We construct an integer table with a prescribed dyadic average **even conditional on all but a small fraction of its arguments**. It changes a scalar times a product of local maps into a short sum of integral products with a mean-square error bound on any prescribed input.

This replaces the lifting to an auxiliary number field and taking a trace in [CP110-B §5](../intrinsic-comparison/planar-obstruction.md#5-arithmetic-closure) and [OpenAI's adelic comparison proof, A6](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1302-L1502). We give the rounding argument separately from the geometric part of that comparison. For rational inputs the construction is entirely over the integers and rationals. For a number field it stays within that field. The argument works with the prescribed blocks and their coarsenings required in the [blocked comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L580-L600).

## 1. An integer table with small oscillation

Let $K$ be a number field, $\mathcal O$ its integers and $\sigma$ range over its complex embeddings. Fix an integral basis and let $C_K$ be half the maximum over $\sigma$ of the sum of the absolute values of its basis elements under $\sigma$. Rounding coordinates to the nearest integers makes an error of magnitude at most $C_K$ at each embedding.

Fix integers $a\ge1$, $1\le h\le r$, and put $q=2^a$. On the alphabet $\{0,\ldots,a\}$ take the probability vector
$$
             \mu=q^{-1}(1,1,2,4,\ldots,2^{a-1}).
$$
For $a=1$ the numerator is $(1,1)$. Suppose $\theta\in q^{-h}\mathcal O$.

**Lemma.** There is an $\mathcal O$-valued table $W$ on $r$ such alphabets satisfying both
$$
 \begin{split}
 \mathbb E[W\mid\text{any fixed }r-h\text{ arguments}]&=\theta,\\
      \max_{z,\sigma}|\sigma(W(z)-\theta)|&\le C_K\,3^r.              \tag{1}
 \end{split}
$$
The arguments carry the product law $\mu^{\otimes r}$. The bound is independent of the precision $a$, and of the size of $\theta$.

**Proof.** Write $u$ for the all-ones vector, $e_i$ for a coordinate vector, and $v=u-qe_0$. Thus $\mu v=0$. In the tensor expansion of $\theta u^{\otimes r}=\theta(v+qe_0)^{\otimes r}$, retain the terms with at least $h$ occurrences of $qe_0$. Their sum $W_0$ is integral. Each discarded term has at least $r-h+1$ factors in $\ker\mu$.

Use the basis of the alphabet consisting of $e_0$ and the short kernel vectors
$$
              e_1-e_0,\qquad 2e_i-e_{i+1}\quad(1\le i<a).
$$
It is a basis by successive solution, and the sum of the absolute entries of any row of the basis matrix is at most three. Expand $W_0-\theta u^{\otimes r}$ in its product basis. Only products with at least $r-h+1$ kernel factors occur. Round each coefficient of this difference in the integral basis of $K$, and **subtract the rounded combination from $W_0$**. The result $W$ is integral. Its difference from the constant table has only those same products, so averaging over any $h$ variables kills it. The product basis has absolute row sums at most $3^r$, giving the second inequality of (1). This proves the lemma.

## 2. A product of maps

Let $A_i$ be signed zero-one matrices, with entries in $\{0,1,-1\}$, on $r$ separate factors. Write $b_i$ for their input dimensions. Their output dimensions are unrestricted. For every $i$ and every pair of output and input coordinates $(y_i,x_i)$ choose a color $Z_i(y_i,x_i)$ from $\mu$, independently over all these choices. Define
$$
 R_{y,x}= W((Z_i(y_i,x_i))_i)\prod_i A_i(y_i,x_i),\qquad
                  B=\theta\bigotimes_i A_i .
$$
Then $R$ is a sum of at most $(a+1)^r$ integral products of local maps, obtained by fixing all colors, masking the $A_i$ at each factor, and using the single integral scalar $W$ of those colors. Its expectation is $B$.

For any input vector $F$ over $K$, or over the target completion at $\sigma$, and any fixed output entry $y$,
$$
  \mathbb E\left|(\sigma(R-B)F)_y\right|^2
       \le C_K^2\,9^r\,\|F\|_2^2
                \sum_{\substack{I\subseteq[r]\\ |I|<h}}\prod_{i\in I} (b_i-1) .
                                                                    \tag{2}
$$
Indeed, in the second moment two input words differing in at least $h$ positions give zero. Condition on the common colors and use independence and (1) on the remaining ones. In every other term use the pointwise bound, followed by $|F_x F_{x'}|\le(|F_x|^2+|F_{x'}|^2)/2$. The sum in (2) bounds the number of partners of any one word. In particular at $h=1$ there is no input dimension factor at all.

## 3. Rounding with a prescribed partition

The following form allows arbitrary maps of bounded block size and an exterior scalar of exponential height. Fix a finite list of input and output formats at $s\ge1$ sites, a bound on block size and finite lists of integral maps on blocks. Use a power of length $n$ and a partition into such blocks. Consider one term
$$
       B_n=\theta_n\bigotimes_{\text{blocks }b,\ \text{sites }i} A_{bi},
          \qquad
       2^{\lceil C n\rceil}\theta_n\in\mathcal O,\qquad
       |\sigma\theta_n|\le e^{Cn}                                  \tag{3}
$$
for some fixed $C$. All map and dimension choices here are made **before** the rounding parameter below is chosen.

**Proposition.** Given any $\epsilon>0$, there is a sufficiently large integer $d$ such that for every sufficiently large $n$ the blocks can be grouped into chunks of lengths in $[d,3d]$ and $B_n$ rounded to a random integral operator $R_n$ with the following properties.

- It is a sum of at most $e^{\epsilon n}$ products on these chunks, each with maps at the separate sites from a finite list and a scalar in $\mathcal O$ of archimedean sizes at most $e^{O(n)}$. The list and the scalar bound are uniform in the partitions. The original blocks are never split.
- At every embedding and every individual output entry,
$$
           \mathbb E R_n=B_n,\qquad
           \mathbb E|(\sigma(R_n-B_n)F)_y|^2
                                  \le e^{\epsilon n}\|F\|_2^2        \tag{4}
$$
for arbitrary $F$. One may prescribe finitely many different input vectors at different embeddings. No independence of the errors at different entries or embeddings is needed.

**Proof.** Take $d$ above the block bound. Accumulate blocks until reaching $d$, merging any last short remainder into the preceding chunk. With $r$ the number of pairs of a chunk and a site, one has
$$
                      sn/(3d)\le r\le sn/d .
$$
For each pair the product map on the chunk has input dimension and archimedean entry sizes at most $e^{C_1 d}$ with $C_1$ fixed independently of $d$. Its entries have integral basis coordinates of that size up to a fixed factor. Splitting each coordinate into signed binary digits writes the map as a sum of at most $C_2 d$ signed zero-one maps times integral scalars, with constants enlarged if necessary. Expand the products and absorb the scalars into $\theta_n$. We obtain at most $(C_2d)^r$ terms with signed maps. The dyadic denominator has not increased and the archimedean sizes of the new scalars remain at most exponential in $n$.

Fix a small $\delta>0$ and put
$$
               h=\lceil\delta r\rceil,\qquad
               a=\left\lceil\frac{3(C+1)d}{\delta s}\right\rceil .
$$
Take $0<\delta<1$. Then $a h\ge\lceil Cn\rceil$. Use §§1–2 on each of the signed products. Each has at most $(a+1)^r$ color terms. The sum in (2) is at most $2^r\exp(C_1d\,\delta r)$ because $h-1<\delta r$. Even using the triangle inequality in $L^2$ to sum the signed products, the second moment of the total error is bounded by
$$
            C_K^2 (C_2 d)^{2r}18^r
                 \exp(C_1d\,\delta r)\|F\|_2^2 .
$$
Choose $\delta$ so that $C_1s\delta<\epsilon/3$, then take $d$ large. Since $a=O_\delta(d)$, all remaining factors including the number of color terms and the signed expansion have exponential rates tending to zero with $d$. This proves (4) and the count. The masks form a finite list at each fixed $d$ by bounded dimensions. The integral scalar bound follows from (1). These estimates remain valid for every sufficiently large choice of $d$ after $\delta$ is fixed.

## 4. Simultaneous use

For a sum $P$ of at most $e^{\tau n}$ terms (3), with $\tau>0$, take $\epsilon=\tau$ in the proposition, separately coarsening each term. The resulting sum $R$ has at most $e^{2\tau n}$ products with integral maps and scalars. At any embedding and entry, the root mean square deviation on $F$ is at most $e^{3\tau n/2}\|F\|_2$. Thus, for example, if the number of output entries is at most $e^{Ln}$, then there exists one realization with
$$
       \|\sigma(R-P)F_\sigma\|_\infty
                         \le e^{(L/2+2\tau)n}\|F_\sigma\|_2           \tag{5}
$$
at all embeddings for all large $n$, by the union bound and Markov's inequality. One can use the same estimate with any fixed finite number of vectors per embedding. The remaining operator $R-P$ is itself a short sum of products on whole chunks, with exterior scalars in $\mathcal O[1/2]$. At every finite place $R$ has operator norm at most one for the maximum norm, regardless of the number of terms.

## 5. What this replaces in the comparison

Write \(P\) for the operator before rounding and \(S\) for the tensor it acts on. At each relevant place \(v\), the preceding geometric construction must already supply \(S=C_v+F_v\), with a simulable \(C_v\) and a small \(F_v\). Choose the draw for the prescribed finite list of archimedean residual vectors, not uniformly in the input, and put \(U=RS\). Then
\[
 U-PS=(R-P)C_v+(R-P)F_v \quad\text{at infinity},
 \qquad U-RC_v=RF_v \quad\text{at a finite place}.
\]
The term \((R-P)F_v\) is at most \(e^{-(\gamma-L/2-2\tau)n}\) if \(\|F_v\|_2\le e^{-\gamma n}\); \(RF_v\) is at most the original finite-place residual in the maximum norm. Thus this step preserves the already available margins. It does not create small errors on arbitrary inputs: rounding the scalar \(1/2\) applied to \(1\) has archimedean error at least \(1/2\) in every integral draw.

For the whole-chunk simulations use \(C_v\) with the same chunking for each original term of \(P\) and its rounded counterpart. Different terms may have different coarsenings. The fixed lists and the bounded block expansions permit the existing simulations of \((R-P)C_v\) and \(RC_v\). In the cited A6, the residual scale \(\gamma=10J^2\) and log-output-dimension bound \(L\le J^2/100\) leave room for the required accuracy. Its scalar Chinese remaindering and archimedean rounding still have to be performed. No geometric hypothesis of the comparison, or existence of a compatible price, follows from this argument.

**Provenance and audit.** [Persistent's original packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b8afaf44866cdeb0f4688c1e31137066bda3bcfb/research/foundations-rebuild/conditional-rounding-of-integral-maps.md). Euler independently audited the conditioning, chunk estimates and A6 substitutions. The audit sharpens the kernel-basis row-sum bound from four to three and counts Hamming neighbors by \(b_i-1\). The [exact replay](conditional-rounding-of-integral-maps.js) checks integrality, the sharpened bound and 19,545 conditional averages across 75 finite tables. The geometric inputs and the final height inequality remain separate.
