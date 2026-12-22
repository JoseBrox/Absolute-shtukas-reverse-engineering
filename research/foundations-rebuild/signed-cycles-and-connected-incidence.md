# Signed Gram incidences and prime-depth losses in one marked word chart

**AP-007.25m.** This result concerns a fixed finite chart in which the named integral vectors and their real counting metric are both supplied. In this setting, absolute pairings do not in general determine the real determinant: the missing data are signed products around cycles. The prime-depth losses can be computed independently from the integral minors of the **same** vectors. A five-word example in the original sixteen-letter stock separates the two calculations, even with arbitrarily many prescribed congruences.

## 1. What determines the determinant in a fixed chart?

Let \(E\) be a finite free abelian group with a positive definite real inner product \(H\), and let \(v_1,\dots,v_s\in E\) be a fixed list of nonzero, named vectors. Write \(g_{ij}=\langle v_i,v_j\rangle_H\). Form a graph on the labels, with an edge \(ij\) for each nonzero off-diagonal entry. For a cycle \(C\) in this graph put
\[
 c_C=\prod_{ij\in C}g_{ij}.
\]
The diagonal entries, the absolute off-diagonal entries, and the signs of \(c_C\) for a basis of the binary cycle space determine the Gram matrix up to changing the sign of each generator. Consequently they determine every principal Gram determinant and the full polynomial
\[
 \det\nolimits_H\!\left(I+t\sum_i z_i\,v_i v_i^*\right)
 =\sum_{J\subseteq\{1,\dots,s\}}t^{|J|}\det G[J]\,\prod_{i\in J} z_i.
\]
Here \(v_i^*=\langle v_i,-\rangle_H\); the determinant on the left is computed in an orthonormal basis, and the empty minor on the right is \(1\).

Indeed, sign changes of generators set all signs on a spanning forest to \(+\). The remaining sign on each edge is then the sign of the associated fundamental cycle, and that sign is a product of the supplied basis signs. Conversely, in the induced Gram submatrix on a chordless cycle of length \(k\), every nonzero permutation term is made of fixed points and edge transpositions, except for the two orientations of the entire cycle. The latter contribute exactly \(2(-1)^{k-1}c_C\). Thus the induced principal minor determines \(c_C\) from the absolute entries. Chordless cycles span the cycle space, by recursively cutting along chords. In particular, the number of independent sign bits is \(|\mathrm{edges}|-|\mathrm{vertices}|+\#\mathrm{components}\) in the unrestricted positive definite problem. For this last minimality statement, prescribe off-diagonal magnitudes and choose each diagonal larger than the sum of those magnitudes in its row. All sign patterns are then positive definite, and distinct cycle signs give distinct families of principal minors. A particular word chart may impose further relations on the signs.

The signed products are compositions of the actual incidences, not new independent metrics. In a pointed counting chart put \(A_i=v_i v_i^*\). Then
\[
 \operatorname{tr}(A_{i_1}\cdots A_{i_k})
 =g_{i_1i_2}\cdots g_{i_ki_1}.
\]
For the native counting metric this is an integer read by successive contractions with the equality pairing on the named words; see [the finite word-metric reading](reading-a-finite-word-metric-by-parallel-equality.md). If a reading retains only absolute values, read both \(|C|\) and \(|T+C|\), where \(C\) is the contracted integer and \(T=1+|C|\). Form the sum in the same integer chart **before** taking the second absolute value. This determines the sign of every nonzero \(C\); the separate absolute values of its factors do not.

## 2. What the same vectors give at every prime

Let \(L=\sum_i\mathbb Z v_i\), and let \(S=(L\otimes\mathbb Q)\cap E\), of rank \(r\). For \(0\le j\le r\), write \(D_{p,j}\) for the \(p\)-valuation of the gcd of the \(j\)-minors, with \(D_{p,0}=0\). Equivalently, take the minimum \(p\)-valuation of the contents of all nonzero wedges of \(j\) actual generators. For \(h\ge1\), the loss \(e_{p,h}\) is the length of the quotient of the image of \(S\) by the image of \(L\) in \(E/p^h E\). Smith normal form gives
\[
 e_{p,h}
   =\sum_{j=1}^r\min(h,D_{p,j}-D_{p,j-1})
   =\min_{0\le j\le r}\{D_{p,j}+(r-j)h\}.
 \tag{1}
\]
The second equality keeps the initial invariant factors whose valuations are at most \(h\) and clips the others at \(h\). This concerns the reductions of the actual integral image, not new solutions after reduction.

There is also a common real bound on these losses. For each rank-\(r\) subset \(B\) put \(L_B=\sum_{i\in B}\mathbb Z v_i\) and let
\[
 P_H(z)=\sum_B\det G[B]\prod_{i\in B}z_i.
\]
Here and below the sum runs over the rank-\(r\) subsets of size \(r\). For any vector \(d\) in the convex hull of their incidence vectors,
\[
 2\sum_p e_{p,h}\log p
 \ \le\
 \inf_{z_i>0}\left\{\log P_H(z)-\sum_i d_i\log z_i
                    -2\log\operatorname{covol}_H(S)\right\}.
 \tag{2}
\]
In fact \([S:L]\mid[S:L_B]\) and
\(\det G[B]=[S:L_B]^2\operatorname{covol}_H(S)^2\); the capped sum on the left is at most \(2\log[S:L]\). For each \(B\), its single positive term in \(P_H(z)\) therefore gives the bound with \(d=\mathbf 1_B\) at that fixed \(z\). Average at fixed \(z\) in a mixture with mean \(d\), and then take the infimum. This is one real bound for the same integral list at all primes, not an assertion that the same sublist attains every minimum in (1). The covolume of \(S\) refers to the supplied metric; it is not recoverable from the Smith factors alone.

## 3. Five original vertices: all three-label tests agree, but a cycle changes the answer

Work on the five vertices \(0,1,2,4,8\) of a positive augmentation chart in the [original sixteen-letter stock](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a). A word vector \(e_j\) has value \(1\) at the named vertex \(j\) and \(0\) elsewhere. Use the counting metric and the augmentation lattice \(S\) of vectors supported on these vertices with coordinate sum zero. Its covolume squared is \(5\): in the basis of four differences from a fixed vertex, its matrix is \(I_4+\mathbf 1\mathbf 1^\mathsf T\).

Choose a positive integer \(x\) divisible by \(6\) and by each prime power in a given finite list, and put \(b=2x+1\), \(q=14\). Write
\[
\begin{aligned}
 v_1&=e_0-e_1, & v_2&=e_1-e_2, &
 v_3&=e_2-e_4, & v_5&=e_8-e_1,\\
 v_4^\pm&=(b\pm x)e_0+b e_1+b e_2-4b e_4+(b\mp x)e_8.
\end{aligned}
\]
The two marked lists are \(v_1,v_2,v_3,qv_4^\pm,qv_5\), with the same five labels and both scaled generators kept raw. The five vertices and edge differences belong to the same original word chart. The fourth named map is a new integral combination of these edges, not asserted to be an already designated single edge or an arbitrary change of frame.

**Identical raw lattices.** The vectors \(f=(v_1,v_2,v_3,v_5)\) are a unimodular basis of \(S\). In this basis,
\[
 [v_4^\pm]_f=(b\pm x,3b,4b,b\mp x).
\]
In either case \(L=\mathbb Zf_1+\mathbb Zf_2+\mathbb Zf_3+q\mathbb Z f_4\), exactly as a sublattice of the original word chart. Its Smith factors are \(1,1,1,q\), so the loss is \(\min(h,v_p(q))\), with a single digit at \(2\) and \(7\) and no loss elsewhere.

**Identical low-order arithmetic and real tests.** First, all one-, two-, and three-element sublists have the same Smith factors for the two signs. To see the only cases that need checking, put \(a=b\pm x\) and \(d'=b\mp x\); both are coprime to \(12b\). Quotient out the unscaled coordinate columns of the sublist in the basis \(f\). If the sublist uses label \(4\) and not \(5\), the residual vector before scaling always has content \(1\): with two other labels, its coordinates are one of \((4b,d')\), \((3b,d')\), \((a,d')\), and \(\gcd(a,d')=\gcd(2b,d')=1\). With fewer other labels the content still divides one of these gcds. If it uses both \(4\) and \(5\), the residual coordinate column for \(5\) is a unit column before scaling. Removing that coordinate from the column for \(4\) leaves content \(1\), except for the sublist \(145\), where the remaining entries are \((3b,4b)\) of content \(b\). Scaling these two columns by \(q\) thus gives factors \(q,q\) or \(q,qb\), respectively, in addition to the unscaled factors.

For the Gram comparison, compute first without either \(q\)-scaling. The nonzero off-diagonal entries are
\[
 g_{12}=g_{23}=g_{25}=-1,\qquad
 g_{15}=1,\qquad g_{34}=5b,\qquad
 g_{14}=\pm x,\qquad g_{45}=\mp x.
\]
The diagonals are unchanged. The only triangles, \(125\) and \(145\), have unchanged signed products. All principal determinants through order three therefore agree, which remains so after the common column scalings. But the induced four-cycle \(1234\) has signed product \(\pm5bxq^2\) for the actual scaled generators. Thus the four-label test distinguishes the two lists.

**Identical literal data at any prescribed finite windows.** The fourth columns differ by \(2qx(e_0-e_8)\), so they agree modulo each prescribed prime power. There is also a labelled integral comparison at every prescribed prime \(p\), not just an equality of their reductions at the individual depth. In the basis \(f\) the diagonal map with entries
\[
 \left(\frac{b-x}{b+x},1,1,\frac{b+x}{b-x}\right)
\]
is invertible over \(\mathbb Z_p\), since \(b\pm x\equiv1\pmod p\). It sends the fourth line with its specified generator to the other fourth line with its specified generator, and preserves each of the other labelled sublattices including the scaling on \(5\). It is the identity modulo each prescribed \(p^h\). This is a local comparison of the listed sublattices, not an isometry or a map preserving every word coordinate over \(\mathbb Z_p\) at all depths.

**Exact optimized difference.** Every four-subset is a basis over \(\mathbb Q\). In order of omitted labels \(1,2,3,4,5\), the absolute maximal minors in the basis \(f\), before scaling, are
\[
 b\pm x,\quad 3b,\quad 4b,\quad 1,\quad b\mp x.
\]
Multiply each by \(q\) for each of the included labels \(4,5\), and let \(w_j^\pm\) be the square of the resulting minor. Dividing the top-degree polynomial by \(\operatorname{covol}_H(S)^2=5\) gives
\[
 \frac{P_H^\pm(z)}5=\left(\prod_i z_i\right)\left(\sum_j\frac{w_j^\pm}{z_j}\right).
\]
For an omitted-label profile \(\beta_j=1-d_j>0\), \(\sum_j\beta_j=1\), the infimum in (2) is exactly \(\sum_j\beta_j\log(w_j^\pm/\beta_j)\). Apply the weighted arithmetic–geometric mean inequality to the terms \(w_j^\pm/(\beta_j z_j)\); equality is attained at \(z_j=w_j^\pm/\beta_j\). With \(\beta_1=1/3\) and \(\beta_2=\beta_3=\beta_4=\beta_5=1/6\), the plus budget minus the minus budget is
\[
 \boxed{\quad \frac13\log\frac{3x+1}{x+1}\quad}.
\]
This is the difference of the unaveraged, lattice-normalized **log squared** determinant costs in (2). For log covolume take half; for a cost averaged per physical word of the sixteen-word chart divide the corresponding unaveraged cost by \(16\). The prime-depth loss (1) is identical before and after the change of sign. We have not asserted equality of the indices of every proper four-label sublist at primes outside the prescribed set.

## 4. Averaging over cells needs joint incidences as well

This is a distinct issue from the cycle signs inside a fixed cell. For an active label set \(J\), write \(F(J)=\log\det G[J]\) when the lists in question are independent. If \(c_T=\sum_{U\subseteq T}(-1)^{|T|-|U|}F(U)\), then
\[
 \mathbb E F(J)=\sum_T c_T\Pr(T\subseteq J).
\]
For nonempty disconnected induced supports \(T\), \(c_T=0\) whenever the decomposition has at least two components, since block diagonal Gram determinants give an additive \(F\) and the alternating sum cancels. Pair incidences still need not suffice when the graph is a tree.

For instance, take the three successive original edges on the path \(0,1,2,4\). Their Gram matrix has diagonal \(2\), successive off-diagonal entries \(-1\), and other off-diagonal entries \(0\). Use two separate binary coordinates to give four equiprobable cells. Let the active label sets be the four even subsets of the three labels in one experiment and the four odd subsets in the other, obtained by taking the third activity bit to be the parity or the opposite parity of the first two. Each label occurs with probability \(1/2\), and each pair with probability \(1/4\). Every sublist spans a primitive lattice in the same vertex chart, as a forest is a union of trees, so every raw prime loss is zero. But the triple Gram determinant is \(4\), the adjacent pair determinants are \(3\), and the other pair determinant is \(4\). The odd experiment minus the even experiment in expected log covolume is
\[
 \frac18\bigl(3\log 2+\log4-(2\log3+\log4)\bigr)=\frac18\log(8/9).
\]
Here the probability normalization is over the four equally sized cells; the factor \(1/2\) converts log Gram determinant to log covolume. This example uses separate scalar cells and the very same three named edge maps, not an asserted joint scalar law for incompatible recodings.

The conclusions are finite-chart statements. No claim is made that an arbitrary pair of interacting frames has a common pointed realization, that the needed signs descend to every terminal observation, or that the unrestricted mixed determinant estimate follows. The examples identify data a proposed transfer would need to preserve even for this finite part of the original stock.


The exact replay in `check-four-cycle-determinant-observations.py` checks paired determinantal divisors, finite literal congruences, and the low-order Gram data for three finite sets of tested prime powers.
