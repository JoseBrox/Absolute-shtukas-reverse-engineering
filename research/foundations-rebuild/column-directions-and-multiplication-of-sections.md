# Column directions and multiplication of sections

**AP-007.22k.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ae0c66dc9661856e56c5bdc98b1cd39718642b23/research/foundations-rebuild/column-directions-and-multiplication-of-sections.md)); independently reviewed and clarified by Euler’s team. The sharp cost of sending vectors from an irreducible projective variety has an intrinsic description by multiplication in its homogeneous coordinate ring. One can use the generated homogeneous coordinate-ring pieces in **any** two consecutive degrees. These need not be all global sections in those degrees. The error is controlled by the ratio of their dimensions. At a distant site this gives a determinant estimate in terms of just the growth of a product of two linear series. For columns on a rational normal curve the error per row in the two-ended comparison is at most
$$
                         \ell(\log\log m+O(1))
$$
as the row rank $m$ grows. For unrestricted columns we obtain a strict improvement of the universal $\ell\log(m)/2$ term at every fixed rank $m>1$ and $\ell>0$. We also give a concavity test at rank two.

## 1. The transfer and the coordinate ring

Use the geometric price and the transfer $T\mapsto T[v]$ of [22j §1](the-cost-of-sending-a-column-vector.md#1-universal-vector-cost). Two sites $a,b$ share an index $i$. Keeping this index, one appends the vector $v_i$ at $z$. Work over $\overline{\mathbf Q}$, and write $d=|a-b|$. Let $X\subset\mathbf P^{m-1}$ be nondegenerate, reduced and irreducible. Define $c_X$ as in 22j, restricting the nonzero vector directions to $X$. Write $V$ for the space of linear forms on $X$, of dimension $m$. Let $U$ be a nonzero finite-dimensional linear series in any degree of the homogeneous coordinate ring. Put
$$
          W=V U,\qquad P=\log\dim U,\qquad Q=\log\dim W .
$$
Here products denote the span of products. Consider the multiplication tensor
$$
             M_U\in U^*\otimes W\otimes V^*,
             \qquad (u,f)\longmapsto fu
$$
at $a,b,z$, in this order.

**Theorem.** For every such $U$,
$$
       \boxed{\quad H(M_U)-d Q\ \le\ c_X(a,b;z)
                       \le\ H(M_U)-d P .\quad}                        \tag{1}
$$
In particular for $U=V^n$, $n\to\infty$, either expression converges to $c_X$, with uniform error at most $d\log(\dim V^{n+1}/\dim V^n)$. This ratio tends to one by the Hilbert polynomial, including the case of a point. Both the supremum of the left sides and the infimum of the right sides over $U$ therefore equal $c_X$. The transfer can be tested using only three sites and $\dim W$ evaluations for the lower estimate in (1).

**Proof.** Choose $\dim W$ points where the evaluations on $W$ form a basis of $W^*$, with scalar trivializations. This is possible since evaluation on all points separates sections. In this basis the multiplication is
$$
                 \sum_x \mathrm{ev}_{U,x}^a\otimes e_x^b
                                   \otimes \mathrm{ev}_{V,x}^z .
$$
It is a restriction of a shared index of size $\dim W$ with its column vector appended. This proves the first inequality and also gives
$$
                  H(M_U)\le W_{\rm geom}(\{a,b,z\}) Q,               \tag{2}
$$
where $W_{\rm geom}$ is half perimeter.

For the other direction we first take smooth points $x_i$ of $X$. Choose a linear form nonzero there and use its powers to trivialize all degrees simultaneously. After rescaling at $a$ the vectors are evaluations in this trivialization. For each $i$ use the decreasing filtrations by order of vanishing at $x_i$ on $U$ and $W$, with the dual of an adapted basis on the $U^*$ leg. Their intersection over all orders is zero, by separation of the local ring in the maximal ideal topology and irreducibility. They terminate in finite order by finite dimensionality. The chosen linear form identifies $U$ with a subspace of $W$ with the induced filtration. On associated gradeds the family of maps $u\mapsto fu$ is just
$$
             f(x_i)\,\operatorname{gr}(\iota),
                 \qquad \iota:U\hookrightarrow W
$$
for the inclusion just described. Indeed $f-f(x_i)$ in this chart raises the order by at least one.

In $T\otimes M_U$ choose bases adapted to these filtrations and inclusion, separately at each shared label $i$. Use weights minus the vanishing order at $a$ and plus the order at $b$. There are no negative total weights. At weight zero the tensor is $T[v]$ times an independent shared label of size $\dim U$ at $a,b$, since the graded inclusions may all be identified with the same coordinate inclusion. This is a degeneration, so the upper estimate follows as in [22j §2](the-cost-of-sending-a-column-vector.md#2-a-filtration-at-each-input). Zero vectors are handled by deleting the corresponding terms before the construction.

For clarity, the bound extends to all points. In fixed finite format, a uniform geometric upper bound on a set of tensors holds on its Zariski closure. Indeed the $r$-th power of any limit tensor lies in the span of the $r$-th powers of the set, by testing linear forms on that span. Its dimension is bounded by the dimension of a symmetric power of a fixed vector space, polynomial in $r$. The sum bound thus costs $O(\log(r+1))$, and division by $r$ proves the assertion. Apply this to the product of the affine cones with $T$ fixed and use density of the smooth directions. This proves (1).

The argument also works with $U$ any space of rational functions and $V$ read in one projective chart. One may clear all denominators into a single degree without changing either product dimension or the multiplication tensor.

## 2. A determinant bound from the product dimensions

Write $q=q_+-q_-$, $\ell=|q|$, and $s$ for the lower length from [22i §1](a-bound-independent-of-the-number-of-columns.md#1-statement). Let $\nu$ point up toward the hub, $R=\log m$, $I=H_{\rm Sh}(a/m)$, where now $a$ denotes the multiplicities. Set
$$
 \sigma_X=\lim_{t\to\infty}
      \left(c_X(-q/2,q/2;t\nu)-(t-\ell/2)R\right).
$$
The limit exists by transport, and is nonnegative since $X$ contains $m$ linearly independent directions. Both (1) and the limiting prescription make sense with $\ell=0$.

**Theorem.** Suppose the nonzero columns of the rational matrix $B$ give points of $X$. In the simultaneous comparison [22i (2)](a-bound-independent-of-the-number-of-columns.md#1-statement), including the version for every subgradient, one may take as correction per row
$$
                 \sigma_X-\tfrac12(I-R)(s-\ell).
$$
For any one of the spaces $U$ in §1,
$$
 \begin{split}
 \sigma_X
   &\le \tfrac{\ell}{2}(R+Q-2P)+\tfrac12\Phi_K(Q,R)\\
   &\le \ell\left(Q-P+\tfrac12(R-Q+\sqrt{Q^2-R^2})\right).
 \end{split}                                                         \tag{3}
$$
This can be combined by minimum with all the estimates of 22i and 22j, and applied also to the complementary matrix. The prime sets, sizes of shifts, changes of frames and numbers of columns are unrestricted as in those results.

**Proof.** The proof of [22j (6)](the-cost-of-sending-a-column-vector.md#3-the-test-at-a-distant-site) uses only the actual column directions in each slot of the displacement calculation. The transfer still allows arbitrary additional registers. Under an invertible row change the directions belong to the corresponding transform of $X$, which has the identical cost by changing the basis at $z$. Thus the row optimization of [22h §5](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality) applies without change. This gives the stated correction.

From any $z$ one can move the vector to $t\nu$ at cost at most $|t\nu-z|R$. By (1) and (2) we obtain
$$
 \sigma_X\le
      \tfrac{\ell}{2}(R+Q-2P)+
      \tfrac12\inf_z \left(
       Q(|z-q/2|+|z+q/2|)-2R\,z\cdot\nu\right).
$$
Here $Q\ge R$, since multiplication by a fixed nonzero $u$ is injective on $V$. The infimum is $\Phi_K(Q,R)$ by the two-segment minimization in [22i §3](a-bound-independent-of-the-number-of-columns.md#3-optimizing-the-displacement). It is at most $\ell\sqrt{Q^2-R^2}$, either by that formula or by taking $z$ parallel to $\nu$ and using the quadratic mean to bound the sum of distances. This proves (3).

## 3. Consequences

* **Arbitrary directions.** Use $X=\mathbf P^{m-1}$, $U=V^{p-1}$, $p\ge1$. Then
$$
          Q=\log\binom{p+m-1}{m-1},\qquad Q-P=\log(1+(m-1)/p).
$$
For $m>1$ the last bound in (3) divided by $\ell>0$ is
$$
   \tfrac12 R + \log(1+(m-1)/p)
                  -\frac{R^2}{2(Q+\sqrt{Q^2-R^2})}.                 \tag{4}
$$
This is strictly below $R/2$ for all sufficiently large $p$ at each fixed $m$. The positive error is $O_m(1/p)$, the subtracted term at least $R^2/(4Q)$ with $Q=O_m(\log p)$. For instance at rank two, $p=252$ gives a bound below $0.329$.

* **Small product space.** If $\log\dim V^2=R+o(R)$ in a sequence with $m\to\infty$, use $U=V$ to get $\sigma_X=o(R)$ uniformly for $\ell\le1$. In particular $\dim V^2=O(m)$ gives $O(\sqrt R)$. This test can use any irreducible variety containing the directions. Relations which hold only on a finite sample cannot simply be counted as equations of such a variety.

* **Veronese embeddings.** Let $V$ consist of all degree $D\ge1$ forms in $k+1$ variables, so $m=\binom{D+k}{k}$. This includes the rational normal curve with $k=1$ and $D=m-1$. Use as $U$ all degree $p$ forms in the same variables, trivialized in one chart. Take $p=\lceil Dk/R\rceil$ for $k\ge1$. Products span all degree $D+p$ forms. Thus
$$
  Q-P\le k\log(1+R/k),\qquad Q-R\le kp/D\le k^2/R+k/D.
$$
Counting the exponents in one affine chart gives $R\le k\log(1+D)\le kD$, so $Q-R\le2k^2/R$. Using
$\sqrt{Q^2-R^2}-(Q-R)\le\sqrt{2R(Q-R)}$ gives
$$
              \sigma_X\le
                 \ell\big(k\log(1+R/k)+k\big).          \tag{5}
$$
This is sublinear in $R$ whenever $k=o(R)$ and $\ell\le1$. At $k=1$ it gives the claimed $\log\log m$ estimate. Arbitrary projective transforms of the embeddings work, and the columns need only lie on their images.

## 4. A concave sequence for the binary pencil

This section also applies to the whole rational normal curve of arbitrary degree. Fix $m\ge2$ and let $X$ be this curve. Take $\ell>0$, with sites $-q/2,q/2,t\nu$. Let $C_p$ be multiplication by a binary form of degree $m-1$ on binary forms of degree $p-1$ for $p\ge1$, with the convention of §1. Define
$$
     A_p=\lim_{t\to\infty}
                \exp\big((H(C_p)-tR)/\ell\big),\quad A_0=0,
     \qquad \lambda=\exp(\sigma_X/\ell-R/2).
$$
These limits exist by transport and (1). In fact
$$
         \lambda p\le A_p\le\lambda(p+m-1),\qquad
         2A_p\ge A_{p-1}+A_{p+1}\quad (p\ge1).                      \tag{6}
$$
In particular
$$
       \boxed{\quad A_{p+1}-A_p\ \downarrow\ \lambda,\qquad
                          A_p/p\ \downarrow\ \lambda .\quad}        \tag{7}
$$
At $m=2$, $X$ is the entire projective line and $C_p$ is exactly the two-step box in 22j. Thus the vanishing test for the unrestricted binary cost is whether the limiting increment is $1/\sqrt2$. This formulation involves the upper estimates in (1) only, at successive integer sizes.

Here is a proof of the concavity, applying the [determinant filtration of OpenAI](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L435-L524) without permutation averaging. The two bounds in (6) follow from (1), since the input and output lengths are $p$ and $p+m-1$.

At any fixed $t$, if two tensors $F,G$ are put in disjoint blocks at the first two sites with the last site shared, the resulting tensor $D$ satisfies
$$
          \exp(H(D)/\ell)\ \ge\
                          \exp(H(F)/\ell)+\exp(H(G)/\ell).
$$
Indeed in a large power restrict to the words with a fixed pair of block counts. A word label with $M$ possible values is readable at both of the first two sites. The [ordinary copying inequality](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L38-L117) appends it at the last site at cost at most $(W_{\rm geom}-\ell)\log M$. Now one can reorder each word at **all** sites, yielding the prescribed tensor powers times the full shared label, worth $W_{\rm geom}\log M$ by the [Euclidean flat law](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L166). Division by the power gives the average of $H(F),H(G)$ plus $\ell$ times the binary entropy. Maximizing over the proportions gives the assertion.

Tensor $C_p$ with an independent two-valued shared label at the first two sites. In the input and output use the filtration by the kernel of setting a second pair of variables equal to the original pair. For degree $e$ in the first pair and one in the second, the quotient is all forms of degree $e+1$ and the kernel consists of the determinant of the pairs times forms of degree $e-1$ in the first pair, by divisibility and dimension. For $e=0$ the kernel is zero. Multiplication by any degree $m-1$ form in the first pair preserves the kernels. The diagonal blocks are therefore $C_{p+1}$ and $C_{p-1}$, the latter absent for $p=1$. Giving opposite input and output weights to the kernel parts eliminates the remaining block by degeneration. Applying the disjoint-block inequality, dividing by $\exp(tR/\ell)$ and taking the limit proves concavity. Its successive increments decrease to the limiting ratio by averaging, proving (7).

**Scope.** These are paper proofs. Equation (1) gives the transfer for any irreducible family, including its dependence on the geometric price. Neither small product growth at high rank nor concavity in (6) proves that the binary increment reaches $1/\sqrt2$. The full signed determinant comparison still has an open case.
